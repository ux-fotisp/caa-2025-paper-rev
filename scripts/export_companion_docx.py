#!/usr/bin/env python3
"""Export clean A4 Roboto companion Markdown deliverables to DOCX.

Matches the typography and layout of response_to_reviewers_submission.docx:
  - A4 page (8.27" x 11.69"), margins 0.85" top/bottom, 0.80" left/right.
  - Roboto throughout: 15pt bold H1, 12.5pt bold H2, 11pt bold H3,
    10.5pt body/lists, 9.5pt bold shaded (#F2F4F7) table headers,
    9.0pt table body cells on Table Grid.
  - Recursive inline parser strips nested backticks inside *italic* and **bold**
    spans so zero literal Markdown delimiters remain in DOCX runs.
"""

import argparse
import re
from pathlib import Path
from typing import List, Optional, Tuple

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

FONT_FAMILY = "Roboto"
HEADER_FILL = "F2F4F7"
BORDER_COLOR = "D0D5DD"
PRINT_WIDTH_IN = 6.67  # 8.27 - 0.80 - 0.80

HEADING_RE = re.compile(r"^(#{1,3})\s+(.*)$")
BULLET_RE = re.compile(r"^[-*]\s+(.*)$")
NUMBERED_RE = re.compile(r"^(\d+\.)\s+(.*)$")
HR_RE = re.compile(r"^-{3,}$")
INLINE_SPAN_RE = re.compile(r"(\*\*\*[^*\n]+?\*\*\*|\*\*[^\n]+?\*\*|\*[^*\n]+?\*|`[^`\n]+?`|\^[^^\n]+?\^)")


def set_run_font(
    run,
    size_pt: float,
    bold: bool = False,
    italic: bool = False,
    color: Optional[str] = None,
    superscript: bool = False,
):
    run.font.name = FONT_FAMILY
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    if superscript:
        run.font.superscript = True
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    rpr = run._r.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT_FAMILY)


def _append_inline_runs(
    paragraph,
    text: str,
    size_pt: float,
    bold: bool = False,
    italic: bool = False,
    color: Optional[str] = None,
):
    """Recursively render ***bold-italic***, **bold**, *italic*, `code`, and ^superscript^ spans cleanly."""
    # Unwrap markdown links [label](url) -> label
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Strip any unbalanced outer backticks only after parsing valid spans
    pos = 0
    for m in INLINE_SPAN_RE.finditer(text):
        if m.start() > pos:
            chunk = text[pos : m.start()].replace("`", "")
            if chunk:
                run = paragraph.add_run(chunk)
                set_run_font(run, size_pt, bold=bold, italic=italic, color=color)
        tok = m.group(0)
        if tok.startswith("***") and tok.endswith("***") and len(tok) > 6:
            _append_inline_runs(paragraph, tok[3:-3], size_pt, bold=True, italic=True, color=color)
        elif tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            _append_inline_runs(paragraph, tok[2:-2], size_pt, bold=True, italic=italic, color=color)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            _append_inline_runs(paragraph, tok[1:-1], size_pt, bold=bold, italic=True, color=color)
        elif tok.startswith("^") and tok.endswith("^") and len(tok) > 2:
            inner = tok[1:-1].replace("`", "")
            if inner:
                run = paragraph.add_run(inner)
                set_run_font(run, size_pt, bold=bold, italic=italic, color=color, superscript=True)
        elif tok.startswith("`") and tok.endswith("`") and len(tok) > 2:
            # Render code spans cleanly as Roboto (stripping backtick delimiters)
            inner = tok[1:-1].replace("`", "")
            if inner:
                run = paragraph.add_run(inner)
                set_run_font(run, size_pt, bold=bold, italic=italic, color=color)
        pos = m.end()
    if pos < len(text):
        tail = text[pos:].replace("`", "")
        if tail:
            run = paragraph.add_run(tail)
            set_run_font(run, size_pt, bold=bold, italic=italic, color=color)


