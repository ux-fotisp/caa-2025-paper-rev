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
from copy import deepcopy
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
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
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


INLINE_TOKEN_RE = re.compile(r"(\*\*[^*\n]+?\*\*|\*[^*\n]+?\*|`[^`\n]+?`|\^[^^\n]+?\^)")
URL_RE = re.compile(r"https?://\S+")


def clean_inline(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)

    def _strip(m: re.Match) -> str:
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            return tok[2:-2]
        return tok[1:-1]

    return INLINE_TOKEN_RE.sub(_strip, text)


def add_formatted_paragraph(document: Document, text: str, style: str = "Normal"):
    """Create a paragraph rendering Markdown *italic*, **bold**, and ^superscript^ as Word runs while preserving URL underscores."""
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
        elif tok.startswith("^") and tok.endswith("^"):
            run = p.add_run(tok[1:-1])
            run.font.superscript = True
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


LEADIN_RE = re.compile(r"^((?:Step\s+\d+:[^:]+:|(?:Table|Figure)\s+\d+\s*-))\s*(.*)$")


def _rpr_is_italic(rpr) -> bool:
    if rpr is None:
        return False
    el = rpr.find(qn("w:i"))
    if el is None:
        return False
    val = el.get(qn("w:val"))
    return val not in {"0", "false", "False"}


def _rpr_is_bold(rpr) -> bool:
    if rpr is None:
        return False
    el = rpr.find(qn("w:b"))
    if el is None:
        return False
    val = el.get(qn("w:val"))
    return val not in {"0", "false", "False"}


def _get_dominant_rpr(p_el, prefer_non_italic: bool = True, strip_color: bool = True):
    """Return a clean deepcopy of the dominant run <w:rPr> in p_el by character weight."""
    weights: Dict[str, Tuple[int, object]] = {}
    non_italic_weights: Dict[str, Tuple[int, object]] = {}

    for r in p_el.iter(qn("w:r")):
        txt = "".join(t.text or "" for t in r.findall(qn("w:t")))
        if not txt.strip():
            continue
        rpr = r.find(qn("w:rPr"))
        key = str(rpr.xml) if rpr is not None else "__NONE__"
        prev_w, _ = weights.get(key, (0, rpr))
        weights[key] = (prev_w + len(txt), rpr)
        if not _rpr_is_italic(rpr):
            prev_ni, _ = non_italic_weights.get(key, (0, rpr))
            non_italic_weights[key] = (prev_ni + len(txt), rpr)

    pool = non_italic_weights if (prefer_non_italic and non_italic_weights) else weights
    if not pool:
        pPr = p_el.find(qn("w:pPr"))
        p_rpr = pPr.find(qn("w:rPr")) if pPr is not None else None
        cloned = deepcopy(p_rpr) if p_rpr is not None else None
    else:
        _, best_rpr = max(pool.values(), key=lambda item: item[0])
        cloned = deepcopy(best_rpr) if best_rpr is not None else None

    if cloned is None:
        return None
    drop_tags = ["w:strike", "w:dstrike", "w:highlight", "w:shd", "w:u", "w:vertAlign"]
    if strip_color:
        drop_tags.append("w:color")
    for tag in drop_tags:
        for el in list(cloned.findall(qn(tag))):
            cloned.remove(el)
    return cloned


def _paragraph_has_bold_leadin(p_el) -> bool:
    """Return True if the first non-empty run of p_el is bold while a longer later run is non-bold."""
    runs = []
    for r in p_el.iter(qn("w:r")):
        txt = "".join(t.text or "" for t in r.findall(qn("w:t")))
        if txt.strip():
            runs.append((_rpr_is_bold(r.find(qn("w:rPr"))), len(txt)))
    if len(runs) < 2:
        return False
    return runs[0][0] and any((not is_b) and length > runs[0][1] for is_b, length in runs[1:])


