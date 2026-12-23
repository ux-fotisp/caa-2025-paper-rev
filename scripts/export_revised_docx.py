#!/usr/bin/env python3
"""Export finalized/revised Markdown to a JCAA-ready DOCX and verify word count.

Features:
  - Proper Word styles: Title, Heading 1, Heading 2, Normal.
  - Clean Markdown-to-Word tables with empty spacer rows removed, bold header
    rows, inline placement under Table N captions, and Table 2 header safeguard.
  - Extracts embedded Figure 1 and Figure 2 images from inputs/original_submitted.docx
    and embeds them directly above their matching Figure captions.
  - Optional --track-diff flag generates a Markdown diff summary comparing
    working/manuscript_mirror.md against the revised Markdown for JCAA review.
"""

import argparse
import difflib
import io
import os
import re
import sys
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Inches, Pt
except ImportError:
    print("python-docx is required; install it with: python -m pip install -r requirements.txt", file=sys.stderr)
    raise SystemExit(1)


WORD_RE = re.compile(r"\b[\w’'-]+\b", re.UNICODE)
PARAGRAPH_ID_RE = re.compile(r"^\[(P\d{3,})\]\s*")
TABLE_SECTION_RE = re.compile(r"^##\s+Table\s+(\d+)\b", re.I)
TABLE_CAPTION_RE = re.compile(r"^Table\s+(\d+)\b", re.I)
FIGURE_CAPTION_RE = re.compile(r"^Figure\s+(\d+)\b", re.I)
NUMBERED_H1_RE = re.compile(r"^\d+\.\s+[A-Z]")
NUMBERED_H2_RE = re.compile(r"^\d+\.\d+(?:\.\d+)*\.?\s+[A-Z]")

UNNUMBERED_H1 = {
    "abstract",
    "introduction",
    "conflict of interest disclosure",
    "funding",
    "acknowledgements",
    "acknowledgments",
    "references",
    "bibliography",
    "appendix",
}


INLINE_TOKEN_RE = re.compile(r"(\*\*[^*\n]+?\*\*|\*[^*\n]+?\*|`[^`\n]+?`)")


def clean_inline(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)

    def _strip(m: re.Match) -> str:
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            return tok[2:-2]
        return tok[1:-1]

    return INLINE_TOKEN_RE.sub(_strip, text)


