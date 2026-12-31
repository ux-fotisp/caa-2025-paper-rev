#!/usr/bin/env python3
"""Audit working/manuscript_mirror.md against JCAA and workspace guardrails.

Generates a structured Markdown audit report (default:
working/baseline_audit_report.md) covering:
  1. Exact total word count and per-section word counts (vs. 5,000-word cap;
     Abstract vs. 300-word cap).
  2. Every section heading and character length (flagging any >= 75 chars).
  3. Structural anomalies (duplicate headings, duplicate body paragraphs,
     missing Chapter 5 / GEW content, chapter numbering mismatches,
     struck-through text, table formatting anomalies, ungrounded targets).
  4. Complete cross-check of in-text citations vs. the Reference list
     (missing references, unused references, author/year or ambiguity
     mismatches, non-alphabetical reference ordering, and APA `&` /
     comma-before-year formatting needing conversion to JCAA Harvard).
"""

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

WORD_RE = re.compile(r"\b[\w’'-]+\b", re.UNICODE)
URL_RE = re.compile(r"https?://\S+")
INLINE_CLEAN_RE = re.compile(r"(\*\*[^*\n]+?\*\*|\*[^*\n]+?\*|`[^`\n]+?`|\^[^^\n]+?\^)")
PARA_RE = re.compile(r"^\[(P\d{3,})\]\s+(.*)$")
TABLE_HEADING_RE = re.compile(r"^##\s+(Table\s+\d+.*)$")
MD_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")

# Matches numbered section headings such as "2. Research Context..." or "2.1 Scope"
NUMBERED_HEADING_RE = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+([A-Z].*)$")

UNNUMBERED_SECTION_HEADINGS = {
    "abstract",
    "introduction",
    "conflict of interest disclosure",
    "funding",
    "data accessibility statement",
    "data, scripts, code, and supplementary information availability",
    "declaration of generative ai use",
    "author contributions",
    "acknowledgements",
    "acknowledgments",
    "references",
    "bibliography",
    "appendix",
}

MAX_TOTAL_WORDS = 5000
MAX_ABSTRACT_WORDS = 300
MAX_HEADING_CHARS = 75

UK_SPELLING_RE = re.compile(
    r"\b(?:modelling|behaviour\w*|personalisation|harmonisation|centred|favour\w*|anonymisation|pseudonymisation|analyse\w*)\b",
    re.I,
)


def strip_inline_markup(text: str) -> str:
    def _unwrap(m: re.Match) -> str:
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            return tok[2:-2]
        return tok[1:-1]

    return INLINE_CLEAN_RE.sub(_unwrap, text)


def count_words(text: str) -> int:
    return len(WORD_RE.findall(strip_inline_markup(text)))


def count_ms_word_est(text: str) -> int:
    cleaned = URL_RE.sub("URLTOKEN", strip_inline_markup(text))
    return len(WORD_RE.findall(cleaned))


def is_section_heading(pid: str, text: str, in_references: bool) -> Tuple[bool, str]:
    """Return (is_heading, clean_heading_text)."""
    if in_references:
        return False, text
    md_match = MD_HEADING_RE.match(text)
    if md_match:
        return True, md_match.group(2).strip()
    stripped = text.strip()
    if stripped.lower() in UNNUMBERED_SECTION_HEADINGS:
        return True, stripped
    # Numbered heading: short/single-sentence line starting with section number
    if NUMBERED_HEADING_RE.match(stripped) and not stripped.endswith("."):
        # Exclude affiliation lines like "1 Department of..."
        if pid in {"P001", "P002", "P003", "P004", "P005"}:
            return False, text
        if len(stripped) < 160 and "@" not in stripped:
            return True, stripped
    return False, text


def parse_mirror(mirror_path: Path):
    """Parse manuscript_mirror.md into paragraphs and tables."""
    lines = mirror_path.read_text(encoding="utf-8").splitlines()
    paragraphs: List[Dict] = []
    tables: List[Dict] = []

    current_table = None
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped == "# Manuscript mirror":
            continue
        p_match = PARA_RE.match(stripped)
        if p_match:
            current_table = None
            paragraphs.append({"id": p_match.group(1), "text": p_match.group(2)})
            continue
        t_match = TABLE_HEADING_RE.match(stripped)
        if t_match:
            current_table = {"title": t_match.group(1), "rows": []}
            tables.append(current_table)
            continue
        if stripped.startswith("|") and current_table is not None:
            # Skip Markdown separator row like | --- | --- |
            if re.match(r"^\|\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|$", stripped):
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            current_table["rows"].append(cells)

    return paragraphs, tables