def _build_xml_run(text: str, base_rpr, italic: bool = False, bold: bool = False, superscript: bool = False):
    r = OxmlElement("w:r")
    rpr = deepcopy(base_rpr) if base_rpr is not None else OxmlElement("w:rPr")
    if italic:
        for tag in ("w:i", "w:iCs"):
            for el in list(rpr.findall(qn(tag))):
                rpr.remove(el)
        rpr.append(OxmlElement("w:i"))
    if bold:
        for tag in ("w:b", "w:bCs"):
            for el in list(rpr.findall(qn(tag))):
                rpr.remove(el)
        rpr.append(OxmlElement("w:b"))
    if superscript:
        for el in list(rpr.findall(qn("w:vertAlign"))):
            rpr.remove(el)
        va = OxmlElement("w:vertAlign")
        va.set(qn("w:val"), "superscript")
        rpr.append(va)
    if len(rpr) > 0:
        r.append(rpr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def _clear_p_runs(p_el):
    """Remove all run/hyperlink/revision content children from <w:p>, preserving <w:pPr>."""
    drop_tags = {
        qn("w:r"),
        qn("w:hyperlink"),
        qn("w:ins"),
        qn("w:del"),
        qn("w:fldSimple"),
        qn("w:smartTag"),
    }
    for child in list(p_el):
        if child.tag in drop_tags:
            p_el.remove(child)


def _populate_p_runs(p_el, text: str, base_rpr, preserve_step_bold: bool = False):
    """Render text with Markdown *italic*, **bold**, and ^superscript^ spans into <w:p> using base_rpr."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    remainder = text
    if preserve_step_bold:
        m_step = LEADIN_RE.match(text)
        if m_step:
            p_el.append(_build_xml_run(m_step.group(1), base_rpr, bold=True))
            if m_step.group(2):
                remainder = " " + m_step.group(2)
            else:
                remainder = ""

    pos = 0
    for m in INLINE_TOKEN_RE.finditer(remainder):
        if m.start() > pos:
            p_el.append(_build_xml_run(remainder[pos : m.start()], base_rpr))
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            p_el.append(_build_xml_run(tok[2:-2], base_rpr, bold=True))
        elif tok.startswith("*") and tok.endswith("*"):
            p_el.append(_build_xml_run(tok[1:-1], base_rpr, italic=True))
        elif tok.startswith("^") and tok.endswith("^"):
            p_el.append(_build_xml_run(tok[1:-1], base_rpr, superscript=True))
        else:
            p_el.append(_build_xml_run(tok[1:-1], base_rpr))
        pos = m.end()
    if pos < len(remainder):
        p_el.append(_build_xml_run(remainder[pos:], base_rpr))


def _update_cell_in_place(cell, new_text: str):
    """Replace a table cell's text in-place while preserving its original <w:pPr> and dominant <w:rPr>."""
    if not cell.paragraphs:
        return
    p0 = cell.paragraphs[0]
    if p0.text.strip() == new_text.strip() and len(cell.paragraphs) == 1:
        return
    base_rpr = _get_dominant_rpr(p0._p, prefer_non_italic=True)
    _clear_p_runs(p0._p)
    _populate_p_runs(p0._p, new_text, base_rpr, preserve_step_bold=False)
    for extra_p in cell.paragraphs[1:]:
        extra_p._p.getparent().remove(extra_p._p)


def _replace_media_in_docx(docx_path: Path, figures_dir: Optional[Path]) -> int:
    """Replace word/media/image1.jpg / image2.jpg inside a saved DOCX if matching overrides exist."""
    if not figures_dir or not figures_dir.is_dir():
        return 0
    replacements = {}
    for fname in ("image1.jpg", "image2.jpg"):
        override = figures_dir / fname
        if override.is_file():
            replacements[f"word/media/{fname}"] = override.read_bytes()
    if not replacements:
        return 0

    tmp_path = docx_path.with_suffix(".docx.tmp")
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = replacements.get(item.filename, zin.read(item.filename))
            zout.writestr(item, data)
    os.replace(tmp_path, docx_path)
    return len(replacements)


def export_from_template(
    markdown_path: Path,
    output_path: Path,
    source_docx: Path,
    figures_dir: Optional[Path] = None,
) -> Tuple[Document, Dict]:
    """Clone source_docx in-place so page setup, fonts, spacing, figures, and table styles match 1:1."""
    raw_lines = markdown_path.read_text(encoding="utf-8").splitlines()
    kept_lines, trailing_tables = pre_extract_trailing_tables(raw_lines)

    revised_entries: List[Tuple[str, str]] = []
    for line in kept_lines:
        stripped = line.strip()
        if not stripped or stripped == "# Manuscript mirror":
            continue
        m = PARAGRAPH_ID_RE.match(stripped)
        if m:
            pid = m.group(1)
            text = PARAGRAPH_ID_RE.sub("", stripped).strip()
            revised_entries.append((pid, text))

    document = Document(source_docx)

    # Map non-empty original body paragraphs 1-to-1 to [P001..P092] (matching extract_docx.py)
    orig_para_map: Dict[str, object] = {}
    para_num = 0
    for p in document.paragraphs:
        if p.text.strip():
            para_num += 1
            orig_para_map[f"P{para_num:03d}"] = p

    # Capture canonical XML style prototypes before mutating any paragraph
    def _proto(pid_key: str):
        el = orig_para_map[pid_key]._p
        pPr = el.find(qn("w:pPr"))
        pPr_copy = deepcopy(pPr) if pPr is not None else None
        if pPr_copy is not None:
            for np in list(pPr_copy.findall(qn("w:numPr"))):
                pPr_copy.remove(np)
        return pPr_copy, _get_dominant_rpr(el, prefer_non_italic=True, strip_color=True)

    proto_h1_top = _proto("P013")   # 2. Research Context... (bold, non-italic, Roboto 13pt, no numPr)
    proto_h1 = _proto("P021")       # 3. Cultural User Experience... (bold, non-italic, Roboto 13pt, spacing 280/280)
    proto_h2 = _proto("P018")       # 2.1 Theoretical Contribution... (bold, non-italic, Roboto 11.5pt, keepNext)
    proto_end_h1 = _proto("P060")   # Conflict of interest disclosure (bold+italic, Roboto 13pt, keepNext)
    proto_body = _proto("P051")     # Body text (Roboto 11.5pt, firstLine=318)
    proto_fig_cap = _proto("P057")  # Figure 2 caption (Roboto 10pt, centered/indented)
    proto_ref = _proto("P065")      # Reference entry (clean black non-underlined Roboto 11.5pt)

    # Ensure proto_end_h1 retains bold+italic run formatting (stripping any w:val="0" flags)
    if proto_end_h1[1] is not None:
        for tag in ("w:b", "w:bCs", "w:i", "w:iCs"):
            for el in list(proto_end_h1[1].findall(qn(tag))):
                proto_end_h1[1].remove(el)
        proto_end_h1[1].append(OxmlElement("w:b"))
        proto_end_h1[1].append(OxmlElement("w:i"))

    revised_pids = {pid for pid, _ in revised_entries}
    last_anchor_el = None
    last_anchor_rpr = None
    in_references = False

    for pid, rev_text in revised_entries:
        rev_clean = clean_inline(rev_text).strip()
        is_refs_heading = pid == "P064" or rev_clean.lower() in {"references", "bibliography"}
        if is_refs_heading:
            in_references = True

        if pid in orig_para_map:
            p = orig_para_map[pid]
            p_el = p._p
            has_md_emphasis = bool(INLINE_TOKEN_RE.search(rev_text))
            orig_clean = p.text.strip()
            strip_col = pid != "P001"

            # Targeted XML repairs for inherited source-DOCX defects
            if pid == "P009":
                # Fix #29: strip auto-numbering <w:numPr> & match Section 2 non-italic bold H1
                pPr = p_el.find(qn("w:pPr"))
                if pPr is not None:
                    for np in list(pPr.findall(qn("w:numPr"))):
                        pPr.remove(np)
                _clear_p_runs(p_el)
                _populate_p_runs(p_el, rev_text, proto_h1_top[1], preserve_step_bold=False)
                base_rpr = proto_h1_top[1]
            elif pid == "P056":
                # Fix #20: remove bullet <w:numPr> and format as normal body paragraph
                old_pPr = p_el.find(qn("w:pPr"))
                if old_pPr is not None:
                    p_el.remove(old_pPr)
                if proto_body[0] is not None:
                    p_el.insert(0, deepcopy(proto_body[0]))
                _clear_p_runs(p_el)
                _populate_p_runs(p_el, rev_text, proto_body[1], preserve_step_bold=False)
                base_rpr = proto_body[1]
            elif pid == "P043":
                # Fix #30: normalize Figure 1 caption font (removes Nova Mono) & match Figure 2 lead-in
                _clear_p_runs(p_el)
                _populate_p_runs(p_el, rev_text, proto_fig_cap[1], preserve_step_bold=True)
                base_rpr = proto_fig_cap[1]
            elif in_references and not is_refs_heading:
                # Fix #27: force clean black non-highlighted, non-underlined reference runs and paragraph-mark rPr
                pPr = p_el.find(qn("w:pPr"))
                if pPr is not None:
                    p_rpr = pPr.find(qn("w:rPr"))
                    if p_rpr is not None:
                        for tag in ("w:highlight", "w:shd", "w:u", "w:color"):
                            for bad in list(p_rpr.findall(qn(tag))):
                                p_rpr.remove(bad)
                _clear_p_runs(p_el)
                _populate_p_runs(p_el, rev_text, proto_ref[1], preserve_step_bold=False)
                base_rpr = proto_ref[1]
            else:
                base_rpr = _get_dominant_rpr(p_el, prefer_non_italic=True, strip_color=strip_col)
                if orig_clean != rev_clean or has_md_emphasis:
                    had_step_bold = _paragraph_has_bold_leadin(p_el)
                    _clear_p_runs(p_el)
                    _populate_p_runs(p_el, rev_text, base_rpr, preserve_step_bold=had_step_bold)

            last_anchor_el = p_el
            last_anchor_rpr = base_rpr
        else:
            # Newly added paragraph (e.g., [P093..P107]): select XML prototype by structural role
            if last_anchor_el is None:
                raise ValueError(f"Cannot insert new paragraph [{pid}] before any existing anchor paragraph.")
            if in_references and not is_refs_heading:
                t_pPr, t_rPr = proto_ref
            elif NUMBERED_H2_RE.match(rev_clean) and not rev_clean.endswith(".") and len(rev_clean) < 160:
                t_pPr, t_rPr = proto_h2
            elif rev_clean.lower() in UNNUMBERED_H1:
                t_pPr, t_rPr = proto_end_h1
            elif NUMBERED_H1_RE.match(rev_clean) and not rev_clean.endswith(".") and len(rev_clean) < 160:
                t_pPr, t_rPr = proto_h1
            elif rev_clean.lower().startswith(("note:", "*note", "*acux-r")):
                note_pPr = deepcopy(proto_body[0]) if proto_body[0] is not None else OxmlElement("w:pPr")
                for ind in list(note_pPr.findall(qn("w:ind"))):
                    note_pPr.remove(ind)
                t_pPr, t_rPr = note_pPr, proto_fig_cap[1]
            else:
                t_pPr, t_rPr = proto_body

            new_p = OxmlElement("w:p")
            if t_pPr is not None:
                new_p.append(deepcopy(t_pPr))
            _populate_p_runs(new_p, rev_text, t_rPr, preserve_step_bold=False)
            # If anchored to a Table N caption whose immediate next XML sibling is <w:tbl>, place below <w:tbl>
            nxt_el = last_anchor_el.getnext()
            if nxt_el is not None and nxt_el.tag == qn("w:tbl"):
                nxt_el.addnext(new_p)
            else:
                last_anchor_el.addnext(new_p)
            last_anchor_el = new_p
            last_anchor_rpr = t_rPr

    # Cleanly remove deleted paragraphs ([P038], [P083–P092]) from the XML tree
    for pid, p in orig_para_map.items():
        if pid not in revised_pids:
            parent = p._p.getparent()
            if parent is not None:
                parent.remove(p._p)

    # Update Tables 1 & 2 in-place on original <w:tbl> elements (preserving styles, borders, widths, fonts)
    for t_idx, table in enumerate(document.tables, start=1):
        # Remove empty spacer rows
        for row in list(table.rows):
            if all(not cell.text.strip() for cell in row.cells):
                row._tr.getparent().remove(row._tr)

        if t_idx in trailing_tables:
            headers, rows = trailing_tables[t_idx]
            clean_rows = [r for r in rows if any(c.strip() for c in r)]
            target_matrix = [headers] + clean_rows
            target_cols = max(1, len(headers))

            # Resize table grid & row cell counts dynamically if column count changed (e.g., 3 -> 6 cols)
            tbl_el = table._tbl
            tbl_grid = tbl_el.find(qn("w:tblGrid"))
            orig_grid_cols = tbl_grid.findall(qn("w:gridCol")) if tbl_grid is not None else []
            if tbl_grid is not None and len(orig_grid_cols) != target_cols:
                total_dxa = sum(int(gc.get(qn("w:w")) or 0) for gc in orig_grid_cols) or 9090
                if target_cols == 6:
                    col_widths = [1320, 1590, 1590, 1410, 1590, 1590]
                else:
                    base_w = total_dxa // target_cols
                    col_widths = [base_w] * target_cols
                    col_widths[-1] += total_dxa - sum(col_widths)
                for child in list(tbl_grid):
                    tbl_grid.remove(child)
                for w_val in col_widths:
                    gc = OxmlElement("w:gridCol")
                    gc.set(qn("w:w"), str(w_val))
                    tbl_grid.append(gc)
            else:
                col_widths = [int(gc.get(qn("w:w")) or 0) for gc in orig_grid_cols]

            for r_i, target_row in enumerate(target_matrix):
                if r_i >= len(table.rows):
                    # Clone last row XML if extra rows are ever added
                    new_tr = deepcopy(table.rows[-1]._tr)
                    table._tbl.append(new_tr)
                tr_el = table.rows[r_i]._tr
                tcs = tr_el.findall(qn("w:tc"))
                while len(tcs) < target_cols and tcs:
                    tr_el.append(deepcopy(tcs[-1]))
                    tcs = tr_el.findall(qn("w:tc"))
                while len(tcs) > target_cols:
                    tr_el.remove(tcs[-1])
                    tcs = tr_el.findall(qn("w:tc"))
                if len(col_widths) == target_cols:
                    for col_i, tc in enumerate(tcs):
                        tc_pr = tc.find(qn("w:tcPr"))
                        if tc_pr is None:
                            tc_pr = OxmlElement("w:tcPr")
                            tc.insert(0, tc_pr)
                        for old_w in list(tc_pr.findall(qn("w:tcW"))):
                            tc_pr.remove(old_w)
                        tc_w = OxmlElement("w:tcW")
                        tc_w.set(qn("w:w"), str(col_widths[col_i]))
                        tc_w.set(qn("w:type"), "dxa")
                        tc_pr.insert(0, tc_w)

                doc_row = table.rows[r_i]
                for c_i, val in enumerate(target_row):
                    if c_i < len(doc_row.cells):
                        _update_cell_in_place(doc_row.cells[c_i], val)
                        if target_cols >= 5:
                            for r_el in doc_row.cells[c_i]._tc.iter(qn("w:r")):
                                rpr = r_el.find(qn("w:rPr"))
                                if rpr is None:
                                    rpr = OxmlElement("w:rPr")
                                    r_el.insert(0, rpr)
                                for sz_tag in ("w:sz", "w:szCs"):
                                    for old_sz in list(rpr.findall(qn(sz_tag))):
                                        rpr.remove(old_sz)
                                    sz_el = OxmlElement(sz_tag)
                                    sz_el.set(qn("w:val"), "17")
                                    rpr.append(sz_el)
            # Remove any excess rows if revised table shrunk
            while len(table.rows) > len(target_matrix):
                table.rows[-1]._tr.getparent().remove(table.rows[-1]._tr)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)

    replaced_media = _replace_media_in_docx(output_path, figures_dir)
    embedded_figs = sum(1 for p in document.paragraphs for _ in p._p.iter(qn("wp:extent")))
    stats = {
        "paragraphs": len(document.paragraphs),
        "tables": len(document.tables),
        "images_embedded": embedded_figs,
        "images_replaced": replaced_media,
        "styles_used": sorted({p.style.name for p in document.paragraphs if p.text.strip() and p.style}),
    }
    return document, stats