def _set_cell_shading(cell, fill_hex: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in list(tc_pr.findall(qn("w:shd"))):
        tc_pr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tc_pr.append(shd)


def _set_cell_margins(cell, top: int = 60, bottom: int = 60, left: int = 90, right: int = 90):
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in list(tc_pr.findall(qn("w:tcMar"))):
        tc_pr.remove(old)
    tc_mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def _set_table_borders(table, color: str = BORDER_COLOR):
    tbl_pr = table._tbl.tblPr
    for old in list(tbl_pr.findall(qn("w:tblBorders"))):
        tbl_pr.remove(old)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tbl_pr.append(borders)


def _set_row_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    if tr_pr.find(qn("w:tblHeader")) is None:
        tr_pr.append(OxmlElement("w:tblHeader"))
    if tr_pr.find(qn("w:cantSplit")) is None:
        tr_pr.append(OxmlElement("w:cantSplit"))


def _set_row_cant_split(row):
    tr_pr = row._tr.get_or_add_trPr()
    if tr_pr.find(qn("w:cantSplit")) is None:
        tr_pr.append(OxmlElement("w:cantSplit"))


def _set_table_col_widths(table, widths_in: List[float]):
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(int(round(sum(widths_in) * 1440))))
    tbl_w.set(qn("w:type"), "dxa")

    tbl_grid = table._tbl.find(qn("w:tblGrid"))
    if tbl_grid is not None:
        for child in list(tbl_grid):
            tbl_grid.remove(child)
        for w_in in widths_in:
            gc = OxmlElement("w:gridCol")
            gc.set(qn("w:w"), str(int(round(w_in * 1440))))
            tbl_grid.append(gc)

    for row in table.rows:
        for idx, w_in in enumerate(widths_in):
            cell = row.cells[idx]
            tc_pr = cell._tc.get_or_add_tcPr()
            for old in list(tc_pr.findall(qn("w:tcW"))):
                tc_pr.remove(old)
            tc_w = OxmlElement("w:tcW")
            tc_w.set(qn("w:w"), str(int(round(w_in * 1440))))
            tc_w.set(qn("w:type"), "dxa")
            tc_pr.append(tc_w)


def _compute_col_widths(header: List[str], rows: List[List[str]]) -> List[float]:
    ncols = len(header)
    if ncols == 4 and "Comment ID" in header[0] and "Status" in header[1]:
        return [1.80, 0.78, 2.44, 1.65]
    if ncols == 4 and header[0].strip().lower() == "item id":
        return [0.72, 1.05, 3.10, 1.80]
    if ncols == 3:
        return [1.45, 1.65, 3.57]
    if ncols == 5:
        return [1.10, 1.10, 1.72, 0.90, 1.85]
    if ncols == 6:
        return [1.15, 0.85, 1.25, 1.20, 0.92, 1.30]
    # Fallback proportional by average text length (clamped)
    avg_lens = []
    for c in range(ncols):
        samples = [len(header[c])] + [len(r[c]) for r in rows if c < len(r)]
        avg_lens.append(max(8.0, min(60.0, sum(samples) / len(samples))))
    total = sum(avg_lens)
    return [PRINT_WIDTH_IN * (a / total) for a in avg_lens]


def _parse_md_table(lines: List[str], start: int) -> Tuple[List[str], List[List[str]], int]:
    def _split_row(line: str) -> List[str]:
        return [c.strip() for c in line.strip().strip("|").split("|")]

    header = _split_row(lines[start])
    i = start + 1
    if i < len(lines) and re.match(r"^\|?[\s:\-|]+\|?$", lines[i].strip()):
        i += 1
    rows: List[List[str]] = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        row = _split_row(lines[i])
        while len(row) < len(header):
            row.append("")
        rows.append(row[: len(header)])
        i += 1
    return header, rows, i


def _add_table(document: Document, header: List[str], rows: List[List[str]]):
    table = document.add_table(rows=1 + len(rows), cols=len(header))
    table.style = "Table Grid"
    _set_table_borders(table)

    hdr_row = table.rows[0]
    _set_row_header(hdr_row)
    for ci, htext in enumerate(header):
        cell = hdr_row.cells[ci]
        _set_cell_shading(cell, HEADER_FILL)
        _set_cell_margins(cell, top=70, bottom=70, left=85, right=85)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.08
        _append_inline_runs(p, htext, size_pt=9.5, bold=True)

    for ri, rdata in enumerate(rows):
        row = table.rows[ri + 1]
        _set_row_cant_split(row)
        for ci, ctext in enumerate(rdata):
            cell = row.cells[ci]
            _set_cell_margins(cell, top=55, bottom=55, left=85, right=85)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.08
            _append_inline_runs(p, ctext, size_pt=9.0, bold=False)

    _set_table_col_widths(table, _compute_col_widths(header, rows))

    spacer = document.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(6)


