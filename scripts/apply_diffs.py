#!/usr/bin/env python3
"""Deterministic surgical diff applier for JCAA manuscript revisions.

Parses staged diff files containing conflict-style blocks:

    <<<<<<< ORIGINAL
    [P010] Old text...
    =======
    [P010] New text...
    >>>>>>> REVISED

Also supports:
  - Multi-paragraph replacement (e.g. replacing [P035]–[P038] with recovered Ch. 5).
  - Deletion (empty REVISED body or `<!-- DELETE -->` / `[DELETE]`).
  - Insertion after an anchor paragraph:
      * Standard context anchor (include `[P###]` in ORIGINAL and `[P###]` + new paragraph(s) in REVISED), OR
      * Explicit directive header: `<<<<<<< INSERT AFTER [P###]` with empty ORIGINAL body.
  - Markdown table fixes (matching `## Table N` and/or table rows).

Modes:
  --dry-run   Apply hunks in memory, print exact before/after word count delta,
              and run lint_manuscript.py checks in memory without modifying files.
  --apply     Write updated manuscript to working/manuscript_revised.md (never
              modifying working/manuscript_mirror.md) and regenerate
              working/current_audit_report.md.
"""

import argparse
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import lint_manuscript as linter  # noqa: E402

HUNK_START_RE = re.compile(r"^<{7}\s*(.*)$")
HUNK_SEP_RE = re.compile(r"^={7}\s*$")
HUNK_END_RE = re.compile(r"^>{7}\s*(.*)$")
INSERT_AFTER_RE = re.compile(r"INSERT\s+AFTER\s+\[?(P\d{3,})\]?", re.I)
DELETE_SENTINEL_RE = re.compile(r"^\s*(?:<!--\s*DELETE\s*-->|\[DELETE\])\s*$", re.I)


def parse_diff_hunks(diff_text: str) -> List[Dict]:
    """Parse all <<<<<<< / ======= / >>>>>>> blocks from a staged diff file."""
    lines = diff_text.splitlines()
    hunks: List[Dict] = []
    i = 0
    hunk_num = 0

    while i < len(lines):
        m_start = HUNK_START_RE.match(lines[i])
        if not m_start:
            i += 1
            continue

        hunk_num += 1
        header_info = m_start.group(1).strip()
        insert_match = INSERT_AFTER_RE.search(header_info)
        insert_after_id = insert_match.group(1).upper() if insert_match else None

        i += 1
        orig_lines: List[str] = []
        found_sep = False
        while i < len(lines):
            if HUNK_SEP_RE.match(lines[i]):
                found_sep = True
                i += 1
                break
            orig_lines.append(lines[i])
            i += 1

        if not found_sep:
            raise ValueError(f"Hunk #{hunk_num}: missing '=======' separator.")

        rev_lines: List[str] = []
        found_end = False
        while i < len(lines):
            if HUNK_END_RE.match(lines[i]):
                found_end = True
                i += 1
                break
            rev_lines.append(lines[i])
            i += 1

        if not found_end:
            raise ValueError(f"Hunk #{hunk_num}: missing '>>>>>>>' closing marker.")

        original = "\n".join(orig_lines).strip()
        revised_raw = "\n".join(rev_lines).strip()
        is_delete = revised_raw == "" or bool(DELETE_SENTINEL_RE.match(revised_raw))
        revised = "" if is_delete else revised_raw

        if insert_after_id:
            kind = "insert_after"
        elif is_delete:
            kind = "delete"
        elif original.startswith("## Table") or original.startswith("|"):
            kind = "table"
        else:
            kind = "replace"

        hunks.append(
            {
                "index": hunk_num,
                "kind": kind,
                "header": header_info,
                "insert_after": insert_after_id,
                "original": original,
                "revised": revised,
            }
        )

    return hunks


def normalize_block_whitespace(text: str) -> str:
    """Normalize trailing spaces and collapse multiple blank lines for matching."""
    lines = [line.rstrip() for line in text.splitlines()]
    collapsed = re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
    return collapsed.strip()


