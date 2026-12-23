# Chunk 6a — Global Consistency & Quality Gate (`revision-r1` @ `d2a9fd1`)

| Gate Item | Measured Result | Status |
|---|---|---|
| Total words (`WORD_RE`, cap `<= 5,000`) | **4,448w** MD & `/tmp/test_export.docx` (`+552w` headroom) | PASS |
| Total words (whitespace/MS Word approx., `<= 4,880`) | **4,268w** MD & DOCX (`+732w` under 5,000w cap) | PASS |
| Abstract (`[P007]`, cap `<= 300w`) | **198w** (`193w` whitespace) | PASS |
| Headings `< 75` chars (all 14) | **14/14 OK** (`P006` 8, `P009` 15, `P013` 33, `P018` 38, `P021` 64, `P028` 52, `P034` 68, `P039` 55, `P044` 47, `P050` 37, `P058` 42, `P060` 31, `P062` 7, `P064` 10) | PASS |
| Numbering & Intro roadmap | `1. Introduction` (`[P009]`); `[P012]` maps `Sections 2–9` | PASS |
| 18/18 Citation ↔ Ref parity | **18/18 matched** (`63` cites, `0` unused, `0` real missing, `0` APA `&`, `0` comma-before-year, `0` APA refs)* | PASS* |
| Forbidden strings & corruptions | **0 hits** across all 19 prohibited patterns (`Konstantakis et al. 2023`, `Casillo 2021`, `Raptis 2019`, `Ismail`, `Cao`, `Sacharin`, `Mark 2023`, `Spillers`, `User Interviews`, `Serafin`, `Hinderks 2019`, `Article 265`, `PCI rule`, `MAN-0x`, `15–30%`, `retention`, `Claims are justified`, `Hate–Love`/`1–10`, APA `&`) | PASS |
| Unified `R1.1`+`R1.8` positioning | Verified across `[P007]`, `[P010]`, `[P019]`, `[P051]`, `[P095]` | PASS |
| Ecological validity (`R1.8` lock) | **0 positive claims**; sole mention is `[P094]` open future-application disclaimer | PASS |
| `+15%` / `+20%` framing (`R1.5` lock) | Strictly illustrative pre-empirical planning hypotheses (`[P055]`), echoed qualitatively (`[P094]`) | PASS |
| UEQ-S & GEW ↔ Figure 2 sync (`PC-15`) | Pre-Visit = ACUX Likert + Micro-Diary only; Post-Visit/+24h = UEQ-S + Micro-Diary + optional 20-family GEW across `[P007]`, `[P011]`, `[P020]`, `[P035–P037]` (3 paras), `[P051]`, `[P053]`, `[P057]` | PASS |
| ACUX personas & `R2.3` ethics | All 8 ACUX personas verbatim (`[P025]`); GDPR, privacy–personalization, fluid/user-correctable hypotheses, filter bubbles, exclusion, cold-start inequity, emotion-model cultural bias, WCAG 2.2+ (`[P093]`) | PASS |
| Unverified sample sizes | **0 unverified** (sole body N is verified `N = 239` for Othman et al. 2024 in `[P056]`) | PASS |
| `/tmp/test_export.docx` smoke test | `4,448w`, `0` stray `[P###]`, `0` literal `*`, 4 Sec. 9 paras, 2 tables, 2 figures — **1 exporter bug flagged below** | WARN (script) |

### Notes & Actionable Exporter Flag (Zero Manuscript Defects)
1. **Two known `lint_manuscript.py` parser quirks (not manuscript errors):** (a) `[P048]`'s `adapted from ` prefix is not stripped by line 297 (causing `missing=1`); (b) line 468 sorts strictly by `(surname, year)` rather than Harvard's single-author-before-multi-author rule (`[P070]` `Konstantakis, M 2023` before `[P071]` `Konstantakis et al. 2022`).
2. **Pre-export fix recommended in `scripts/export_revised_docx.py` (line 56 `clean_inline`):** Currently strips `*...*` into plain un-italicized text (0 literal `*`) **and** strips `_` inside `[P082]`'s DOI (`10.1007/978-3-031-61018-9_1` → `...-91`). Patch `export_revised_docx.py` (~10 lines) to render `*...*` as Word italic runs while preserving URL underscores before final `.docx` export.