def export_companion_docx(md_path: Path, out_path: Path):
    document = Document()

    # Configure A4 page & margins matching response_to_reviewers_submission.docx
    section = document.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.85)
    section.bottom_margin = Inches(0.85)
    section.left_margin = Inches(0.80)
    section.right_margin = Inches(0.80)

    # Set Normal base font
    normal = document.styles["Normal"]
    normal.font.name = FONT_FAMILY
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.15

    lines = md_path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()
        if not stripped or HR_RE.match(stripped) or (stripped.startswith("<!--") and stripped.endswith("-->")):
            i += 1
            continue

        if stripped.startswith(">"):
            quote_parts = [stripped.lstrip(">").strip()]
            i += 1
            while i < len(lines) and lines[i].strip().startswith(">"):
                q_line = lines[i].strip().lstrip(">").strip()
                if q_line:
                    quote_parts.append(q_line)
                i += 1
            p = document.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.28)
            p.paragraph_format.right_indent = Inches(0.20)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.14
            _append_inline_runs(p, " ".join(quote_parts), size_pt=10.0)
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and "|" in lines[i + 1]:
            header, rows, i = _parse_md_table(lines, i)
            _add_table(document, header, rows)
            continue

        m_h = HEADING_RE.match(stripped)
        if m_h:
            level = len(m_h.group(1))
            htext = m_h.group(2).strip()
            p = document.add_paragraph()
            p.paragraph_format.keep_with_next = True
            if level == 1:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(6)
                _append_inline_runs(p, htext, size_pt=15.0, bold=True)
            elif level == 2:
                p.paragraph_format.space_before = Pt(11)
                p.paragraph_format.space_after = Pt(4)
                _append_inline_runs(p, htext, size_pt=12.5, bold=True)
            else:
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.space_after = Pt(3)
                _append_inline_runs(p, htext, size_pt=11.0, bold=True)
            i += 1
            continue

        m_b = BULLET_RE.match(stripped)
        if m_b:
            p = document.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.24)
            p.paragraph_format.first_line_indent = Inches(-0.14)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.13
            b_run = p.add_run("• ")
            set_run_font(b_run, 10.5)
            _append_inline_runs(p, m_b.group(1).strip(), size_pt=10.5)
            i += 1
            continue

        m_n = NUMBERED_RE.match(stripped)
        if m_n:
            p = document.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.24)
            p.paragraph_format.first_line_indent = Inches(-0.18)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.13
            n_run = p.add_run(f"{m_n.group(1)} ")
            set_run_font(n_run, 10.5)
            _append_inline_runs(p, m_n.group(2).strip(), size_pt=10.5)
            i += 1
            continue

        # Regular paragraph: merge consecutive non-empty plain lines (respecting two-space breaks)
        para_parts = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if (
                not nxt
                or HR_RE.match(nxt)
                or HEADING_RE.match(nxt)
                or BULLET_RE.match(nxt)
                or NUMBERED_RE.match(nxt)
                or nxt.startswith("|")
                or nxt.startswith(">")
                or nxt.startswith("<!--")
            ):
                break
            if raw.endswith("  "):
                p = document.add_paragraph()
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.13
                _append_inline_runs(p, " ".join(para_parts), size_pt=10.5)
                para_parts = [nxt]
            else:
                para_parts.append(nxt)
            raw = lines[i]
            i += 1

        p = document.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4.5)
        p.paragraph_format.line_spacing = 1.14
        _append_inline_runs(p, " ".join(para_parts), size_pt=10.5)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(out_path)
    print(f"Exported {md_path} -> {out_path} ({len(document.paragraphs)} paragraphs, {len(document.tables)} tables)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_md", type=Path, help="source Markdown file")
    parser.add_argument("output_docx", type=Path, help="destination DOCX file")
    args = parser.parse_args()
    if not args.input_md.is_file():
        parser.error(f"input file not found: {args.input_md}")
    export_companion_docx(args.input_md, args.output_docx)


if __name__ == "__main__":
    main()