def segment_sections(paragraphs: List[Dict]):
    """Group paragraphs into ordered sections."""
    sections = []
    current = {
        "name": "Front Matter (Title & Authors)",
        "heading_id": None,
        "heading_text": None,
        "paragraphs": [],
    }
    in_references = False

    for p in paragraphs:
        is_head, clean_head = is_section_heading(p["id"], p["text"], in_references)
        if is_head:
            if current["paragraphs"] or current["heading_id"] is not None:
                sections.append(current)
            current = {
                "name": clean_head,
                "heading_id": p["id"],
                "heading_text": clean_head,
                "paragraphs": [p],
            }
            if clean_head.lower() in {"references", "bibliography"}:
                in_references = True
        else:
            current["paragraphs"].append(p)

    if current["paragraphs"] or current["heading_id"] is not None:
        sections.append(current)

    return sections


def check_docx_strikethrough(docx_path: Optional[Path]) -> Dict:
    """Inspect source DOCX for active strikethrough or tracked deletions."""
    result = {
        "checked": False,
        "active_strike": [],
        "disabled_strike_tags": 0,
        "tracked_deletions": [],
    }
    if not docx_path or not docx_path.is_file():
        return result
    try:
        from docx import Document
        from docx.oxml.ns import qn
    except ImportError:
        return result

    result["checked"] = True
    doc = Document(docx_path)
    non_empty_idx = 0
    for p in doc.paragraphs:
        if p.text.strip():
            non_empty_idx += 1
        for r in p.runs:
            if (r.font.strike or r.font.double_strike) and r.text.strip():
                result["active_strike"].append((f"P{non_empty_idx:03d}", r.text.strip()))

    for tag in ("w:strike", "w:dstrike"):
        for el in doc.element.body.iter(qn(tag)):
            val = el.get(qn("w:val"))
            if val in {"0", "false", "False"}:
                result["disabled_strike_tags"] += 1

    for el in doc.element.body.iter(qn("w:del")):
        txt = "".join(el.itertext()).strip()
        if txt:
            result["tracked_deletions"].append(txt[:120])

    return result


def normalize_surname(name: str) -> str:
    """Normalize surname for matching."""
    cleaned = re.sub(r"[^a-zA-ZÀ-ÿ\s-]", "", name).strip().lower()
    # Collapse whitespace
    return re.sub(r"\s+", " ", cleaned)