def apply_single_hunk(doc_text: str, hunk: Dict) -> str:
    """Apply one parsed hunk deterministically, raising ValueError on mismatch."""
    idx = hunk["index"]
    kind = hunk["kind"]

    if kind == "insert_after":
        anchor_id = hunk["insert_after"]
        pattern = re.compile(rf"(^\[{re.escape(anchor_id)}\][^\n]*)", re.M)
        matches = list(pattern.finditer(doc_text))
        if len(matches) != 1:
            raise ValueError(
                f"Hunk #{idx} (INSERT AFTER [{anchor_id}]): expected 1 anchor match, found {len(matches)}."
            )
        end_pos = matches[0].end()
        insertion = "\n\n" + hunk["revised"]
        updated = doc_text[:end_pos] + insertion + doc_text[end_pos:]
        return re.sub(r"\n{3,}", "\n\n", updated).rstrip() + "\n"

    original = hunk["original"]
    revised = hunk["revised"]

    if not original:
        raise ValueError(f"Hunk #{idx}: empty ORIGINAL block without 'INSERT AFTER [P###]' directive.")

    # 1. Exact substring match
    count = doc_text.count(original)
    if count == 1:
        updated = doc_text.replace(original, revised, 1)
        return re.sub(r"\n{3,}", "\n\n", updated).rstrip() + "\n"
    if count > 1:
        raise ValueError(f"Hunk #{idx}: ORIGINAL block matched {count} times (ambiguous).")

    # 2. Normalized whitespace match (handles minor blank-line or trailing-space differences)
    norm_doc = normalize_block_whitespace(doc_text)
    norm_orig = normalize_block_whitespace(original)
    norm_count = norm_doc.count(norm_orig)
    if norm_count == 1:
        updated = norm_doc.replace(norm_orig, revised, 1)
        return re.sub(r"\n{3,}", "\n\n", updated).rstrip() + "\n"
    if norm_count > 1:
        raise ValueError(f"Hunk #{idx}: normalized ORIGINAL block matched {norm_count} times (ambiguous).")

    preview = original.splitlines()[0][:80]
    raise ValueError(f"Hunk #{idx} ({kind}): ORIGINAL block not found in target manuscript. First line: {preview!r}")


def run_in_memory_lint(markdown_text: str, docx_path: Optional[Path] = None) -> Dict:
    """Run lint_manuscript.py logic in memory and return structured metrics + report."""
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_mirror = Path(tmpdir) / "candidate.md"
        tmp_report = Path(tmpdir) / "report.md"
        tmp_mirror.write_text(markdown_text, encoding="utf-8")

        report_text = linter.generate_audit_report(tmp_mirror, docx_path, tmp_report)
        paragraphs, tables = linter.parse_mirror(tmp_mirror)
        sections = linter.segment_sections(paragraphs)

        body_words = sum(linter.count_words(p["text"]) for p in paragraphs)
        table_words = sum(linter.count_words(c) for t in tables for r in t["rows"] for c in r)
        total_words = body_words + table_words

        abstract_words = 0
        headings_over_75 = []
        body_paras = []
        ref_paras = []
        for sec in sections:
            if sec["heading_id"] is not None and len(sec["heading_text"]) >= linter.MAX_HEADING_CHARS:
                headings_over_75.append((sec["heading_id"], len(sec["heading_text"]), sec["heading_text"]))
            if sec["name"].lower() == "abstract":
                abstract_words = sum(
                    linter.count_words(p["text"])
                    for p in sec["paragraphs"]
                    if p["id"] != sec["heading_id"]
                    and not p["text"].lstrip().lower().startswith("keywords:")
                )
            if sec["name"].lower() in {"references", "bibliography"}:
                ref_paras.extend(p for p in sec["paragraphs"] if p["id"] != sec["heading_id"])
            else:
                body_paras.extend(sec["paragraphs"])

        # Citations vs references quick metrics
        refs = [linter.parse_reference_entry(p["id"], p["text"]) for p in ref_paras]
        ref_keys = {(r["first_author_norm"], r["year_base"]) for r in refs}
        citations = []
        for p in body_paras:
            citations.extend(linter.extract_citations_from_paragraph(p["id"], p["text"]))

        missing_cites = [c for c in citations if (c["first_author_norm"], c["year_base"]) not in ref_keys]
        apa_amp = [c for c in citations if c["has_amp"]]
        apa_comma = [c for c in citations if c["has_comma_before_year"]]

        # Duplicate paragraphs & ungrounded percentages
        seen = {}
        dup_paras = 0
        quant_hits = 0
        for p in body_paras:
            norm_p = " ".join(p["text"].split()).lower()
            if len(norm_p) > 40:
                if norm_p in seen:
                    dup_paras += 1
                else:
                    seen[norm_p] = p["id"]
            quant_hits += len(re.findall(r"\b\d+(?:[–-]\d+)?%", p["text"]))

        return {
            "total_words": total_words,
            "abstract_words": abstract_words,
            "headings_over_75": headings_over_75,
            "dup_paras": dup_paras,
            "quant_hits": quant_hits,
            "missing_cites": len(missing_cites),
            "apa_amp": len(apa_amp),
            "apa_comma": len(apa_comma),
            "report_text": report_text,
        }


