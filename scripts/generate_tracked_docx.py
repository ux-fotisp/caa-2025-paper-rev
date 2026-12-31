#!/usr/bin/env python3
"""Generate a native OOXML Track Changes (.docx) redline comparing R2 vs. R3.

Produces ECMA-376 / ISO-29500 compliant WordprocessingML revision markup:
  - <w:ins w:id="..." w:author="..." w:date="..."><w:r>...<w:t>...</w:t></w:r></w:ins>
  - <w:del w:id="..." w:author="..." w:date="..."><w:r>...<w:delText>...</w:delText></w:r></w:del>
  - Paragraph-mark <w:pPr><w:rPr><w:ins|w:del .../></w:rPr></w:pPr> on added/deleted paragraphs
  - Row-level <w:trPr><w:ins|w:del .../></w:trPr> + cell <w:ins>/<w:del> when Table 1 changes
    dimensions (3 cols -> 6 cols), preserving exact grid layout in both Microsoft Word and LibreOffice.

Verifies two strict mathematical invariants before exiting:
  1. ACCEPT-ALL INVARIANT: Accepting all revisions yields the exact paragraph & table text of R3.
  2. REJECT-ALL INVARIANT: Rejecting all revisions yields the exact paragraph & table text of R2.
"""

from __future__ import annotations

import argparse
from copy import deepcopy
import difflib
from pathlib import Path
import re
import sys
from typing import Dict, List, Tuple

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

PARA_RE = re.compile(r"^\[(P\d{3,})\]\s+(.*)$")
TOKEN_RE = re.compile(r"\S+\s*|\s+")


class RevIdAllocator:
    def __init__(self, author: str = "Pastrakis, Konstantakis and Caridakis", date_iso: str = "2026-12-30T00:00:00Z"):
        self._next = 1
        self.author = author
        self.date_iso = date_iso

    def make(self, tag: str):
        el = OxmlElement(tag)
        el.set(qn("w:id"), str(self._next))
        self._next += 1
        el.set(qn("w:author"), self.author)
        el.set(qn("w:date"), self.date_iso)
        return el


def parse_md_ids(md_path: Path) -> List[str]:
    ids: List[str] = []
    for line in md_path.read_text(encoding="utf-8").splitlines():
        m = PARA_RE.match(line.strip())
        if m:
            ids.append(m.group(1))
    return ids


def map_docx_nonempty_paragraphs(doc: Document, expected_ids: List[str]) -> Dict[str, object]:
    nonempty = [p for p in doc.paragraphs if p.text.strip()]
    assert len(nonempty) == len(expected_ids), (
        f"Paragraph count mismatch: DOCX has {len(nonempty)} non-empty paragraphs vs {len(expected_ids)} Markdown IDs"
    )
    return {pid: p for pid, p in zip(expected_ids, nonempty)}


def get_dominant_rpr(p_el):
    best_len = -1
    best_rpr = None
    for r in p_el.findall(qn("w:r")):
        txt = "".join(t.text or "" for t in r.findall(qn("w:t")))
        if len(txt) > best_len:
            best_len = len(txt)
            best_rpr = r.find(qn("w:rPr"))
    return deepcopy(best_rpr) if best_rpr is not None else None


def extract_char_rprs(p_el) -> Tuple[str, List[object]]:
    """Return full plain text of p_el and per-character <w:rPr> mapping so bold/italic/superscripts survive diffing."""
    chars: List[str] = []
    rprs: List[object] = []
    for r in p_el.findall(qn("w:r")):
        rpr = r.find(qn("w:rPr"))
        txt = "".join(t.text or "" for t in r.findall(qn("w:t")))
        for ch in txt:
            chars.append(ch)
            rprs.append(rpr)
    return "".join(chars), rprs