def parse_reference_entry(pid: str, text: str) -> Dict:
    """Extract first author surname, year, multi-author status, and APA flags."""
    # Find publication year: (2021) or (2018, July) or (2021a)
    year_match = re.search(r"\((\d{4}[a-z]?)(?:,\s*[A-Za-z]+)?\)", text)
    year = year_match.group(1) if year_match else None
    year_base = year[:4] if year else None
    authors_part = text[: year_match.start()].strip() if year_match else text.split(".")[0]

    # Determine first author surname
    # Handle corporate authors like "User Interviews" or "W3C" / "World Wide Web Consortium (W3C)"
    if authors_part.lower().startswith("user interviews"):
        first_surname = "User Interviews"
        is_multi_author = False
        author_count = 1
    elif authors_part.upper().startswith("W3C") or "world wide web consortium" in authors_part.lower():
        first_surname = "W3C"
        is_multi_author = False
        author_count = 1
    else:
        # Handle "Konstantakis, M., Michalakis, K., ... & Caridakis, G." (APA)
        # vs "Konstantakis M, Christodoulou Y, ..." (Harvard-ish)
        if "," in authors_part:
            first_token = authors_part.split(",")[0].strip()
            # If first token is "Surname Initials" (e.g. "Casillo M" or "McKercher B" or "du Cros H")
            parts = first_token.split()
            if len(parts) >= 2 and re.fullmatch(r"[A-Z]{1,4}\.?", parts[-1]):
                first_surname = " ".join(parts[:-1])
            else:
                first_surname = first_token
        else:
            parts = authors_part.split()
            if len(parts) >= 2 and re.fullmatch(r"[A-Z]{1,4}\.?", parts[-1]):
                first_surname = " ".join(parts[:-1])
            else:
                first_surname = authors_part

        # Estimate author count
        if "&" in authors_part:
            # APA format: "Surname, I., Surname2, I., & Surname3, I."
            initials = re.findall(r"\b[A-Z]\.", authors_part)
            author_count = max(2, len(initials))
        elif re.fullmatch(r"[A-ZÀ-ÿ][A-Za-zÀ-ÿ'-]+,\s+[A-Z]{1,4}\.?", authors_part.strip()):
            # Harvard single author: "Konstantakis, M" or "Nielsen, L"
            author_count = 1
        elif " and " in authors_part or "," in authors_part:
            # Harvard multi-author: "Konstantakis, M, Christodoulou, Y, ... and Caridakis, G"
            parts_and = re.split(r"\s+and\s+", authors_part)
            left_pairs = [c.strip() for c in parts_and[0].split(",") if c.strip()]
            # Each author is usually "Surname, Initials" (2 chunks); fallback to >=2
            author_count = max(2, (len(left_pairs) + 1) // 2 + (len(parts_and) - 1))
        else:
            author_count = 1
        is_multi_author = author_count > 1

    has_apa_amp = "&" in authors_part
    has_month_in_year = bool(re.search(r"\(\d{4},\s*[A-Za-z]+\)", text))
    has_apa_author_commas = bool(re.match(r"^[A-ZÀ-ÿ][A-Za-zÀ-ÿ'-]+,\s+[A-Z]\.", authors_part))

    return {
        "id": pid,
        "raw": text,
        "first_author": first_surname,
        "first_author_norm": normalize_surname(first_surname),
        "year": year,
        "year_base": year_base,
        "author_count": author_count,
        "is_multi_author": is_multi_author,
        "has_apa_amp": has_apa_amp,
        "has_month_in_year": has_month_in_year,
        "has_apa_author_commas": has_apa_author_commas,
    }


# Regex for parenthetical citations and narrative citations
# Parenthetical: (...) containing a 4-digit year (19xx or 20xx)
PAREN_GROUP_RE = re.compile(r"\(([^()]*?\b(?:19|20)\d{2}[a-z]?\b[^()]*?)\)")
# Narrative: e.g. "An et al. (2018)", "Nielsen (2013)", "Salminen et al. (2022)", "W3C (2024)"
NARRATIVE_CITE_RE = re.compile(
    r"\b((?:W3C|[A-ZÀ-ÿ][A-Za-zÀ-ÿ'-]+)(?:\s+(?:du|de|van|von)\s+[A-ZÀ-ÿ][A-Za-zÀ-ÿ'-]+)?(?:\s+et\s+al\.|\s+(?:and|&)\s+[A-ZÀ-ÿ][A-Za-zÀ-ÿ'-]+)?)\s*\(((?:19|20)\d{2}[a-z]?)\)"
)


def extract_citations_from_paragraph(pid: str, text: str) -> List[Dict]:
    """Extract all in-text citations (parenthetical and narrative) from a paragraph."""
    citations = []

    # Track spans of narrative citations so we don't double-count their (YYYY) as parenthetical
    narrative_year_spans = set()
    for m in NARRATIVE_CITE_RE.finditer(text):
        author_str = m.group(1).strip()
        year_str = m.group(2).strip()
        narrative_year_spans.add(m.span(2))
        has_et_al = "et al." in author_str
        has_amp = "&" in author_str
        first_author = re.split(r"\s+et\s+al\.|\s+(?:and|&)\s+", author_str)[0].strip()
        citations.append(
            {
                "pid": pid,
                "raw": m.group(0),
                "style": "narrative",
                "author_str": author_str,
                "first_author": first_author,
                "first_author_norm": normalize_surname(first_author),
                "year": year_str,
                "year_base": year_str[:4],
                "has_et_al": has_et_al,
                "has_amp": has_amp,
                "has_comma_before_year": False,
            }
        )

    for m in PAREN_GROUP_RE.finditer(text):
        # Skip if this is just the (YYYY) part of a narrative citation
        inner_start = m.start(1)
        inner_end = m.end(1)
        if (inner_start, inner_end) in narrative_year_spans:
            continue
        group_content = m.group(1).strip()
        # Split multiple citations separated by semicolon
        parts = [part.strip() for part in group_content.split(";") if part.strip()]
        for part in parts:
            # Strip leading "adapted from " / "e.g.," / "see " / "cf. "
            clean_part = re.sub(
                r"^(?:adapted\s+from\s+|e\.g\.?,?\s*|see\s+|cf\.?\s*)", "", part, flags=re.I
            ).strip()
            # Match one or more comma-separated years (e.g., "Konstantakis et al. 2022a, 2022b")
            ym = re.search(r"\b((?:19|20)\d{2}[a-z]?(?:\s*,\s*(?:19|20)\d{2}[a-z]?)*)\b", clean_part)
            if not ym:
                continue
            year_list = [y.strip() for y in ym.group(1).split(",") if y.strip()]
            author_part = clean_part[: ym.start()].strip()
            has_comma_before_year = author_part.endswith(",")
            author_str = author_part.rstrip(",").strip()
            if not author_str:
                continue
            has_et_al = "et al." in author_str
            has_amp = "&" in author_str
            # Determine first author
            if author_str.lower() == "user interviews":
                first_author = "User Interviews"
            elif author_str.upper() == "W3C":
                first_author = "W3C"
            else:
                first_author = re.split(r"\s+et\s+al\.|\s+(?:and|&)\s+|,\s*", author_str)[0].strip()
            for year_str in year_list:
                citations.append(
                    {
                        "pid": pid,
                        "raw": part,
                        "style": "parenthetical",
                        "author_str": author_str,
                        "first_author": first_author,
                        "first_author_norm": normalize_surname(first_author),
                        "year": year_str,
                        "year_base": year_str[:4],
                        "has_et_al": has_et_al,
                        "has_amp": has_amp,
                        "has_comma_before_year": has_comma_before_year,
                    }
                )

    return citations


def generate_audit_report(mirror_path: Path, docx_path: Optional[Path], output_path: Path) -> str:
    paragraphs, tables = parse_mirror(mirror_path)
    sections = segment_sections(paragraphs)

    # 1. Word counts
    section_counts = []
    body_word_total = 0
    ms_body_word_total = 0
    abstract_words = 0
    for sec in sections:
        sec_words = sum(count_words(p["text"]) for p in sec["paragraphs"])
        sec_ms_words = sum(count_ms_word_est(p["text"]) for p in sec["paragraphs"])
        body_word_total += sec_words
        ms_body_word_total += sec_ms_words
        if sec["name"].lower() == "abstract":
            # Exclude the heading "Abstract" and any "Keywords:" line
            abstract_words = sum(
                count_words(p["text"])
                for p in sec["paragraphs"]
                if p["id"] != sec["heading_id"]
                and not p["text"].lstrip().lower().startswith("keywords:")
            )
        section_counts.append((sec["heading_id"] or "P001–P005", sec["name"], len(sec["paragraphs"]), sec_words))

    table_counts = []
    table_word_total = 0
    for t in tables:
        tw = sum(count_words(cell) for row in t["rows"] for cell in row)
        table_word_total += tw
        table_counts.append((t["title"], len(t["rows"]), tw))

    total_words = body_word_total + table_word_total
    ms_total_words = ms_body_word_total + table_word_total
    word_headroom = MAX_TOTAL_WORDS - total_words
    ms_headroom = MAX_TOTAL_WORDS - ms_total_words

    # 2. Section headings & character lengths
    headings = []
    for sec in sections:
        if sec["heading_id"] is not None:
            raw_h = strip_inline_markup(sec["heading_text"])
            no_num = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", raw_h)
            headings.append(
                {
                    "id": sec["heading_id"],
                    "text": raw_h,
                    "len": len(raw_h),
                    "len_no_num": len(no_num),
                    "flag": len(raw_h) >= MAX_HEADING_CHARS,
                }
            )

    # 3. Structural anomalies
    # 3a. Duplicate headings
    heading_norm_map = defaultdict(list)
    for h in headings:
        key = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", h["text"]).strip().lower()
        heading_norm_map[key].append(h)
    duplicate_headings = {k: v for k, v in heading_norm_map.items() if len(v) > 1}

    # 3b. Duplicate body paragraphs (exact or normalized)
    body_paras = []
    ref_paras = []
    for sec in sections:
        if sec["name"].lower() in {"references", "bibliography"}:
            ref_paras.extend(p for p in sec["paragraphs"] if p["id"] != sec["heading_id"])
        else:
            body_paras.extend(sec["paragraphs"])

    para_text_map = defaultdict(list)
    for p in body_paras:
        norm_p = " ".join(p["text"].split()).lower()
        if len(norm_p) > 40:
            para_text_map[norm_p].append(p)
    duplicate_paragraphs = [plist for plist in para_text_map.values() if len(plist) > 1]

    # 3c. Emotion Modeling / GEW section check (Section 5 in R2; Section 6 when Section 3 is Materials and Methods)
    sec5 = next(
        (s for s in sections if re.search(r"\b(?:emotion|geneva emotion wheel)\b", s["name"], re.I)),
        next((s for s in sections if s["name"].startswith("5.")), None),
    )
    sec5_body = " ".join(p["text"] for p in sec5["paragraphs"][1:]) if sec5 else ""
    sec5_has_gew = bool(re.search(r"\b(geneva emotion wheel|gew|scherer)\b", sec5_body, re.I))

    # 3d. Chapter numbering / roadmap mismatch in Introduction
    intro_sec = next((s for s in sections if s["name"].lower() == "introduction"), None)
    intro_mentions_ch10 = False
    if intro_sec:
        intro_text = " ".join(p["text"] for p in intro_sec["paragraphs"])
        intro_mentions_ch10 = bool(re.search(r"\bchapter\s+10\b", intro_text, re.I))
    numbered_top_sections = [
        int(m.group(1))
        for h in headings
        for m in [re.match(r"^(\d+)\.\s+", h["text"])]
        if m
    ]
    max_chapter = max(numbered_top_sections) if numbered_top_sections else 0

    # 3e. Struck-through text (in mirror Markdown and optionally DOCX)
    md_strike_hits = []
    for p in paragraphs:
        if "~~" in p["text"] or "\u0336" in p["text"] or "\u0335" in p["text"]:
            md_strike_hits.append((p["id"], p["text"][:100]))
    docx_strike = check_docx_strikethrough(docx_path)

    # 3f. Table anomalies (empty rows, suspicious repeated headers)
    table_anomalies = []
    for t in tables:
        empty_rows = [i + 1 for i, row in enumerate(t["rows"]) if all(c == "" for c in row)]
        if empty_rows:
            table_anomalies.append(f"{t['title']}: contains completely empty spacer row(s) at row index {empty_rows}.")
    if len(tables) >= 2 and tables[0]["rows"] and tables[1]["rows"]:
        if tables[0]["rows"][0][-1] == tables[1]["rows"][0][-1]:
            table_anomalies.append(
                f"Table 2 header column 3 (`{tables[1]['rows'][0][-1]}`) duplicates Table 1's column 3 header (likely copy-paste error; caption `[P048]` expects Cultural UX examples)."
            )

    # 3g. Ungrounded quantitative targets & editorial/formatting flags
    quant_targets = []
    editorial_flags = []
    for p in body_paras:
        for m in re.finditer(r"\b\d+(?:[–-]\d+)?%", p["text"]):
            quant_targets.append((p["id"], m.group(0), p["text"][max(0, m.start() - 40) : m.end() + 40]))
        if "((" in p["text"]:
            editorial_flags.append((p["id"], "Double opening parenthesis `((`"))
        if re.search(r"\)\.[A-Z]", p["text"]):
            editorial_flags.append((p["id"], "Missing space after period following parenthesis `).X`"))
        if re.search(r"\bpre-\s+visit\b", p["text"], re.I):
            editorial_flags.append((p["id"], "Stray space inside hyphenated `pre- visit`"))
        if "PCI rule" in p["text"]:
            editorial_flags.append((p["id"], "References `PCI rule` (Peer Community In) instead of JCAA policy"))
        if re.search(r"\btaxonomy\b", p["text"], re.I):
            editorial_flags.append((p["id"], "Uses `taxonomy` instead of `typology`"))
        for uk_m in UK_SPELLING_RE.finditer(p["text"]):
            editorial_flags.append((p["id"], f"UK spelling token `{uk_m.group(0)}` (standardize to US English)"))

    # 4. References & Citations cross-check
    references = [parse_reference_entry(p["id"], p["text"]) for p in ref_paras]
    ref_index = defaultdict(list)
    for r in references:
        ref_index[(r["first_author_norm"], r["year_base"])].append(r)

    # Check alphabetical ordering of reference list (Harvard: single author before multi-author)
    alpha_issues = []
    prev_key = None
    prev_ref = None
    for r in references:
        cur_key = (r["first_author_norm"], 0 if r["author_count"] == 1 else 1, r["year"] or "")
        if prev_key is not None and cur_key < prev_key:
            alpha_issues.append(
                f"`[{r['id']}]` {r['first_author']} ({r['year']}) appears after `[{prev_ref['id']}]` {prev_ref['first_author']} ({prev_ref['year']})"
            )
        prev_key = cur_key
        prev_ref = r

    # Check duplicate (first_author, year) pairs needing a/b disambiguation
    ambiguous_ref_groups = {
        k: v for k, v in ref_index.items() if len(v) > 1
    }

    # Extract in-text citations from non-reference paragraphs
    citations = []
    for p in body_paras:
        citations.extend(extract_citations_from_paragraph(p["id"], p["text"]))

    matched_ref_ids = set()
    missing_citations = []
    ambiguous_citations = []
    author_mismatch_citations = []
    apa_amp_citations = []
    apa_comma_citations = []

    for c in citations:
        key = (c["first_author_norm"], c["year_base"])
        candidates = ref_index.get(key, [])
        if not candidates:
            missing_citations.append(c)
        else:
            for cand in candidates:
                matched_ref_ids.add(cand["id"])
            if len(candidates) > 1 and not re.search(r"[a-z]$", c["year"]):
                ambiguous_citations.append((c, candidates))
            # Check et al. / single-author mismatches
            if len(candidates) == 1:
                cand = candidates[0]
                if c["has_et_al"] and not cand["is_multi_author"]:
                    author_mismatch_citations.append(
                        (c, cand, f"In-text uses `et al.`, but reference `[{cand['id']}]` lists only 1 author ({cand['first_author']}).")
                    )
                elif (not c["has_et_al"]) and cand["author_count"] >= 3 and ("," not in c["author_str"] and "&" not in c["author_str"] and " and " not in c["author_str"]):
                    author_mismatch_citations.append(
                        (c, cand, f"In-text cites single surname (`{c['author_str']}`), but reference `[{cand['id']}]` has {cand['author_count']} authors (needs `et al.`).")
                    )
            else:
                # Multiple candidates, check if all are multi-author while citation omits et al.
                if all(cand["author_count"] >= 3 for cand in candidates) and not c["has_et_al"] and "&" not in c["author_str"] and " and " not in c["author_str"]:
                    author_mismatch_citations.append(
                        (c, candidates[0], f"In-text cites single surname (`{c['author_str']}`), but matching multi-author references have >=3 authors (needs `et al.` + `a`/`b`).")
                    )

        if c["has_amp"]:
            apa_amp_citations.append(c)
        if c["has_comma_before_year"]:
            apa_comma_citations.append(c)

    unused_references = [r for r in references if r["id"] not in matched_ref_ids]
    apa_formatted_refs = [
        r for r in references if r["has_apa_amp"] or r["has_month_in_year"] or r["has_apa_author_commas"]
    ]

    # Build Markdown report
    lines = [
        "# Baseline Manuscript Audit Report",
        "",
        f"- **Source mirror:** `{mirror_path.as_posix()}`",
        f"- **Source DOCX checked for strikethrough:** `{docx_path.as_posix() if docx_path and docx_path.is_file() else 'N/A'}`",
        f"- **Total paragraphs indexed:** {len(paragraphs)} (`[P001]`–`[{paragraphs[-1]['id']}]`)",
        f"- **Total tables:** {len(tables)}",
        "",
        "---",
        "",
        "## 1. Word Count Summary (JCAA Hard Cap: 5,000 words)",
        "",
        f"- **Exact total word count (`WORD_RE`, body + references + tables):** **{total_words:,} words** ({'PASS' if total_words <= MAX_TOTAL_WORDS else 'FAIL'}, {word_headroom:+,} words headroom)",
        f"- **Estimated MS Word count (`MS_WORD_EST`, URLs counted as 1 word):** **{ms_total_words:,} words** ({'PASS' if ms_total_words <= MAX_TOTAL_WORDS else 'FAIL'}, {ms_headroom:+,} words headroom)",
        f"- **Abstract word count (`[P007]`):** **{abstract_words} words** ({'PASS' if abstract_words <= MAX_ABSTRACT_WORDS else 'FAIL'} vs. 300-word cap)",
        "",
        "| Section ID | Section | Paragraphs | Words |",
        "|---|---|---:|---:|",
    ]
    for sid, sname, pcount, wcount in section_counts:
        lines.append(f"| `{sid}` | {sname} | {pcount} | {wcount} |")
    for ttitle, rcount, twcount in table_counts:
        lines.append(f"| Table | {ttitle} ({rcount} rows) | — | {twcount} |")
    lines.append(f"| **Total** | **Complete Manuscript** | **{len(paragraphs)}** | **{total_words}** |")
    lines.append("")

    # Section 2: Headings
    flagged_headings = [h for h in headings if h["flag"]]
    lines.extend(
        [
            "---",
            "",
            "## 2. Section Headings & Character Length Audit (JCAA Cap: < 75 characters)",
            "",
            f"- **Total section headings detected:** {len(headings)}",
            f"- **Headings >= 75 characters (FAIL):** **{len(flagged_headings)}**",
            f"- **Note:** In `inputs/original_submitted.docx`, all paragraphs use the `normal` style (headings are styled via manual bold/font size rather than Word Heading styles), so `extract_docx.py` did not prefix them with `#`.",
            "",
            "| ID | Heading | Full Length | Without Number | Status |",
            "|---|---|---:|---:|---|",
        ]
    )
    for h in headings:
        status = "**FLAG (>= 75)**" if h["flag"] else "OK"
        lines.append(f"| `[{h['id']}]` | {h['text']} | {h['len']} | {h['len_no_num']} | {status} |")
    lines.append("")

    # Section 3: Structural anomalies
    lines.extend(
        [
            "---",
            "",
            "## 3. Structural & Guardrail Anomalies",
            "",
            "### 3.1 Duplicate Headings",
        ]
    )
    if duplicate_headings:
        for k, hlist in duplicate_headings.items():
            ids = ", ".join(f"`[{h['id']}]`" for h in hlist)
            lines.append(f"- **Duplicate heading** `{k}` at {ids}")
    else:
        lines.append("- None (0 duplicate heading strings).")
    lines.append("")

    lines.append("### 3.2 Duplicate Body Paragraphs (Chapter 4 Duplicated in Chapter 5)")
    if duplicate_paragraphs:
        lines.append(f"- **CRITICAL:** Found **{len(duplicate_paragraphs)}** verbatim duplicated paragraph pairs:")
        for plist in duplicate_paragraphs:
            ids = " == ".join(f"`[{p['id']}]`" for p in plist)
            snippet = plist[0]["text"][:100].rstrip() + "..."
            lines.append(f"  - {ids}: \"{snippet}\"")
    else:
        lines.append("- None.")
    lines.append("")

    lines.append("### 3.3 Missing Emotion Modeling / Geneva Emotion Wheel (GEW) Content")
    if sec5 is None:
        lines.append("- **CRITICAL:** Emotion Modeling / GEW section heading not found.")
    elif not sec5_has_gew:
        lines.append(
            f"- **CRITICAL:** `{sec5['name']}` (`[{sec5['heading_id']}]`) contains **0 mentions** of the Geneva Emotion Wheel, GEW, or Scherer."
        )
    else:
        lines.append(f"- `{sec5['name']}` (`[{sec5['heading_id']}]`) contains GEW/emotion modeling content.")
    lines.append("")

    lines.append("### 3.4 Section Numbering & Roadmap Mismatches")
    if intro_mentions_ch10 and max_chapter < 10:
        lines.append(
            f"- **Roadmap mismatch (`[P012]`):** Introduction promises Chapters 3–10 (including Chapter 9 *integration in pipelines* and Chapter 10 *applicability*), but the manuscript only has sections up to **Section {max_chapter}** (`[P058]`)."
        )
    if any(h["text"] == "Introduction" for h in headings):
        lines.append("- **Inconsistent numbering:** `Introduction` (`[P009]`) is unnumbered while the next section begins at `2.` (`[P013]`).")
    lines.append("")

    lines.append("### 3.5 Struck-Through Text & Tracked Deletions")
    if md_strike_hits:
        for pid, snip in md_strike_hits:
            lines.append(f"- Markdown/Unicode strikethrough in `[{pid}]`: `{snip}`")
    else:
        lines.append("- **Markdown mirror:** 0 struck-through spans (`~~` or Unicode strikethrough).")
    if docx_strike["checked"]:
        lines.append(
            f"- **Source DOCX XML:** {len(docx_strike['active_strike'])} active strikethrough runs, {len(docx_strike['tracked_deletions'])} tracked deletions (`w:del`), and {docx_strike['disabled_strike_tags']} explicitly disabled `<w:strike w:val=\"0\"/>` tags."
        )
    lines.append("")

    lines.append("### 3.6 Table, Quantitative Target & Editorial Anomalies")
    for ta in table_anomalies:
        lines.append(f"- **Table anomaly:** {ta}")
    if quant_targets:
        for pid, val, ctx in quant_targets:
            lines.append(f"- **Ungrounded quantitative target (`[{pid}]`):** `{val}` in `...{ctx.strip()}...` (violates `GEMINI.md` guardrail; replace with directional Research Propositions).")
    for pid, msg in editorial_flags:
        lines.append(f"- **Editorial/formatting (`[{pid}]`):** {msg}.")
    lines.append("")

    # Section 4: Citations vs References
    lines.extend(
        [
            "---",
            "",
            "## 4. In-Text Citations vs. Reference List Cross-Check",
            "",
            f"- **Total in-text citation instances extracted:** {len(citations)}",
            f"- **Total entries in References section (`[P065]`–`[P092]`):** {len(references)}",
            f"- **Missing from Reference list:** **{len(set((c['first_author_norm'], c['year_base']) for c in missing_citations))}** unique works ({len(missing_citations)} in-text instances)",
            f"- **Unused Reference list entries:** **{len(unused_references)}**",
            f"- **Author/et al. mismatches:** **{len(author_mismatch_citations)}** instances",
            f"- **Ambiguous citations (same first author + year, missing `a`/`b`):** **{len(ambiguous_citations)}** instances across {len(ambiguous_ref_groups)} author-year groups",
            f"- **APA `&` in-text citations (must convert to `and`):** **{len(apa_amp_citations)}** instances",
            f"- **APA comma-before-year in-text citations (must remove comma for JCAA Harvard):** **{len(apa_comma_citations)}** instances",
            f"- **Alphabetical ordering violations in Reference list:** **{len(alpha_issues)}**",
            f"- **Reference entries with APA formatting (`&`, month in year, `Surname, I.`):** **{len(apa_formatted_refs)}**",
            "",
            "### 4.1 Citations Missing from the Reference List",
        ]
    )
    if missing_citations:
        grouped_missing = defaultdict(list)
        for c in missing_citations:
            grouped_missing[(c["author_str"], c["year"])].append(c["pid"])
        for (auth, yr), pids in sorted(grouped_missing.items()):
            lines.append(f"- **{auth} ({yr})** — cited in {', '.join(f'`[{p}]`' for p in pids)} — **NOT FOUND in References**.")
    else:
        lines.append("- None.")
    lines.append("")

    lines.append("### 4.2 Unused References (Present in Reference List, Never Cited in Text)")
    if unused_references:
        for r in unused_references:
            lines.append(f"- `[{r['id']}]` {r['first_author']} ({r['year']}): {r['raw'][:120]}...")
    else:
        lines.append("- None.")
    lines.append("")

    lines.append("### 4.3 Author / `et al.` Mismatches")
    if author_mismatch_citations:
        for c, cand, reason in author_mismatch_citations:
            lines.append(f"- `[{c['pid']}]` `{c['raw']}` → {reason}")
    else:
        lines.append("- None.")
    lines.append("")

    lines.append("### 4.4 Ambiguous Author-Year Citations (Need `a`/`b` Disambiguation)")
    if ambiguous_ref_groups:
        for (auth_norm, yr), rlist in sorted(ambiguous_ref_groups.items()):
            ref_ids = ", ".join(f"`[{r['id']}]`" for r in rlist)
            citing_pids = sorted({c["pid"] for c, _ in ambiguous_citations if (c["first_author_norm"], c["year_base"]) == (auth_norm, yr)})
            lines.append(
                f"- **{rlist[0]['first_author']} ({yr})** has {len(rlist)} reference entries ({ref_ids}); cited without `a`/`b` in {', '.join(f'`[{p}]`' for p in citing_pids) or 'none'}."
            )
    else:
        lines.append("- None.")
    lines.append("")

    lines.append("### 4.5 Reference List Alphabetical & Formatting Issues")
    if alpha_issues:
        for issue in alpha_issues:
            lines.append(f"- **Out of alphabetical order:** {issue}")
    if apa_formatted_refs:
        for r in apa_formatted_refs:
            lines.append(f"- **APA-formatted reference entry:** `[{r['id']}]` {r['first_author']} ({r['year']}) uses `&`, month in year, or `Surname, I.` punctuation.")
    if not alpha_issues and not apa_formatted_refs:
        lines.append("- None.")
    lines.append("")

    lines.append("### 4.6 In-Text Citations Requiring JCAA Harvard Conversion (`&` → `and`, remove comma before year)")
    lines.append("")
    lines.append("| Paragraph | Raw In-Text Citation | Issues |")
    lines.append("|---|---|---|")
    for c in citations:
        issues = []
        if c["has_amp"]:
            issues.append("APA `&` → `and`")
        if c["has_comma_before_year"]:
            issues.append("Comma before year")
        if issues:
            lines.append(f"| `[{c['pid']}]` | `{c['raw']}` | {', '.join(issues)} |")
    lines.append("")

    report_text = "\n".join(lines).rstrip() + "\n"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report_text, encoding="utf-8")
    return report_text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("working/manuscript_mirror.md"),
        help="paragraph-indexed Markdown mirror to audit",
    )
    parser.add_argument(
        "--docx",
        type=Path,
        default=Path("inputs/original_submitted.docx"),
        help="optional source DOCX for strikethrough XML verification",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working/baseline_audit_report.md"),
        help="destination audit report Markdown file",
    )
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"mirror file not found: {args.input}")

    generate_audit_report(args.input, args.docx, args.output)
    print(f"Wrote audit report to {args.output}")


if __name__ == "__main__":
    main()