def print_lint_summary(before: Dict, after: Dict, hunks: List[Dict], mode: str):
    delta = after["total_words"] - before["total_words"]
    headroom = linter.MAX_TOTAL_WORDS - after["total_words"]
    word_status = "PASS" if after["total_words"] <= linter.MAX_TOTAL_WORDS else "FAIL"
    abs_status = "PASS" if after["abstract_words"] <= linter.MAX_ABSTRACT_WORDS else "FAIL"
    head_status = "PASS" if not after["headings_over_75"] else f"FAIL ({len(after['headings_over_75'])} >= 75 chars)"
    cite_status = (
        "PASS"
        if after["missing_cites"] == 0 and after["apa_amp"] == 0 and after["apa_comma"] == 0
        else f"FAIL (missing={after['missing_cites']}, APA &={after['apa_amp']}, comma={after['apa_comma']})"
    )

    print(f"=== apply_diffs.py ({mode}) ===")
    print(f"Hunks applied: {len(hunks)} "
          f"(replace={sum(h['kind']=='replace' for h in hunks)}, "
          f"insert={sum(h['kind']=='insert_after' for h in hunks)}, "
          f"delete={sum(h['kind']=='delete' for h in hunks)}, "
          f"table={sum(h['kind']=='table' for h in hunks)})")
    print(f"Word count:    {before['total_words']:,} -> {after['total_words']:,} (delta: {delta:+,}) | "
          f"5,000-word cap: {word_status} ({headroom:+,} headroom)")
    print(f"Abstract:      {before['abstract_words']} -> {after['abstract_words']} words | "
          f"300-word cap: {abs_status}")
    print(f"Headings <75:  {head_status}")
    print(f"JCAA Harvard:  {cite_status}")
    print(f"Duplicates:    {after['dup_paras']} duplicate body paragraphs | Ungrounded % targets: {after['quant_hits']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("diff_file", type=Path, help="path to staged diff file in staging_diffs/")
    mode_group = parser.add_mutually_exclusive_group(required=True)
    mode_group.add_argument("--dry-run", action="store_true", help="simulate diff in memory and print word/lint deltas")
    mode_group.add_argument("--apply", action="store_true", help="apply diff to working/manuscript_revised.md and update audit report")
    parser.add_argument(
        "--source",
        type=Path,
        default=None,
        help="source Markdown manuscript (default: working/manuscript_revised.md if present, else working/manuscript_mirror.md)",
    )
    parser.add_argument(
        "--from-baseline",
        action="store_true",
        help="force reading from working/manuscript_mirror.md even if working/manuscript_revised.md exists",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working/manuscript_revised.md"),
        help="target revised Markdown file (default: working/manuscript_revised.md)",
    )
    parser.add_argument(
        "--audit-output",
        type=Path,
        default=Path("working/current_audit_report.md"),
        help="destination audit report regenerated on --apply",
    )
    parser.add_argument(
        "--docx",
        type=Path,
        default=Path("inputs/original_submitted.docx"),
        help="optional source DOCX for strikethrough verification",
    )
    args = parser.parse_args()

    if not args.diff_file.is_file():
        parser.error(f"diff file not found: {args.diff_file}")

    baseline_mirror = Path("working/manuscript_mirror.md")
    if args.source is not None:
        source_path = args.source
    elif not args.from_baseline and args.output.is_file():
        source_path = args.output
    else:
        source_path = baseline_mirror

    if not source_path.is_file():
        parser.error(f"source manuscript not found: {source_path}")

    # Safety guardrails: never overwrite immutable baseline mirror or original DOCX
    protected = [baseline_mirror, Path("inputs/original_submitted.docx")]
    for prot in protected:
        if args.output.resolve() == prot.resolve() or (
            prot.exists() and args.output.exists() and os.path.samefile(args.output, prot)
        ):
            parser.error(f"refusing to overwrite protected baseline file: {prot}")

    source_text = source_path.read_text(encoding="utf-8")
    diff_text = args.diff_file.read_text(encoding="utf-8")
    hunks = parse_diff_hunks(diff_text)
    if not hunks:
        print(f"Error: no <<<<<<< ORIGINAL / ======= / >>>>>>> REVISED blocks found in {args.diff_file}", file=sys.stderr)
        raise SystemExit(1)

    candidate_text = source_text
    for hunk in hunks:
        candidate_text = apply_single_hunk(candidate_text, hunk)

    docx_arg = args.docx if args.docx and args.docx.is_file() else None
    before_metrics = run_in_memory_lint(source_text, docx_arg)
    after_metrics = run_in_memory_lint(candidate_text, docx_arg)

    if args.dry_run:
        print(f"Source: {source_path} (unchanged)")
        print_lint_summary(before_metrics, after_metrics, hunks, "DRY RUN")
        return

    # --apply mode
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(candidate_text, encoding="utf-8")
    args.audit_output.parent.mkdir(parents=True, exist_ok=True)
    args.audit_output.write_text(after_metrics["report_text"], encoding="utf-8")

    print(f"Applied {len(hunks)} hunk(s): {source_path} -> {args.output}")
    print(f"Updated audit report: {args.audit_output}")
    print_lint_summary(before_metrics, after_metrics, hunks, "APPLIED")


if __name__ == "__main__":
    main()