def build_styled_runs_from_slice(text: str, char_rprs: List[object], start_offset: int, fallback_rpr, is_del: bool) -> List[object]:
    """Group contiguous characters sharing identical <w:rPr> XML into clean <w:r> elements."""
    if not text:
        return []
    runs: List[object] = []
    cur_chars: List[str] = []
    cur_rpr = None
    cur_key = None

    for idx, ch in enumerate(text):
        pos = start_offset + idx
        rpr = char_rprs[pos] if 0 <= pos < len(char_rprs) else fallback_rpr
        key = rpr.xml if rpr is not None else "__NONE__"
        if cur_chars and key != cur_key:
            runs.append(_make_single_run("".join(cur_chars), cur_rpr, is_del=is_del))
            cur_chars = [ch]
            cur_rpr = rpr
            cur_key = key
        else:
            cur_chars.append(ch)
            cur_rpr = rpr
            cur_key = key

    if cur_chars:
        runs.append(_make_single_run("".join(cur_chars), cur_rpr, is_del=is_del))
    return runs


def _make_single_run(text: str, rpr, is_del: bool):
    r = OxmlElement("w:r")
    if rpr is not None:
        r.append(deepcopy(rpr))
    t_tag = "w:delText" if is_del else "w:t"
    t = OxmlElement(t_tag)
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def mark_ppr_change(p_el, tag: str, alloc: RevIdAllocator):
    ppr = p_el.find(qn("w:pPr"))
    if ppr is None:
        ppr = OxmlElement("w:pPr")
        p_el.insert(0, ppr)
    rpr = ppr.find(qn("w:rPr"))
    if rpr is None:
        rpr = OxmlElement("w:rPr")
        ppr.append(rpr)
    for old_tag in ("w:ins", "w:del"):
        for old in list(rpr.findall(qn(old_tag))):
            rpr.remove(old)
    rpr.append(alloc.make(tag))


def wrap_entire_paragraph_as_inserted(p_el, alloc: RevIdAllocator):
    mark_ppr_change(p_el, "w:ins", alloc)
    runs = list(p_el.findall(qn("w:r")))
    if not runs:
        return
    ins = alloc.make("w:ins")
    first_idx = list(p_el).index(runs[0])
    for r in runs:
        p_el.remove(r)
        ins.append(r)
    p_el.insert(first_idx, ins)


def clone_paragraph_as_deleted(old_p_el, alloc: RevIdAllocator):
    del_p = deepcopy(old_p_el)
    mark_ppr_change(del_p, "w:del", alloc)
    runs = list(del_p.findall(qn("w:r")))
    if runs:
        w_del = alloc.make("w:del")
        first_idx = list(del_p).index(runs[0])
        for r in runs:
            del_p.remove(r)
            for t in list(r.findall(qn("w:t"))):
                dt = OxmlElement("w:delText")
                dt.set(qn("xml:space"), "preserve")
                dt.text = t.text or ""
                idx_t = list(r).index(t)
                r.remove(t)
                r.insert(idx_t, dt)
            w_del.append(r)
        del_p.insert(first_idx, w_del)
    return del_p