def document_word_count(document: Document) -> int:
    parts = [paragraph.text for paragraph in document.paragraphs]
    parts.extend(cell.text for table in document.tables for row in table.rows for cell in row.cells)
    return len(WORD_RE.findall("\n".join(parts)))


def document_ms_word_est(document: Document) -> int:
    parts = [paragraph.text for paragraph in document.paragraphs]
    parts.extend(cell.text for table in document.tables for row in table.rows for cell in row.cells)
    return len(WORD_RE.findall(URL_RE.sub("URLTOKEN", "\n".join(parts))))


def document_word_count_excl_refs(document: Document) -> int:
    parts = []
    for paragraph in document.paragraphs:
        if paragraph.text.strip().lower() in {"references", "bibliography"}:
            break
        parts.append(paragraph.text)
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
        help="source DOCX template for in-place formatting preservation and embedded figures",
    )
    parser.add_argument(
        "--figures-dir",
        type=Path,
        default=Path("working/figures"),
        help="optional directory containing updated image1.jpg / image2.jpg overrides",
    )
    parser.add_argument(
        "--preserve-template",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="clone --source-docx in-place to preserve exact original formatting (default: True)",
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
    parser.add_argument(
        "--exclude-references-in-cap",
        action="store_true",
        help="evaluate --max-words against word count excluding References (PCI rule)",
    )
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

    if args.preserve_template and args.source_docx and args.source_docx.is_file():
        document, stats = export_from_template(args.markdown, args.output, args.source_docx, args.figures_dir)
        mode_label = "in-place template clone"
    else:
        document, stats = export_markdown(args.markdown, args.output, args.source_docx)
        mode_label = "fresh document build"

    excl_ref_words = document_word_count_excl_refs(document)
    total_words = document_word_count(document)
    ms_words = document_ms_word_est(document)
    gated_words = excl_ref_words if args.exclude_references_in_cap else total_words
    gate_label = "excluding References" if args.exclude_references_in_cap else "including References"
    print(f"Exported revised manuscript to {args.output} ({mode_label})")
    print(f"Word count excluding Refs:  {excl_ref_words} (PCI <=5,000 gate)")
    print(f"Total word count (WORD_RE): {total_words}")
    print(f"Estimated MS Word count:    {ms_words}")
    print(f"Active cap check ({gate_label}): {gated_words} / {args.max_words}")
    print(f"Styles used: {', '.join(stats['styles_used'])}")
    print(f"Tables: {stats['tables']} | Embedded figures: {stats['images_embedded']} | Overridden media: {stats.get('images_replaced', 0)}")

    if args.track_diff:
        if not args.baseline.is_file():
            parser.error(f"baseline mirror not found for --track-diff: {args.baseline}")
        generate_diff_summary(args.baseline, args.markdown, args.diff_output)
        print(f"Wrote diff summary to {args.diff_output}")

    if gated_words > args.max_words:
        print(f"Error: manuscript ({gate_label}: {gated_words}) exceeds the {args.max_words}-word limit.", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