def add_formatted_paragraph(document: Document, text: str, style: str = "Normal"):
    """Create a paragraph rendering Markdown *italic* and **bold** as Word runs while preserving URL underscores."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    p = document.add_paragraph(style=style)
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            p.add_run(text[pos : m.start()])
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            run = p.add_run(tok[2:-2])
            run.bold = True
        elif tok.startswith("*") and tok.endswith("*"):
            run = p.add_run(tok[1:-1])
            run.italic = True
        else:
            p.add_run(tok[1:-1])
        pos = m.end()
    if pos < len(text):
        p.add_run(text[pos:])
    return p


def parse_table_row(line: str) -> List[str]:
    return [clean_inline(cell.strip()) for cell in line.strip().strip("|").split("|")]


def extract_figure_images(source_docx: Optional[Path]) -> Dict[int, Tuple[str, bytes]]:
    """Extract embedded images from source DOCX keyed by 1-based figure number."""
    images: Dict[int, Tuple[str, bytes]] = {}
    if not source_docx or not source_docx.is_file():
        return images
    with zipfile.ZipFile(source_docx, "r") as zf:
        media_names = sorted(
            n for n in zf.namelist() if n.startswith("word/media/") and not n.endswith("/")
        )
        for name in media_names:
            m = re.search(r"image(\d+)", Path(name).stem, re.I)
            fig_num = int(m.group(1)) if m else len(images) + 1
            images[fig_num] = (Path(name).name, zf.read(name))
    return images


def add_styled_table(document: Document, table_num: Optional[int], headers: List[str], rows: List[List[str]]):
    """Add a clean Word table without empty spacer rows and with bold headers."""
    # Fix known copy-paste bug in Table 2 column 3 header if still present
    fixed_headers = list(headers)
    if (
        table_num == 2
        and len(fixed_headers) >= 3
        and fixed_headers[0].lower().startswith("ueq-s")
        and fixed_headers[2].strip().lower() == "context-aware with personas"
    ):
        fixed_headers[2] = "Example in Cultural UX"

    # Drop completely empty spacer rows
    clean_rows = [r for r in rows if any(cell.strip() for cell in r)]
    cols = max(1, len(fixed_headers))
    table = document.add_table(rows=1, cols=cols)
    table.style = "Table Grid"

    for col_idx, val in enumerate(fixed_headers):
        cell = table.rows[0].cells[col_idx]
        cell.text = ""
        run = cell.paragraphs[0].add_run(val)
        run.bold = True

    for row in clean_rows:
        cells = table.add_row().cells
        for col_idx in range(cols):
            cells[col_idx].text = row[col_idx] if col_idx < len(row) else ""


def pre_extract_trailing_tables(lines: List[str]) -> Tuple[List[str], Dict[int, Tuple[List[str], List[List[str]]]]]:
    """Extract `## Table N` blocks so they can be placed inline under `Table N` captions."""
    kept_lines: List[str] = []
    tables_by_num: Dict[int, Tuple[List[str], List[List[str]]]] = {}
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        m_tab = TABLE_SECTION_RE.match(stripped)
        if m_tab:
            t_num = int(m_tab.group(1))
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i < len(lines) and lines[i].strip().startswith("|"):
                headers = parse_table_row(lines[i])
                i += 1
                if i < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i]):
                    i += 1
                rows = []
                while i < len(lines) and lines[i].strip().startswith("|"):
                    rows.append(parse_table_row(lines[i]))
                    i += 1
                tables_by_num[t_num] = (headers, rows)
                continue
        kept_lines.append(lines[i])
        i += 1
    return kept_lines, tables_by_num


def export_markdown(markdown_path: Path, output_path: Path, source_docx: Optional[Path] = None) -> Tuple[Document, Dict]:
    raw_lines = markdown_path.read_text(encoding="utf-8").splitlines()
    lines, trailing_tables = pre_extract_trailing_tables(raw_lines)
    figure_images = extract_figure_images(source_docx)

    document = Document()
    placed_tables = set()
    placed_figures = set()
    in_references = False
    index = 0

    while index < len(lines):
        line = lines[index].strip()
        if not line or line == "# Manuscript mirror":
            index += 1
            continue

        # Inline Markdown table directly in text
        if line.startswith("|") and index + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[index + 1]):
            headers = parse_table_row(line)
            index += 2
            rows = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                rows.append(parse_table_row(lines[index]))
                index += 1
            add_styled_table(document, None, headers, rows)
            continue

        pid_match = PARAGRAPH_ID_RE.match(line)
        pid = pid_match.group(1) if pid_match else None
        text = PARAGRAPH_ID_RE.sub("", line).strip()

        # Check for Figure N caption -> insert embedded image right before caption
        fig_match = FIGURE_CAPTION_RE.match(text)
        if fig_match and not in_references:
            fig_num = int(fig_match.group(1))
            if fig_num in figure_images and fig_num not in placed_figures:
                img_name, img_bytes = figure_images[fig_num]
                img_para = document.add_paragraph()
                img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                img_para.add_run().add_picture(io.BytesIO(img_bytes), width=Inches(5.8))
                placed_figures.add(fig_num)
            cap_para = document.add_paragraph(style="Normal")
            cap_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cap_run = cap_para.add_run(clean_inline(text))
            cap_run.italic = True
            index += 1
            continue

        # Check for Table N caption -> insert caption then matching trailing table inline
        tab_cap_match = TABLE_CAPTION_RE.match(text)
        if tab_cap_match and not in_references:
            tab_num = int(tab_cap_match.group(1))
            cap_para = document.add_paragraph(style="Normal")
            cap_run = cap_para.add_run(clean_inline(text))
            cap_run.bold = True
            if tab_num in trailing_tables and tab_num not in placed_tables:
                headers, rows = trailing_tables[tab_num]
                add_styled_table(document, tab_num, headers, rows)
                placed_tables.add(tab_num)
            index += 1
            continue

        # Proper Word heading/title detection
        if pid == "P001":
            document.add_heading(clean_inline(text), level=0)  # Title style
        elif text.startswith("#"):
            heading = text.lstrip("#").strip()
            level = len(text) - len(text.lstrip("#"))
            document.add_heading(clean_inline(heading), level=min(level, 9))
            if heading.lower() in {"references", "bibliography"}:
                in_references = True
        elif not in_references and text.lower() in UNNUMBERED_H1:
            document.add_heading(clean_inline(text), level=1)
            if text.lower() in {"references", "bibliography"}:
                in_references = True
        elif not in_references and NUMBERED_H2_RE.match(text) and not text.endswith(".") and len(text) < 160:
            document.add_heading(clean_inline(text), level=2)
        elif not in_references and NUMBERED_H1_RE.match(text) and not text.endswith(".") and len(text) < 160 and pid not in {"P002", "P003", "P004", "P005"}:
            document.add_heading(clean_inline(text), level=1)
        elif text.startswith(("- ", "* ", "+ ")):
            add_formatted_paragraph(document, text[2:], style="List Bullet")
        else:
            p = add_formatted_paragraph(document, text, style="Normal")
            if in_references:
                p.paragraph_format.space_after = Pt(4)

        index += 1

    # Append any trailing tables that did not have a matching Table N caption
    for tab_num, (headers, rows) in sorted(trailing_tables.items()):
        if tab_num not in placed_tables:
            document.add_heading(f"Table {tab_num}", level=2)
            add_styled_table(document, tab_num, headers, rows)
            placed_tables.add(tab_num)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)

    stats = {
        "paragraphs": len(document.paragraphs),
        "tables": len(document.tables),
        "images_embedded": len(placed_figures),
        "styles_used": sorted({p.style.name for p in document.paragraphs if p.text.strip() and p.style}),
    }
    return document, stats


def parse_indexed_paragraphs(md_path: Path) -> Dict[str, str]:
    result: Dict[str, str] = {}
    for line in md_path.read_text(encoding="utf-8").splitlines():
        m = PARAGRAPH_ID_RE.match(line.strip())
        if m:
            result[m.group(1)] = PARAGRAPH_ID_RE.sub("", line.strip()).strip()
    return result


def generate_diff_summary(baseline_path: Path, revised_path: Path, diff_output: Path):
    """Generate a structured Markdown diff summary comparing baseline vs revised."""
    base_paras = parse_indexed_paragraphs(baseline_path)
    rev_paras = parse_indexed_paragraphs(revised_path)

    all_ids = sorted(set(base_paras) | set(rev_paras))
    added = [pid for pid in all_ids if pid not in base_paras]
    removed = [pid for pid in all_ids if pid not in rev_paras]
    modified = [pid for pid in all_ids if pid in base_paras and pid in rev_paras and base_paras[pid] != rev_paras[pid]]

    base_words = len(WORD_RE.findall(baseline_path.read_text(encoding="utf-8")))
    rev_words = len(WORD_RE.findall(revised_path.read_text(encoding="utf-8")))

    lines = [
        "# Revision Diff Summary (JCAA Resubmission Review)",
        "",
        f"- **Baseline:** `{baseline_path.as_posix()}`",
        f"- **Revised:** `{revised_path.as_posix()}`",
        f"- **Paragraphs modified:** {len(modified)} | **Added:** {len(added)} | **Removed:** {len(removed)}",
        f"- **Raw Markdown word delta:** {base_words:,} -> {rev_words:,} ({rev_words - base_words:+,})",
        "",
    ]

    if not (added or removed or modified):
        lines.append("No paragraph-level differences detected between baseline and target.")
    else:
        lines.append("## Paragraph-Level Changes")
        lines.append("")
        for pid in all_ids:
            if pid in removed:
                lines.append(f"### `[{pid}]` REMOVED")
                lines.append(f"- **Original:** {base_paras[pid]}")
                lines.append("")
            elif pid in added:
                lines.append(f"### `[{pid}]` ADDED")
                lines.append(f"- **Revised:** {rev_paras[pid]}")
                lines.append("")
            elif pid in modified:
                lines.append(f"### `[{pid}]` MODIFIED")
                diff_lines = list(
                    difflib.unified_diff(
                        [base_paras[pid]],
                        [rev_paras[pid]],
                        fromfile="baseline",
                        tofile="revised",
                        lineterm="",
                    )
                )
                lines.append("```diff")
                lines.extend(diff_lines[2:])
                lines.append("```")
                lines.append("")

    diff_output.parent.mkdir(parents=True, exist_ok=True)
    diff_output.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def document_word_count(document: Document) -> int:
    parts = [paragraph.text for paragraph in document.paragraphs]
    parts.extend(cell.text for table in document.tables for row in table.rows for cell in row.cells)
    return len(WORD_RE.findall("\n".join(parts)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "markdown",
        nargs="?",
        type=Path,
        default=Path("working/manuscript_revised.md"),
        help="revised Markdown manuscript (default: working/manuscript_revised.md)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working/revised_manuscript.docx"),
        help="destination DOCX",
    )
    parser.add_argument(
        "--source-docx",
        type=Path,
        default=Path("inputs/original_submitted.docx"),
        help="source DOCX from which Figure 1 & Figure 2 images are extracted",
    )
    parser.add_argument(
        "--track-diff",
        action="store_true",
        help="generate working/revision_diff_summary.md comparing baseline mirror vs revised Markdown",
    )
    parser.add_argument(
        "--baseline",
        type=Path,
        default=Path("working/manuscript_mirror.md"),
        help="baseline Markdown mirror for --track-diff",
    )
    parser.add_argument(
        "--diff-output",
        type=Path,
        default=Path("working/revision_diff_summary.md"),
        help="destination diff summary file for --track-diff",
    )
    parser.add_argument("--max-words", type=int, default=5000, help="maximum allowed word count")
    args = parser.parse_args()

    if args.max_words < 1:
        parser.error("--max-words must be positive")
    if not args.markdown.is_file():
        parser.error(f"Markdown manuscript not found: {args.markdown}")

    source_docx = Path(__file__).resolve().parents[1] / "inputs/original_submitted.docx"
    if args.output.resolve() == source_docx.resolve() or (
        source_docx.is_file() and args.output.exists() and os.path.samefile(args.output, source_docx)
    ):
        parser.error("output must not overwrite inputs/original_submitted.docx")

    document, stats = export_markdown(args.markdown, args.output, args.source_docx)
    total_words = document_word_count(document)
    print(f"Exported revised manuscript to {args.output}")
    print(f"Final word count: {total_words} (cap: {args.max_words})")
    print(f"Styles used: {', '.join(stats['styles_used'])}")
    print(f"Tables: {stats['tables']} | Embedded figures: {stats['images_embedded']}")

    if args.track_diff:
        if not args.baseline.is_file():
            parser.error(f"baseline mirror not found for --track-diff: {args.baseline}")
        generate_diff_summary(args.baseline, args.markdown, args.diff_output)
        print(f"Wrote diff summary to {args.diff_output}")

    if total_words > args.max_words:
        print(f"Error: manuscript exceeds the {args.max_words}-word limit.", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