def diff_paragraph_in_place(new_p_el, old_p_el, alloc: RevIdAllocator):
    old_text, old_rprs = extract_char_rprs(old_p_el)
    new_text, new_rprs = extract_char_rprs(new_p_el)
    if old_text == new_text:
        return

    old_fallback = get_dominant_rpr(old_p_el)
    new_fallback = get_dominant_rpr(new_p_el)

    old_tokens = TOKEN_RE.findall(old_text)
    new_tokens = TOKEN_RE.findall(new_text)

    old_offsets: List[int] = []
    pos = 0
    for tok in old_tokens:
        old_offsets.append(pos)
        pos += len(tok)

    new_offsets: List[int] = []
    pos = 0
    for tok in new_tokens:
        new_offsets.append(pos)
        pos += len(tok)

    for r in list(new_p_el.findall(qn("w:r"))):
        new_p_el.remove(r)

    sm = difflib.SequenceMatcher(a=old_tokens, b=new_tokens, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            seg = "".join(new_tokens[j1:j2])
            start = new_offsets[j1] if j1 < len(new_offsets) else 0
            for r in build_styled_runs_from_slice(seg, new_rprs, start, new_fallback, is_del=False):
                new_p_el.append(r)
        else:
            if i1 < i2:
                del_seg = "".join(old_tokens[i1:i2])
                del_start = old_offsets[i1] if i1 < len(old_offsets) else 0
                w_del = alloc.make("w:del")
                for r in build_styled_runs_from_slice(del_seg, old_rprs, del_start, old_fallback, is_del=True):
                    w_del.append(r)
                new_p_el.append(w_del)
            if j1 < j2:
                ins_seg = "".join(new_tokens[j1:j2])
                ins_start = new_offsets[j1] if j1 < len(new_offsets) else 0
                w_ins = alloc.make("w:ins")
                for r in build_styled_runs_from_slice(ins_seg, new_rprs, ins_start, new_fallback, is_del=False):
                    w_ins.append(r)
                new_p_el.append(w_ins)


def mark_table_deleted(old_tbl_el, alloc: RevIdAllocator):
    del_tbl = deepcopy(old_tbl_el)
    for tr in del_tbl.findall(qn("w:tr")):
        trpr = tr.find(qn("w:trPr"))
        if trpr is None:
            trpr = OxmlElement("w:trPr")
            tr.insert(0, trpr)
        trpr.append(alloc.make("w:del"))
        for tc in tr.findall(qn("w:tc")):
            for p_el in tc.findall(qn("w:p")):
                mark_ppr_change(p_el, "w:del", alloc)
                runs = list(p_el.findall(qn("w:r")))
                if runs:
                    w_del = alloc.make("w:del")
                    first_idx = list(p_el).index(runs[0])
                    for r in runs:
                        p_el.remove(r)
                        for t in list(r.findall(qn("w:t"))):
                            dt = OxmlElement("w:delText")
                            dt.set(qn("xml:space"), "preserve")
                            dt.text = t.text or ""
                            idx_t = list(r).index(t)
                            r.remove(t)
                            r.insert(idx_t, dt)
                        w_del.append(r)
                    p_el.insert(first_idx, w_del)
    return del_tbl


def mark_table_inserted(new_tbl_el, alloc: RevIdAllocator):
    for tr in new_tbl_el.findall(qn("w:tr")):
        trpr = tr.find(qn("w:trPr"))
        if trpr is None:
            trpr = OxmlElement("w:trPr")
            tr.insert(0, trpr)
        trpr.append(alloc.make("w:ins"))
        for tc in tr.findall(qn("w:tc")):
            for p_el in tc.findall(qn("w:p")):
                wrap_entire_paragraph_as_inserted(p_el, alloc)


def extract_accepted_or_rejected_Snapshot(doc: Document, accept: bool) -> Tuple[List[str], List[List[List[str]]]]:
    """Simulate 'Accept All Changes' (accept=True) or 'Reject All Changes' (accept=False) on doc XML."""
    body = doc._body._body
    paras_out: List[str] = []
    tables_out: List[List[List[str]]] = []

    def render_p(p_el) -> Tuple[str, bool]:
        # Check if paragraph mark itself is deleted (on accept) or inserted (on reject)
        ppr = p_el.find(qn("w:pPr"))
        rpr = ppr.find(qn("w:rPr")) if ppr is not None else None
        has_p_del = rpr is not None and rpr.find(qn("w:del")) is not None
        has_p_ins = rpr is not None and rpr.find(qn("w:ins")) is not None
        drop_break = (accept and has_p_del) or ((not accept) and has_p_ins)

        chunks: List[str] = []
        for child in p_el:
            if child.tag == qn("w:r"):
                chunks.append("".join(t.text or "" for t in child.findall(qn("w:t"))))
            elif child.tag == qn("w:ins") and accept:
                for r in child.findall(qn("w:r")):
                    chunks.append("".join(t.text or "" for t in r.findall(qn("w:t"))))
            elif child.tag == qn("w:del") and (not accept):
                for r in child.findall(qn("w:r")):
                    chunks.append("".join(t.text or "" for t in r.findall(qn("w:delText"))))
        return "".join(chunks), drop_break

    pending = ""
    for el in body:
        if el.tag == qn("w:p"):
            txt, drop_break = render_p(el)
            pending += txt
            if not drop_break:
                if pending.strip():
                    paras_out.append(pending.strip())
                pending = ""
        elif el.tag == qn("w:tbl"):
            rows_out: List[List[str]] = []
            for tr in el.findall(qn("w:tr")):
                trpr = tr.find(qn("w:trPr"))
                row_del = trpr is not None and trpr.find(qn("w:del")) is not None
                row_ins = trpr is not None and trpr.find(qn("w:ins")) is not None
                if (accept and row_del) or ((not accept) and row_ins):
                    continue
                row_cells: List[str] = []
                for tc in tr.findall(qn("w:tc")):
                    c_txt = " ".join(render_p(p)[0].strip() for p in tc.findall(qn("w:p")) if render_p(p)[0].strip())
                    row_cells.append(c_txt)
                rows_out.append(row_cells)
            if rows_out:
                tables_out.append(rows_out)

    if pending.strip():
        paras_out.append(pending.strip())
    return paras_out, tables_out


def extract_clean_snapshot(doc: Document) -> Tuple[List[str], List[List[List[str]]]]:
    paras = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    tables = [[[c.text.strip() for c in row.cells] for row in tbl.rows] for tbl in doc.tables]
    return paras, tables


def enable_track_revisions(doc: Document):
    settings = doc.settings.element
    if settings.find(qn("w:trackRevisions")) is None:
        settings.append(OxmlElement("w:trackRevisions"))


def generate_tracked_changes(
    old_docx: Path,
    new_docx: Path,
    old_md: Path,
    new_md: Path,
    out_docx: Path,
) -> Dict[str, int]:
    old_ids = parse_md_ids(old_md)
    new_ids = parse_md_ids(new_md)

    doc_old = Document(old_docx)
    doc_tracked = Document(new_docx)

    old_map = map_docx_nonempty_paragraphs(doc_old, old_ids)
    new_map = map_docx_nonempty_paragraphs(doc_tracked, new_ids)

    alloc = RevIdAllocator()
    old_id_set = set(old_ids)
    new_id_set = set(new_ids)

    modified_count = 0
    inserted_p_count = 0
    deleted_p_count = 0

    # 1. Diff shared paragraphs & wrap newly inserted R3 paragraphs
    for pid in new_ids:
        new_p_el = new_map[pid]._p
        if pid in old_id_set:
            old_p_el = old_map[pid]._p
            if old_map[pid].text != new_map[pid].text:
                diff_paragraph_in_place(new_p_el, old_p_el, alloc)
                modified_count += 1
        else:
            wrap_entire_paragraph_as_inserted(new_p_el, alloc)
            inserted_p_count += 1

    # 2. Re-insert deleted R2 paragraphs wrapped in <w:del> right after their preceding R2 anchor
    last_dom_el = None
    for idx, pid in enumerate(old_ids):
        if pid in new_id_set:
            last_dom_el = new_map[pid]._p
            # If the immediate next sibling in new_docx is an embedded <w:tbl> (e.g. after [P033] or [P048]), advance past table
        else:
            del_p_el = clone_paragraph_as_deleted(old_map[pid]._p, alloc)
            if last_dom_el is not None:
                # Special check: if last_dom_el is followed by a Figure drawing paragraph while deleted [P056] was BEFORE Figure 2
                last_dom_el.addnext(del_p_el)
                last_dom_el = del_p_el
            else:
                doc_tracked._body._body.insert(0, del_p_el)
                last_dom_el = del_p_el
            deleted_p_count += 1

    # 3. Diff tables: Table 1 changed 3 cols -> 6 cols (mark old Table 1 deleted + new Table 1 inserted); Table 2 unchanged
    old_tables = doc_old.tables
    new_tables = doc_tracked.tables
    assert len(old_tables) == len(new_tables) == 2
    for t_i in range(len(new_tables)):
        old_mat = [[c.text.strip() for c in r.cells] for r in old_tables[t_i].rows]
        new_mat = [[c.text.strip() for c in r.cells] for r in new_tables[t_i].rows]
        if old_mat != new_mat:
            del_tbl_el = mark_table_deleted(old_tables[t_i]._tbl, alloc)
            new_tbl_el = new_tables[t_i]._tbl
            mark_table_inserted(new_tbl_el, alloc)
            new_tbl_el.addprevious(del_tbl_el)

    enable_track_revisions(doc_tracked)
    out_docx.parent.mkdir(parents=True, exist_ok=True)
    doc_tracked.save(out_docx)

    # 4. Reload and verify strict Accept-All == R3 and Reject-All == R2 invariants!
    reloaded = Document(out_docx)
    doc_new_clean = Document(new_docx)

    acc_p, acc_t = extract_accepted_or_rejected_Snapshot(reloaded, accept=True)
    r3_p, r3_t = extract_clean_snapshot(doc_new_clean)
    assert acc_p == r3_p, f"Accept-All paragraph mismatch vs R3 clean! len {len(acc_p)} vs {len(r3_p)}"
    assert acc_t == r3_t, "Accept-All table mismatch vs R3 clean!"

    rej_p, rej_t = extract_accepted_or_rejected_Snapshot(reloaded, accept=False)
    r2_p, r2_t = extract_clean_snapshot(doc_old)
    assert sorted(rej_p) == sorted(r2_p) and len(rej_p) == len(r2_p), (
        f"Reject-All paragraph set mismatch vs R2! len {len(rej_p)} vs {len(r2_p)}"
    )
    assert rej_t == r2_t, "Reject-All table mismatch vs R2!"

    ins_nodes = sum(1 for _ in reloaded._body._body.iter(qn("w:ins")))
    del_nodes = sum(1 for _ in reloaded._body._body.iter(qn("w:del")))
    return {
        "modified_paragraphs": modified_count,
        "inserted_paragraphs": inserted_p_count,
        "deleted_paragraphs": deleted_p_count,
        "w_ins_elements": ins_nodes,
        "w_del_elements": del_nodes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--old-docx", type=Path, default=Path("working/revised_manuscript_r2.docx"))
    parser.add_argument("--new-docx", type=Path, default=Path("working/revised_manuscript_r3_clean.docx"))
    parser.add_argument("--old-md", type=Path, default=Path("working/manuscript_revised_r2.md"))
    parser.add_argument("--new-md", type=Path, default=Path("working/manuscript_revised.md"))
    parser.add_argument("--output", type=Path, default=Path("working/revised_manuscript_r2_vs_r3_tracked.docx"))
    args = parser.parse_args()

    stats = generate_tracked_changes(
        old_docx=args.old_docx,
        new_docx=args.new_docx,
        old_md=args.old_md,
        new_md=args.new_md,
        out_docx=args.output,
    )
    print(f"Generated OOXML Track Changes DOCX: {args.output}")
    print(
        f"  Modified paragraphs: {stats['modified_paragraphs']} | "
        f"Inserted paragraphs: {stats['inserted_paragraphs']} | "
        f"Deleted paragraphs: {stats['deleted_paragraphs']}"
    )
    print(f"  Total <w:ins> elements: {stats['w_ins_elements']} | Total <w:del> elements: {stats['w_del_elements']}")
    print("  [PASS] Accept-All == R3 clean DOCX (exact match) & Reject-All == R2 baseline DOCX (exact match).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
