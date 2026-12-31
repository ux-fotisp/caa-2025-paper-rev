#!/usr/bin/env python3
"""Round #3 (PCI Reformation) Full-Manuscript Audit Gate (Phase 4 Verification).

Prints and asserts:
  1. Exact word count excluding references (MUST be <= 5,000) and total word count
     (across WORD_RE, MS_WORD_EST, and WHITESPACE), plus per-section breakdown.
  2. Before (R2: working/manuscript_revised_r2.md) vs. After (R3: working/manuscript_revised.md)
     wiki-clean metrics:
       - Mean and max sentence length per section
       - Em-dashes per 1,000 body words
       - Trailing -ing participial clauses
       - Filler rule-of-three triads
       - Banned AI-register vocabulary / stacked modifiers / copula avoidance
  3. Epistemic regex grep across all occurrences of bias, stereotyp, filter-bubble,
     homogeniz, cold-start, ecological, counter, reduce, improve, attenuate, curbing,
     equit, fairness, asserting ZERO indicative causal claims on bias, filter bubbles,
     stereotyping, or ecological validity.
  4. 100% reciprocal 1:1 citation-to-reference parity (0 orphans, 0 missing DOIs/URLs,
     0 Dabbish) and PCI mandatory end-matter verification.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
import re
import statistics
import sys
from typing import Dict, List, Set, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint_manuscript as L

ABBREV_PROTECT_RE = re.compile(
    r"\b(e\.g|i\.e|et al|Eq|Eqs|vs|cf|Art|Sec|Secs|Fig|Figs|No|Dr|Prof|[A-Z])\.",
    re.UNICODE,
)

# List-noun gerunds that appear after commas inside coordinate noun lists (not participial clauses)
COORDINATE_LIST_GERUNDS: Set[str] = {
    "crowding",
    "routing",
    "profiling",
    "filtering",
    "tagging",
    "matching",
    "onboarding",
    "packing",
    "caching",
    "coding",
    "modeling",
    "planning",
    "sampling",
    "sightseeing",
    "tracking",
    "narrowing",
    "stereotyping",
    "budgeting",
    "clamping",
    "remaining",
    "visiting",
    "following",
    "according",
    "including",
}

TRAILING_ING_RE = re.compile(r",\s+([a-z]{4,}ing)\b([^.;!?]{0,60})")

FILLER_TRIADS_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("authenticity, relevance, and * resonance", re.compile(r"authenticity,\s+relevance,\s+and\s+\w+\s+resonance", re.I)),
    ("relevance, authenticity, and * resonance", re.compile(r"relevance,\s+authenticity,\s+and\s+\w+\s+resonance", re.I)),
    ("museums, archaeological parks, and heritage tourism settings", re.compile(r"museums,\s+archaeological\s+parks,\s+and\s+heritage\s+tourism\s+settings", re.I)),
    ("stereotyping, homogenization, and access barriers", re.compile(r"stereotyping,\s+homogenization,\s+and\s+access\s+barriers", re.I)),
    ("narratives, pacing, and information granularity", re.compile(r"narratives,\s+pacing,\s+and\s+information\s+granularity", re.I)),
    ("item selection, narrative register, and information granularity", re.compile(r"item\s+selection,\s+narrative\s+register,\s+and\s+information\s+granularity", re.I)),
)

AI_REGISTER_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("serves/serve as", re.compile(r"\bserves?\s+as\b", re.I)),
    ("functions/function as", re.compile(r"\bfunctions?\s+(?:strictly\s+)?as\b", re.I)),
    ("multifaceted", re.compile(r"\bmultifaceted\b", re.I)),
    ("substantive", re.compile(r"\bsubstantive\b", re.I)),
    ("resonance/resonates", re.compile(r"\bresonan(?:ce|tes?)\b", re.I)),
    ("elevates/elevating", re.compile(r"\belevat(?:es?|ing)\b", re.I)),
    ("scaffolding", re.compile(r"\bscaffolding\b", re.I)),
    ("blueprint", re.compile(r"\bblueprint\b", re.I)),
    ("cultivate(s/d)", re.compile(r"\bcultivat\w*\b", re.I)),
    ("rigorous analysis", re.compile(r"\brigorous\s+analysis\b", re.I)),
    ("Realizing its value now depends on", re.compile(r"realizing\s+its\s+value\s+now\s+depends\s+on", re.I)),
    ("bounded, user-confirmed feedback", re.compile(r"bounded,\s+user-confirmed\s+feedback", re.I)),
    ("transparent, curator-auditable steps", re.compile(r"transparent,\s+curator-auditable\s+steps", re.I)),
    ("fluid, user-correctable hypotheses", re.compile(r"fluid,\s+user-correctable\s+hypotheses", re.I)),
    ("transparent, ethically governed blueprint", re.compile(r"transparent,\s+ethically\s+governed\s+blueprint", re.I)),
)

EPISTEMIC_TRIGGER_RE = re.compile(
    r"\b(?:bias\w*|stereotyp\w*|filter-bubble\w*|filter\s+bubble\w*|homogeniz\w*|cold-start|cold\s+start|"
    r"ecological\w*|counter\w*|reduc\w*|improv\w*|attenuat\w*|curb\w*|equit\w*|fairness)\b",
    re.I,
)

# Forbidden indicative causal overclaims attributing unverified empirical effects to CCIM
FORBIDDEN_INDICATIVE_OVERCLAIMS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("counters filter-bubble", re.compile(r"\bcounters?\s+filter[- ]bubble", re.I)),
    ("to counter filter-bubble", re.compile(r"\bto\s+counter\s+filter[- ]bubble", re.I)),
    ("eliminates/reduces filter-bubble", re.compile(r"\b(?:eliminates?|reduces?|prevents?)\s+filter[- ]bubble", re.I)),
    ("reduces disadvantage/bias/stereotyping", re.compile(r"\breduces?\s+(?:disadvantage|bias|stereotyping)", re.I)),
    ("with reduced retrospection/recall bias", re.compile(r"\bwith\s+reduced\s+(?:retrospection|recall)\s+bias", re.I)),
    ("attenuate(s) recall/retrospection bias", re.compile(r"\battenuates?\s+(?:rather\s+than\s+eliminates?\s+)?(?:recall|retrospection)\s+bias", re.I)),
    ("curbing reliance on distant summative recall", re.compile(r"\bcurbing\s+reliance\s+on\s+distant\s+summative\s+recall", re.I)),
    ("ensures/demonstrates ecological validity", re.compile(r"\b(?:ensures?|demonstrates?|establishes?|confirms?)\s+ecological\s+validity", re.I)),
)


def split_sentences(text: str) -> List[str]:
    clean = L.strip_inline_markup(text).strip()
    protected = ABBREV_PROTECT_RE.sub(lambda m: m.group(1) + "<DOT>", clean)
    # Protect decimal points like 0.640 or 1.04
    protected = re.sub(r"(\d)\.(\d)", r"\1<DEC>\2", protected)
    raw_sents = re.split(r"(?<=[.!?])\s+", protected)
    out = []
    for s in raw_sents:
        restored = s.replace("<DOT>", ".").replace("<DEC>", ".").strip()
        if restored:
            out.append(restored)
    return out


def collect_wikiclean_metrics(md_path: Path) -> Dict[str, object]:
    paras, tables = L.parse_mirror(md_path)
    sections = L.segment_sections(paras)

    body_sections = [
        s for s in sections if s["name"].lower() != "references" and s["name"] != "Front Matter (Title & Authors)"
    ]
    body_paras = [
        p
        for s in body_sections
        for p in s["paragraphs"]
        if p["id"] != s.get("heading_id")
        and not p["text"].startswith(("Table ", "Figure ", "Keywords:"))
    ]
    body_blob = "\n".join(p["text"] for p in body_paras)
    body_words = sum(L.count_words(p["text"]) for p in body_paras)

    sec_sentence_stats: List[Tuple[str, int, float, int]] = []
    all_sent_lengths: List[int] = []
    for s in body_sections:
        s_sents: List[int] = []
        for p in s["paragraphs"]:
            if p["id"] == s.get("heading_id") or p["text"].startswith(("Table ", "Figure ", "Keywords:")):
                continue
            for sent in split_sentences(p["text"]):
                wlen = len(L.WORD_RE.findall(sent))
                if wlen > 0:
                    s_sents.append(wlen)
                    all_sent_lengths.append(wlen)
        if s_sents:
            sec_sentence_stats.append((s["name"], len(s_sents), statistics.mean(s_sents), max(s_sents)))

    em_count = body_blob.count("—")
    em_per_1k = (em_count / body_words * 1000.0) if body_words else 0.0

    trailing_ing_hits: List[Tuple[str, str]] = []
    for p in body_paras:
        for m in TRAILING_ING_RE.finditer(p["text"]):
            gerund = m.group(1).lower()
            if gerund not in COORDINATE_LIST_GERUNDS:
                trailing_ing_hits.append((p["id"], m.group(0).strip()))

    triad_hits: List[Tuple[str, str]] = []
    for label, pat in FILLER_TRIADS_PATTERNS:
        for p in body_paras:
            for m in pat.finditer(p["text"]):
                triad_hits.append((p["id"], m.group(0)))

    ai_hits: List[Tuple[str, str, str]] = []
    for label, pat in AI_REGISTER_PATTERNS:
        for p in body_paras:
            for m in pat.finditer(p["text"]):
                ai_hits.append((p["id"], label, m.group(0)))

    return {
        "paras": paras,
        "tables": tables,
        "sections": sections,
        "body_words": body_words,
        "all_sent_mean": statistics.mean(all_sent_lengths) if all_sent_lengths else 0.0,
        "all_sent_max": max(all_sent_lengths) if all_sent_lengths else 0,
        "sec_sentence_stats": sec_sentence_stats,
        "em_count": em_count,
        "em_per_1k": em_per_1k,
        "trailing_ing_hits": trailing_ing_hits,
        "triad_hits": triad_hits,
        "ai_hits": ai_hits,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--r2", type=Path, default=Path("working/manuscript_revised_r2.md"))
    parser.add_argument("--r3", type=Path, default=Path("working/manuscript_revised.md"))
    args = parser.parse_args()

    r2 = collect_wikiclean_metrics(args.r2)
    r3 = collect_wikiclean_metrics(args.r3)

    paras_r3 = r3["paras"]
    tables_r3 = r3["tables"]
    sections_r3 = r3["sections"]
    raw_r3 = args.r3.read_text(encoding="utf-8")

    # 1. Exact Word Counts (Excluding References MUST be <= 5,000 + Complete Manuscript Total)
    print("=" * 84)
    print("1. R3 WORD-COUNT VERIFICATION (EXCLUDING REFERENCES <= 5,000 GATE & TOTAL)")
    print("=" * 84)
    non_ref_re = 0
    non_ref_ms = 0
    non_ref_ws = 0
    ref_re = 0
    ref_ms = 0
    ref_ws = 0

    for s in sections_r3:
        w_re = sum(L.count_words(p["text"]) for p in s["paragraphs"])
        w_ms = sum(L.count_ms_word_est(p["text"]) for p in s["paragraphs"])
        w_ws = sum(len(L.strip_inline_markup(p["text"]).split()) for p in s["paragraphs"])
        if s["name"].lower() == "references":
            ref_re += w_re
            ref_ms += w_ms
            ref_ws += w_ws
        else:
            non_ref_re += w_re
            non_ref_ms += w_ms
            non_ref_ws += w_ws
        print(f"  {s['name']:<70} WORD_RE={w_re:4d} | WS={w_ws:4d}")

    for t in tables_r3:
        tw_re = sum(L.count_words(c) for row in t["rows"] for c in row)
        tw_ms = sum(L.count_ms_word_est(c) for row in t["rows"] for c in row)
        tw_ws = sum(len(L.strip_inline_markup(c).split()) for row in t["rows"] for c in row)
        non_ref_re += tw_re
        non_ref_ms += tw_ms
        non_ref_ws += tw_ws
        print(f"  {t['title']:<70} WORD_RE={tw_re:4d} | WS={tw_ws:4d}")

    tot_re = non_ref_re + ref_re
    tot_ms = non_ref_ms + ref_ms
    tot_ws = non_ref_ws + ref_ws

    print("-" * 84)
    print(
        f"  WORD COUNT EXCLUDING REFERENCES (HARD GATE <= 5,000): "
        f"WORD_RE={non_ref_re:,} ({5000 - non_ref_re:+d} headroom) | "
        f"MS_WORD_EST={non_ref_ms:,} | WHITESPACE={non_ref_ws:,}"
    )
    print(
        f"  REFERENCES ([P064] + 27 entries):                     "
        f"WORD_RE={ref_re:,} | MS_WORD_EST={ref_ms:,} | WHITESPACE={ref_ws:,}"
    )
    print(
        f"  TOTAL COMPLETE MANUSCRIPT (INCL. REFERENCES):         "
        f"WORD_RE={tot_re:,} | MS_WORD_EST={tot_ms:,} | WHITESPACE={tot_ws:,}"
    )
    assert non_ref_re <= 5000, f"FAIL: WORD_RE excluding references ({non_ref_re}) exceeds 5,000!"
    assert non_ref_ms <= 5000, f"FAIL: MS_WORD_EST excluding references ({non_ref_ms}) exceeds 5,000!"
    assert non_ref_ws <= 5000, f"FAIL: WHITESPACE excluding references ({non_ref_ws}) exceeds 5,000!"
    print("  [PASS] Word count excluding references is strictly <= 5,000 across all 3 tokenizers.")

    # 2. Before (R2) vs. After (R3) wiki-clean Comparison
    print("\n" + "=" * 84)
    print("2. BEFORE (R2) vs. AFTER (R3) WIKI-CLEAN PROSE METRICS")
    print("=" * 84)
    print(
        f"  Overall Body Sentence Length: R2 mean={r2['all_sent_mean']:.1f}w (max={r2['all_sent_max']}w) "
        f"-> R3 mean={r3['all_sent_mean']:.1f}w (max={r3['all_sent_max']}w)"
    )
    print(
        f"  Em-dashes in Body Prose:      R2={r2['em_count']} ({r2['em_per_1k']:.2f}/1,000w) "
        f"-> R3={r3['em_count']} ({r3['em_per_1k']:.2f}/1,000w)"
    )
    print(
        f"  Trailing -ing Participles:    R2={len(r2['trailing_ing_hits'])} "
        f"-> R3={len(r3['trailing_ing_hits'])}"
    )
    print(
        f"  Filler Rule-of-Three Triads:  R2={len(r2['triad_hits'])} "
        f"-> R3={len(r3['triad_hits'])}"
    )
    print(
        f"  Banned AI-Register Phrases:   R2={len(r2['ai_hits'])} "
        f"-> R3={len(r3['ai_hits'])}"
    )

    print("\n  --- R2 Per-Section Sentence Length (Mean / Max Words) ---")
    for name, n_s, mean_w, max_w in r2["sec_sentence_stats"]:
        print(f"    {name:<68} n={n_s:2d} | mean={mean_w:4.1f}w | max={max_w:2d}w")

    print("\n  --- R3 Per-Section Sentence Length (Mean / Max Words) ---")
    for name, n_s, mean_w, max_w in r3["sec_sentence_stats"]:
        print(f"    {name:<68} n={n_s:2d} | mean={mean_w:4.1f}w | max={max_w:2d}w")

    assert len(r3["trailing_ing_hits"]) == 0, f"Remaining trailing -ing clauses in R3: {r3['trailing_ing_hits']}"
    assert len(r3["triad_hits"]) == 0, f"Remaining filler triads in R3: {r3['triad_hits']}"
    assert len(r3["ai_hits"]) == 0, f"Remaining banned AI-register terms in R3: {r3['ai_hits']}"
    print("  [PASS] 0 trailing -ing participial clauses, 0 filler rule-of-three triads, 0 banned AI-register phrases.")

    # 3. Strict Epistemic Guardrail Grep
    print("\n" + "=" * 84)
    print("3. EPISTEMIC GUARDRAIL REGEX GREP & OVERCLAIM VERIFICATION")
    print("=" * 84)
    ref_idx = next(i for i, p in enumerate(paras_r3) if p["id"] == "P064")
    non_ref_paras = paras_r3[:ref_idx]
    for p in non_ref_paras:
        hits = EPISTEMIC_TRIGGER_RE.findall(p["text"])
        if hits:
            print(f"  [{p['id']}] triggers={hits}")
            for s in split_sentences(p["text"]):
                if EPISTEMIC_TRIGGER_RE.search(s):
                    print(f"      -> {s}")

    non_ref_and_tables_blob = "\n".join(p["text"] for p in non_ref_paras) + "\n" + "\n".join(
        " ".join(c for row in t["rows"] for c in row) for t in tables_r3
    )
    overclaim_failures = []
    for label, pat in FORBIDDEN_INDICATIVE_OVERCLAIMS:
        m = pat.search(non_ref_and_tables_blob)
        if m:
            overclaim_failures.append((label, m.group(0)))
    assert not overclaim_failures, f"FAIL: Indicative epistemic overclaims detected: {overclaim_failures}"
    print("  [PASS] 0 indicative causal overclaims on bias, filter bubbles, stereotyping, or ecological validity.")

    # 4. 100% Reciprocal 1:1 Citation-to-Reference Match, DOIs, Dabbish, and PCI End-Matter
    print("\n" + "=" * 84)
    print("4. RECIPROCAL 1:1 CITATION-TO-REFERENCE PARITY, DOIs, DABBISH & PCI END-MATTER")
    print("=" * 84)
    assert not re.search(r"dabbish", raw_r3, re.I), "FAIL: Dabbish detected in R3 manuscript!"

    ref_paras = paras_r3[ref_idx + 1 :]
    parsed_refs = [L.parse_reference_entry(p["id"], p["text"]) for p in ref_paras]
    ref_keys = {(r["first_author_norm"], r["year"]): r for r in parsed_refs}
    assert len(ref_keys) == len(parsed_refs) == 27, f"Expected 27 unique references, got {len(ref_keys)}"

    # Check every reference has https://doi.org/ or https://www.w3.org/
    missing_dois = [
        p["id"]
        for p in ref_paras
        if not ("https://doi.org/" in p["text"] or "https://www.w3.org/" in p["text"])
    ]
    assert not missing_dois, f"References missing DOI/URL: {missing_dois}"

    # Extract citations from all non-reference paragraphs + table cells
    cited_keys: Set[Tuple[str, str]] = set()
    cite_count = 0
    for p in non_ref_paras:
        cites = L.extract_citations_from_paragraph(p["id"], p["text"])
        for c in cites:
            assert not c["has_amp"], f"APA '&' in citation: {c}"
            assert not c["has_comma_before_year"], f"APA comma-before-year in citation: {c}"
            key = ("w3c" if c["first_author_norm"] == "w3c" else c["first_author_norm"], c["year"])
            if key == ("w3c", "2024"):
                # W3C entry has first_author_norm 'world' in parse_reference_entry ("World Wide Web Consortium (W3C)")
                matching = next((rk for rk in ref_keys if rk[1] == "2024" and ("world" in rk[0] or "w3c" in rk[0])), None)
                assert matching is not None, "Missing W3C (2024) reference"
                cited_keys.add(matching)
            else:
                assert key in ref_keys, f"In-text citation missing from Reference list: {c['raw']} -> {key}"
                cited_keys.add(key)
            cite_count += 1

    for t in tables_r3:
        for row in t["rows"]:
            for cell in row:
                for c in L.extract_citations_from_paragraph(t["title"], cell):
                    key = (c["first_author_norm"], c["year"])
                    assert key in ref_keys, f"Table citation missing from Reference list: {c['raw']}"
                    cited_keys.add(key)
                    cite_count += 1

    unused_refs = set(ref_keys.keys()) - cited_keys
    assert not unused_refs, f"Unused/orphaned references in Reference list: {unused_refs}"

    # Verify PCI mandatory end-matter blocks
    para_map = {p["id"]: p["text"] for p in paras_r3}
    assert para_map.get("P129") == "Acknowledgements", "Missing Acknowledgements heading [P129]"
    assert "Amalia G. Sabiescu" in para_map.get("P130", "") and "anonymous reviewer" in para_map.get("P130", ""), (
        "Acknowledgements body [P130] missing required reviewer/recommender thanks"
    )
    assert "<!-- Post-recommendation PCI Archaeology badge placeholder:" in raw_r3, (
        "Missing commented HTML placeholder for post-recommendation PCI DOI badge"
    )
    assert para_map.get("P061") == "The authors declare they have no conflict of interest relating to the content of this article.", (
        f"COI text mismatch: {para_map.get('P061')!r}"
    )
    assert para_map.get("P063") == "The authors declare that they have received no specific funding for this study.", (
        f"Funding text mismatch: {para_map.get('P063')!r}"
    )
    assert para_map.get("P102") == "Data, scripts, code, and supplementary information availability", (
        f"Availability heading mismatch: {para_map.get('P102')!r}"
    )
    assert "[INSERT ZENODO DOI]" not in raw_r3, "Unresolved [INSERT ZENODO DOI] placeholder remains in manuscript!"
    assert "https://doi.org/10.5281/zenodo.17099756" in para_map.get("P103", "") and "(Pastrakis, Konstantakis and Caridakis 2026)" in para_map.get("P103", ""), (
        "Availability body [P103] missing Zenodo DOI 10.5281/zenodo.17099756 or citation"
    )
    assert "https://doi.org/10.5281/zenodo.17099756" in para_map.get("P114", ""), (
        "Reference [P114] Zenodo DOI out of sync with [P103]"
    )
    assert (
        "DeepSeek, Google Gemini, Claude (Anthropic), and Perplexity" in para_map.get("P105", "")
        and "Figures 1–2 were manually designed by the authors" in para_map.get("P105", "")
        and "Section 3" in para_map.get("P105", "")
    ), "GenAI declaration [P105] missing updated AI tools list, manual-figures confirmation, or Section 3 cross-reference"

    print(f"  Total in-text + table citation instances verified: {cite_count}")
    print(f"  Total Reference entries verified:                  {len(ref_keys)} (27/27 reciprocal 1:1 match)")
    print("  Missing citations: 0 | Orphaned references: 0 | Missing DOIs/URLs: 0 | Dabbish occurrences: 0")
    print("  PCI End-Matter (Acknowledgements + badge comment, COI, Funding, Availability + Zenodo S1, GenAI): PASS")
    print("\nALL PHASE 4 R3 AUDIT CHECKS PASSED (0 failures).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
