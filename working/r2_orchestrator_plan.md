# JCAA Revision Round #2 — Stage 0 Diagnostics, Orchestrator Plan & Author Decision Checklist

**Manuscript:** *Culturally Contextualized Intelligent Matching: User Profiling Analysis and Model Development based on ACUX typology for Matching Personas and Evaluation of User Experience*  
**Target Venue:** *Journal of Computer Applications in Archaeology (JCAA)* (Ubiquity Press)  
**Stage:** **Stage 6 Complete — Approved, Applied & Exported** (all Round #2 diffs applied, DOCX deliverables exported, responses synchronized, committed locally on `revision-r2`)  
**Prepared on:** 2026-12-23 (Branch: `revision-r2`, anchored to Round #1 snapshot `v1.1-revision-r1-snapshot`)

---

## 1. Git Snapshot & Preservation Record

Revision Round #1 has been permanently preserved on GitHub without altering `main` or prior history:

| Item | Value |
|---|---|
| Original submitted baseline tag | `v1.0-original-submitted` -> `3587b8add31873b7e7c8c17c95d6cc3b5ff06494` (tag object `f1e251540265211fbc9c8646c3b2292f2936d980`) |
| Round #1 HEAD commit (`main`) | `c441f5370756264c09928c4f5f498a391654da23` (`Merge pull request #2 from ux-fotisp/revision-r1`) |
| Round #1 immutable snapshot tag (pushed) | `v1.1-revision-r1-snapshot` (annotated tag object `a8a3851a275ab4cb24ad2fd56da1187108ccc6f6`, dereferencing to `c441f5370756264c09928c4f5f498a391654da23`) |
| Round #1 frozen branch (pushed) | `revision-r1-frozen` -> `c441f5370756264c09928c4f5f498a391654da23` |
| Active Round #2 working branch | `revision-r2` (branched cleanly from `v1.1-revision-r1-snapshot`) |
| GitHub ZIP archive (Round #1) | https://github.com/ux-fotisp/caa-2025-paper-rev/archive/refs/tags/v1.1-revision-r1-snapshot.zip |
| GitHub TAR.GZ archive (Round #1) | https://github.com/ux-fotisp/caa-2025-paper-rev/archive/refs/tags/v1.1-revision-r1-snapshot.tar.gz |
| GitHub tag tree (Round #1) | https://github.com/ux-fotisp/caa-2025-paper-rev/tree/v1.1-revision-r1-snapshot |
| GitHub frozen branch tree (Round #1) | https://github.com/ux-fotisp/caa-2025-paper-rev/tree/revision-r1-frozen |

---

## 2. Read-Only Technical, XML, Figure, Bibliographic & JCAA Guideline Diagnostics

### 2.1 Baseline Word Count & Tokenizer Calibration (`c441f53`)

| Metric | Measured Baseline | Hard Cap | Headroom / Note |
|---|---:|---:|---|
| Verified Microsoft Word count (`working/revised_manuscript.docx`) | **4,335 words** | <= 5,000 | **+665 words headroom** (recorded in `working/response_to_reviewers_submission.md`) |
| Python `WORD_RE` (`scripts/lint_manuscript.py` / `export_revised_docx.py`) | **4,448 words** | <= 5,000 | **+552 words headroom** (`+113w` over MS Word; `WORD_RE` splits the 18 DOI URLs into ~6 tokens each) |
| Whitespace count | **4,268 words** | — | From `working/chunk6a_consistency_audit.md` |
| Abstract (`[P007]`) | **198 words** (`WORD_RE`) / 193 (whitespace) | <= 300 | **+102 words headroom** |
| Section headings (`14` total) | **14/14 `< 75` chars** | < 75 | Longest current heading: `[P034]` at `68 chars` |
| Proposed new/revised headings length check | **All `< 75` chars** | < 75 | `5. ... Optional Extension` (70 chars); `8. The CCIM Design-and-Evaluation Framework` (43); `9.1` (43); `9.2` (33); `9.3` (50); `Data Accessibility Statement` (28); `Declaration of Generative AI Use` (32); `Author Contributions` (20) |
| In-text citations / Reference entries | 63 cites / 18 entries | 100% parity | 0 real missing (`[P048]` `"adapted from "` prefix triggers a parser false positive in `lint_manuscript.py`); 0 unused |

**`working/current_audit_report.md` per-section breakdown (`WORD_RE`):** Front Matter `57w` | Abstract+Keywords `218w` (`[P007]` `198w`) | §1 `264w` | §2 `349w` | §2.1 `244w` | §3 `522w` | §4 `338w` | §5 `254w` | §6 `228w` | §7 `265w` | §8 `403w` | §9 `500w` | COI `12w` | Funding `14w` | References `681w` | Table 1 `39w` | Table 2 `60w` | **Total `4,448w`**.

### 2.2 WordprocessingML XML Root-Cause Diagnostics (`inputs/original_submitted.docx` vs. `working/revised_manuscript.docx`)

Direct inspection of `word/document.xml` and `word/numbering.xml` confirmed the exact root cause of every formatting defect flagged in the tracker:

1. **Change #29 (`"1. 1. Introduction"` doubled numbering):**
   - In `word/numbering.xml`, `numId=2` -> `abstractNumId=2` defines `ilvl=0, fmt=decimal, lvlText='%1.'` (auto-rendering `"1. "`).
   - In both `original_submitted.docx` and `revised_manuscript.docx`, `doc_p[14]` (`[P009]`) carries `<w:numPr><w:ilvl w:val="0"/><w:numId w:val="2"/></w:numPr>` and italic formatting (`b=True, i=True, sz=26`), whereas Sections 2–9 (`[P013]`, `[P021]`, `[P028]`, `[P034]`, `[P039]`, `[P044]`, `[P050]`, `[P058]`) have `numPr=None`, `b=True, i=False, sz=26`, and literal `"2. "`–`"9. "` text.
   - When Round #1 inserted literal `"1. "` into `[P009]`, Word rendered `"1. 1. Introduction"`.
   - **Stage 1 Fix:** Strip `<w:numPr>` from `[P009]` in `export_from_template()` and align its run properties to `[P013]` (bold, non-italic, `Roboto`, `sz=26`).

2. **Change #20 (`§8 final bullet` formatted as a protocol step):**
   - In `word/numbering.xml`, `numId=1` -> `abstractNumId=1` defines `ilvl=0, fmt=bullet, lvlText='●'`.
   - In `revised_manuscript.docx`, `doc_p[64]` (`[P056]` `"Related heritage work situates this protocol..."`) retains `<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>`, identical to `Step 1`–`Step 4` (`doc_p[60..63]`).
   - **Stage 1 Fix:** Strip `<w:numPr>` from `[P056]` and clone `[P051]`'s body `<w:pPr>` (`firstLine="318"` indent, no bullet).

3. **Change #27 (Othman and Raptis highlighted; Schrepp underlined in References):**
   - In `inputs/original_submitted.docx`, paragraphs `P074` (`doc_p[84]`) and `P075` (`doc_p[85]`) carried Google Scholar paste artifacts `<w:highlight w:val="white"/>` and `<w:color w:val="222222"/>`. Paragraph `P080` (`doc_p[90]`, originally `Nielsen 2013`, whose hyperlink URL was longer than the citation string) had `<w:u w:val="single"/>` and `<w:color w:val="1155cc"/>` as its character-weighted dominant `<w:rPr>`.
   - `_get_dominant_rpr()` in `scripts/export_revised_docx.py` (lines 398–400) currently strips only `w:strike` and `w:dstrike`. When Round #1 mapped the sorted 18-entry roster onto `[P065..P082]`, `[P074]` (`Othman`, DOCX para #76) and `[P075]` (`Raptis`, DOCX para #77) inherited `highlight="white"` + `color="222222"`, and `[P080]` (`Schrepp`, DOCX para #82) inherited `u="single"` + `color="1155cc"`.
   - **Stage 1 Fix:** Strip `w:highlight`, `w:shd`, `w:u`, and non-automatic `w:color` in `_get_dominant_rpr()` (preserving hyperlinks clean/uniform if desired, or plain text black matching all other 15 references).

4. **Additional XML Preservation Pitfalls Caught in Preflight:**
   - **Title-page superscripts (Change #35):** `[P002]` (`doc_p[2]`, `sz=32`) and `[P003]` (`doc_p[4]`, `sz=20` with `sz=34` superscript `1`) contain explicit `<w:vertAlign w:val="superscript"/>` runs (`1,*`, `1`, `1`). Editing `[P002]`/`[P003]` via current `_populate_p_runs()` would flatten superscripts unless `export_revised_docx.py` adds `^...^` superscript run support.
   - **Figure 1 caption font run mismatch (Change #30):** `[P043]` (`doc_p[50]`) contains mixed `Nova Mono` + `Roboto` runs (`sz=20/23`) inherited from the arrow glyph `→`. Normalizing `[P043]` to `Roboto` `sz=20` with bold `Figure 1 -` lead-in matches Figure 2 (`[P057]`) 1:1.
   - **Subheading & End-Matter style cloning (Changes #12, #25, #26):** New `9.1–9.3` subheadings must clone `[P018]` (`2.1 Theoretical Contribution and Scope`: `Roboto`, bold, non-italic, `sz=23`, `keepNext`). New end-matter headings (`Data Accessibility Statement`, `Declaration of Generative AI Use`, optional `Author Contributions`) must clone `[P060]`/`[P062]` (`Roboto`, bold+italic, `sz=26`, `keepNext`).
   - **Known `scripts/lint_manuscript.py` parser quirks (carried from Round #1):** (a) Line 297 fails to strip `"adapted from "` prefix in `[P048]`; (b) line 468 sorts strictly by `(surname, year)` instead of Harvard's single-author-before-multi-author rule (`Konstantakis, M 2023` before `Konstantakis et al. 2022a/b`); (c) adding `Konstantakis et al. 2022a`/`2022b` requires ensuring disambiguation logic recognizes identical `(first_author, year_base)` pairs accurately; (d) `lint_manuscript.py` should also print both `WORD_RE` and `MS_WORD_APPROX` word counts and flag UK/US mixed spelling tokens.

### 2.3 Embedded Figures 1 & 2 Visual Inspection (Change #38)

Both embedded media assets in `working/revised_manuscript.docx` (extracted read-only to scratch for inspection; untouched in repo) are **raster JPEG images**, NOT editable Word DrawingML shapes:

| Figure | Archive Path | Size & Dimensions | Observed Issue | Tracker Target Text |
|---|---|---|---|---|
| Figure 1 | `word/media/image1.jpg` | 43,162 bytes, `1041×586` px | Box 4 reads `Refined Recommendations (optimized Content Delivery)` — untested optimality claim | Replace with `"adapted content delivery"` |
| Figure 2 | `word/media/image2.jpg` | 103,202 bytes, `1386×779` px | Box 1 reads `Pre-Visit: User selects his persona from ACUX Typology through Likert Scale` — gendered (`"his"`) and implies single-persona selection rather than weighted affinities. Also note Box 5 (`User fills optionally GEW`) and Box 8 (`User fills GEW`) sit via dotted `Optional` lines along the main horizontal path (flow remains clear, optional arrows visually distinct). | Replace Box 1 with `"Visitor rates affinity with ACUX personas"` (and align GEW box phrasing if redrawn) |

Editing raster text requires either author-supplied updated exports from the original diagram source OR 300-DPI programmatic vector-to-PNG/JPEG replacements stored in `working/figures/` and injected via `export_revised_docx.py` (`inputs/original_submitted.docx` remains strictly untouched).

### 2.4 Verified Academic Literature, DOIs & Instrument Checks

All checks strictly adhere to the Academic-Only Evidence Standard (peer-reviewed literature, official DOI/publisher/institutional records, and official standards; zero blogs or preprints cited):

1. **ACUX-R Primary Source (Change #8):**
   - Verified MDPI *Big Data and Cognitive Computing* article:  
     `Konstantakis, M, Christodoulou, Y, Aliprantis, J and Caridakis, G (2022b) ACUX Recommender: A mobile recommendation system for multi-profile cultural visitors based on visiting preferences classification. *Big Data and Cognitive Computing*, 6(4): 144. https://doi.org/10.3390/bdcc6040144`
   - *Verified algorithm details from publisher full text:* 3-stage pipeline — (1) Classification via selecting `>= 5` of 40 visiting-preference icons (`SCORE_i = s_i / s * 100`), (2) Manual Adjustment via sliders overriding deduced scores, (3) Recommendation via proportional POI allocation (`DISP_i = ROUNDUP(SCORE_i / 100 * p_i, 0)`). Explicitly does *not* incorporate situational context (time, crowding, connectivity) or longitudinal post-visit / `+24h` UX and affective feedback loops.
   - *Note:* `Preprints.org` manuscript `202307.1206.v1` (ACUX-R GUI) is **not peer-reviewed** and is **excluded**.
   - *Harvard disambiguation:* Adding ACUX-R requires `Konstantakis et al. 2022a` (*Digital*, `2(3): 365–378`, `10.3390/digital2030020`, ACUX typology — 3rd author `Alexandridis, G`) and `Konstantakis et al. 2022b` (*BDCC*, `6(4): 144`, `10.3390/bdcc6040144`, ACUX-R — 3rd author `Aliprantis, J`), ordered **after** single-author `Konstantakis, M (2023)` in Harvard style.

2. **Disputed References (Change #28) — All Verified Against Official Records:**
   - **Othman et al. (2024)** (`https://doi.org/10.1145/3647998`): Confirmed **5 authors** (`Othman, MK, Norman Anuar, N, Barawi, MH, Yahya, ASA-H and Abdul Manaf, AA`), *ACM Journal on Computing and Cultural Heritage*, `17(2): 1–19` (published March 2024; `N = 239`, hybrid UEQ–IPA). **Round #1 is correct** (`original_submitted.docx` had a wrong 8-author list). *Minor check:* Confirm exact issue `(2)` vs `(3)` and article/page locator directly on ACM DL (`MAN-04` residual — unreachable via automated scraper).
   - **Raptis, Fidas and Avouris (2018)** (`https://doi.org/10.1016/j.ijhcs.2018.02.003`): Confirmed year **`2018`**, *International Journal of Human-Computer Studies*, Vol. **`114`**, pp. **`69–79`** (`N = 73` eye-tracking MR study). **Round #1 is correct** (`original_submitted.docx` had erroneous `2019, 126`).
   - **Salminen et al. (2022)** (`https://doi.org/10.1145/3491102.3517589`): Confirmed via HBKU Pure / Scopus (`85130566323`): *CHI '22*, **`Article 543`**, pp. `1–21`. **Round #1 is correct** (`original_submitted.docx` had erroneous `Article 265`).
   - **An et al. (2018)** (`https://doi.org/10.1145/3265986`): Confirmed via SMU InK `publishedVersion` (`sis_research/5333`): *ACM Transactions on the Web*, `12(4): 1–26` (`Article 27`). Official DOI metadata spells 5th author **`Admad, M.`** (publisher-side typo of Muhammad Ahmad). **Flagged as Author Decision `D14`** — do NOT alter silently.
   - **Royo-Vela and Garzón-Paredes (2023)** (`https://doi.org/10.1080/1743873X.2023.2178926`): Official Taylor & Francis / Semantic Scholar records hyphenate both surnames: `Royo-Vela, M` and `Garzón-Paredes, A-R` (currently unhyphenated in `[P042]` and `[P076]`). **Flagged in `D14`.**
   - **Residual `UNVERIFIED — [MANUAL / EXTERNAL]` items from Round #1:** Crossref API returned blocked for direct browsing; confirm SpringerLink print issue for `Casillo et al. (2023)` (`14(4)` vs `(6)` — `MAN-01`) and ACM DL article number for `Konstantakis (2023)` (`Article 32` — `MAN-03`).

3. **McKercher and du Cros (2003) (`10.1002/jtr.417` — Change #14):**
   - Classifies cultural tourists into 5 types along two axes: **centrality of cultural tourism in the decision to visit** and **depth of experience** (`purposeful`, `sightseeing`, `serendipitous`, `casual`, `incidental`).
   - Does **not** substantiate `"social interaction, and escapism"` in `[P022]` or `"surface-level attraction attributes"` in `[P030]`. Narrow both claims strictly to centrality of cultural motivation and depth of experience.

4. **Geneva Emotion Wheel (`Scherer et al. 2013` & UNIGE CISA official documentation — Changes #19 & #21):**
   - Official UNIGE instructions (`https://www.unige.ch/cisa/gew`): *"The respondent is asked to indicate the emotion he/she experienced by choosing intensities for a single emotion or a blend of several emotions out of 20 distinct emotion families."* Respondents do **not** complete 20 separate ratings; revise `[P036]` accordingly.
   - Official UNIGE language availability: full validated instruments (terms + instructions) only in **English, French, and German**; validated emotion-term lists *without* back-translated instructions exist for Chinese, Dutch, Estonian, Finnish, Italian, Japanese, and Polish (**Greek is not listed**). Directly supports §9.3's translation and cross-cultural equivalence limitation (`Change #21`).

5. **W3C WCAG 2.2 (Change #34):**
   - Official standard reference:  
     `World Wide Web Consortium (W3C) (2024) Web Content Accessibility Guidelines (WCAG) 2.2. W3C Recommendation, 12 December 2024 (originally published 5 October 2023), eds. C Adams, A Campbell, R Bradley Montgomery, M Cooper and A Kirkpatrick. Available at: https://www.w3.org/TR/WCAG22/`

6. **Title-Page Institutional Metadata & JCAA / Ubiquity Press Guidelines (Changes #12, #26, #33, #35):**
   - Official English institution name (verified on `Pastrakis, Konstantakis and Caridakis 2026`, *Information*, `17(1): 92`, `10.3390/info17010092`): **`Department of Cultural Technology and Communication, University of the Aegean, 81100 Mytilene, Greece`**; author name order `Given Surname` (`Fotios Pastrakis, Markos Konstantakis, George Caridakis`), matching published JCAA articles (`10.5334/jcaa.281`). Markos Konstantakis's published institutional email handle is **`mkonstadakis@aegean.gr`** (verified in peer-reviewed records and confirmed by the authors in `D16` / A5).
   - JCAA end-matter conventions (verified on `10.5334/jcaa.246` and `10.5334/jcaa.281`): `Data Accessibility Statement`, `Funding Statement` / `Funding`, `Competing Interests` / `Conflict of interest disclosure`, optional `Acknowledgements`, and separate `Supplementary Files` hosted outside the main article word count.
   - Ubiquity Press AI Policy (`Last updated: 10th November 2025`; archived copy cited via policy summary because `ubiquitypress.com` returns 403 to automated clients — mark direct URL `UNVERIFIED — [MANUAL / EXTERNAL]` for author final check): permits basic copyediting without declaration, requires declaring generative AI use beyond basic copyediting (ideally in Methods or dedicated declaration), prohibits listing AI as author, and prohibits creating/altering original research data or images with AI. Given Reviewer #1's explicit suspicion (`R1.7`), a concise, truthful `Declaration of Generative AI Use` is strongly recommended.
   - **Spelling audit (Change #33):** Body/headings (excluding verbatim Reference titles and the word `size`) currently contain **55 US English tokens** (`43` `-ize`/`-ization`, `12` `-or`/`-er` such as `behavioral`, `behaviors`, `centered`, `centers`, `favor`) vs. only **6 UK English tokens** (`Modelling`/`modelling` ×5 in `[P012, P034, P035, P055, P094]`; `behaviour` ×1 in `[P059]`). Standardizing to **US English** is lowest-risk (`6` edits vs. `55`).

### 2.5 `Evaluation` Tab Baseline Scores & `DeepSeek check` Reconciliation

Baseline tracker assessment (`Evaluation` tab): **Major Revision** | Avg. score **`2.67/5`** (`Scope 3`, `Claims-to-evidence 3`, `Method & prior work 2`, `Openness/FAIR 2`, `Limitations/ethics/governance 3`, `Structure/terminology 3`) | Open counts: **1 Rejection risk**, **11 High**, **17 Medium**, **9 Low** (`38` total rows — note row `#38` is Medium, included in the `17 Medium` total).

All **7 conflicts** in `DeepSeek check` resolved in favor of `Claude` (`Changes` rows `#1, #2, #3, #4, #8, #17, #25`), and all **3 non-conflicting DeepSeek additions** (`#36`, `#37`, plus `#4`/`#28` merges) are incorporated in our 38-row matrix below.

---

## 3. Complete 38-Row `Changes` Mapping Table

| # | Priority (Source) | Target `[P###]` / File | Observed Issue & Cross-Ref (Patch / DeepSeek / Eval) | Reverses R1 Lock? | Planned R2 Resolution & Stage |
|---:|---|---|---|---|---|
| 1 | **Rejection risk** (Claude) | §6 `[P040–P042]`, §8 `[P051–P055]` | Matching mechanism unspecified despite title & R1; Eval: Method 2/5; DeepSeek conflict (Claude kept) | **YES — reverses `R1.6` minimal-touch lock** | Add 200–240w structured matching mechanism (Likert weights, POI tagging, context filtering/ranking, bounded feedback update + worked archaeological example); pending **`D1`** (**Stage 4**) |
| 2 | **High** (Both) | §8 Step 4 `[P055]`, §9 `[P094]` | `+15%` & `+20%` unsupported (`UEQ-S` is −3 to +3); **Patch 1**; DeepSeek #3 | **YES — reverses `R1.5` rebuttal lock** | Replace percentages with directional Research Propositions `P1` and `P2` + align §9 reference; pending **`D2`** (**Stages 4–5**) |
| 3 | **High** (Both) | Abstract `[P007]`, §1 `[P010]`, §2.1 `[P019]`, §8 `[P050–P051]`, §9 `[P095]` | Repetitive `"primarily a conceptual framework paired with…"`, §8 titled `"Evaluation Framework"`; **Patch 2**; DeepSeek #6 | **YES — updates `R1.1` label lock** | Unify label to `"conceptual design-and-evaluation framework"`, rename `[P050]` to `8. The CCIM Design-and-Evaluation Framework`; pending **`D3`** (**Stages 2, 4, 5**) |
| 4 | **High** (Both) | §8 `[P051]`, §9 `[P093]` | `"Anonymization"` conflicts with `+24h` linkage; *Religious Seeker* / free-text diary data may trigger GDPR Art. 9; **Patch 3**; DeepSeek #4 | No (deepens `R2.3`) | Replace `"anonymization"` with `"pseudonymization"` in `[P051]`; adopt Patch 3 in §9.2 (linkage IDs, retention, withdrawal, Art. 9 safeguards, decline fallback); pending **`D7`** (**Stages 4–5**) |
| 5 | **High** (Claude) | §9 `[P093]` | Single dense paragraph packs GDPR, trade-offs, stereotyping, filter bubbles, cold start, emotion bias, WCAG; Eval: Ethics 3/5 | **YES — expands R1 4-para §9** | Split into two developed 4–6 sentence paragraphs under `9.2`: Privacy/Data Governance and Fairness/Stereotyping/Accessibility; pending **`D7`** (**Stage 5**) |
| 6 | **High** (Claude) | §5 `[P034–P036]` | GEW labeled `"future iterations"` / `"once baseline patterns are established"`, contradicting §8; **Patch 4a–4b** | **YES — updates R1 locked Ch. 5 draft** | Apply Patch 4a–4b (`"optional, modular add-on"`), update `[P034]` heading (`70 chars`); pending **`D6`** (**Stage 3**) |
| 7 | **High** (Claude) | §7 `[P046]`, §9 `[P094]` | `"In-situ"` prompting overstated (no mid-visit capture, `+24h` retrospective); `"ecological validity"` undefined; **Patch 5** | **YES — modifies `R1.8` prohibition lock** | Apply Patch 5 (`"active mobile prompting"`, retrospection caveat, explicit definition of ecological validity as untested); pending **`D4`** (**Stage 4**) |
| 8 | **High** (Claude) | §3 `[P025]`, §8 Step 1 `[P052]`, Refs `[P070–P071]` | ACUX-R never named or cited; novelty over prior recommender unclear; DeepSeek limit conflict (Claude kept) | **YES — expands R1 18-ref freeze** | Add `Konstantakis et al. 2022b` (*BDCC*, `6(4): 144`, `10.3390/bdcc6040144`), disambiguate `2022a`/`2022b`, add 1-sentence delta vs. ACUX-R; pending **`D5`** (**Stages 3, 4, 5**) |
| 9 | **High** (Claude) | §8 Step 1 `[P052]`, Supp. File S1 | Likert self-identification instrument lacks items, scale, and scoring; Eval: Method 2/5, FAIR 2/5 | No | 1-sentence scale/scoring summary in `[P052]` + complete 8-item sheet & prompt pack in **Supplementary File S1** (or inline table per author choice); pending **`D8`** (**Stage 4**) |
| 10 | **High** (Claude) | §7 `[P045]`, §8 Step 2 `[P053]`, Table 2 | Unclear whether UEQ-S rates the app, recommendations, or heritage visit | No | Explicitly state target rated construct in §7, §8 Step 2, and Table 2 caption; pending **`D9`** (**Stage 4**) |
| 11 | **High** (Claude) | §1 `[P010]`, §6 `[P040–P042]`, §9 `[P059]` | Weak archaeological anchoring for JCAA; Eval: Scope 3/5 | No | Anchor §1 rationale, §6 Traditionalist walk-through, and §9.1 deployment context at an illustrative archaeological site/park; pending **`D10`** (**Stages 2, 4, 5**) |
| 12 | **High** (Claude) | End matter (new after `[P063]`) | No generative AI use disclosure despite R1 suspicion | No | Add factual `Declaration of Generative AI Use` (cloning `[P060]`/`[P062]` style) per Ubiquity Press policy; pending **`D11`** (**Stage 5**) |
| 13 | **Medium** (Claude) | §1 `[P010]`, §2 `[P014]`, §2.1 `[P019]` | Uncited `"often"` / `"primarily"` / `"many operational"` claims about deployments; Eval: Claims 3/5 | **YES — tightens R1 `R1.2` wording** | Soften to `"some systems may"` or anchor to verified `Casillo et al. (2023)` / `Konstantakis et al. (2022a, 2022b)` scope (**Stage 2**) |
| 14 | **Medium** (Claude) | §3 `[P022]`, §4 `[P030]` | `McKercher and du Cros (2003)` may not support social interaction, escapism, or `"surface-level"` claims | No | Narrow both citations strictly to centrality of cultural motivation and depth of experience (**Stage 3**) |
| 15 | **Medium** (Claude) | `## Table 1` | `"Enhanced emotional resonance"` stated as fact; `"Ignores user state"` absolute | No | Change to `"Intended emotional resonance"` and `"Limited use of current user state"` (**Stage 3**) |
| 16 | **Medium** (Claude) | Abstract `[P007]` (optional §9.3 `[P094]`) | Machine learning promised in Abstract but absent from body | No | Delete `"machine learning integration and "` from `[P007]` (Option A) OR add 1 future-work sentence in §9.3 (Option B); pending **`D12`** (**Stages 2/5**) |
| 17 | **Medium** (Both) | Abstract `[P007]` | `"perspectives on … motivation"` never developed in body; DeepSeek #2 conflict (Claude kept) | No | Change to `"visitor motivations"` (no unsupported instrument claim) (**Stage 2**) |
| 18 | **Medium** (Claude) | §2 `[P017]`, §7 `[P045]` | Visitor fatigue `"parallels"` workplace self-interruption; repeats `Dabbish et al.` | No | Keep `Dabbish, Mark and González (2011)` once (in §2 `[P017]` using `"may resemble"`); remove redundant repeat in §7 `[P045]` (**Stages 2, 4**) |
| 19 | **Medium** (Claude) | §5 `[P036]` | `"Completing 20 multi-level emotion ratings"` misdescribes GEW administration | No | Correct per `Scherer et al. (2013)` & UNIGE CISA: respondents select intensities for one or more experienced emotion families out of 20, or `'None'`/`'Other'`; pending **`D6`** (**Stage 3**) |
| 20 | **Medium** (Claude) | §8 `[P056]` (`doc_p[64]`) | Related work formatted as bulleted protocol step (`numId=1`) and brief | No | Strip `<w:numPr>` in **Stage 1** XML fix; rewrite `[P056]` as full prose paragraph explaining what CCIM takes from `Othman et al. (2024)` and `Vosinakis and Koutsabasis (2025)` (**Stages 1 & 4**) |
| 21 | **Medium** (Claude) | §9.3 Limitations `[P094]` | Missing limitations: translations/equivalence, cross-cultural comparability, self-selection, attrition, minors | No | Add 3–4 connected sentences citing UNIGE GEW language coverage (no Greek version) & GDPR Art. 8 minors considerations (**Stage 5**) |
| 22 | **Medium** (Claude) | §9.3 `[P094]` | No primary outcome, comparator definition, or sample rationale | No | Name primary outcome (e.g., post-visit/`+24h` UEQ-S), comparator (non-persona/static baseline), and pilot-informed power-planning rationale as future-study design decisions (**Stage 5**) |
| 23 | **Medium** (Claude) | Table 2 caption `[P048]` | Interpretive examples could be misread as modified UEQ-S wording; DeepSeek compatible | No | Clarify in `[P048]` that original 8 UEQ-S item pairs are used unchanged and Column 3 provides interpretive cultural UX examples (**Stage 4**) |
| 24 | **Medium** (Both) | Throughout (`[P007–P054]`) | Recurring stock phrases: `"retrospection bias"` (×6), `"finite attentional resources"` (×3), `"real-world validity"` (×4) | No | State each fully once, then shorten/vary phrasing cleanly (also saving ~60–90w) (**Stages 2–4**) |
| 25 | **Medium** (Claude) | §9 `[P058–P095]` | Discussion, limitations, and conclusion share one heading; DeepSeek limit conflict (Claude kept) | **YES — updates R1 single-heading §9** | Add subheadings `9.1 Deployment Contexts and Operational Fit` (`43 chars`), `9.2 Ethics, Privacy, and Fairness` (`33 chars`), `9.3 Limitations, Future Evaluation, and Conclusion` (`50 chars`), cloning `[P018]` XML (**Stage 5**) |
| 26 | **Medium** (Claude) | End matter (new after `[P063]`) | No data or materials availability statement; Eval: FAIR 2/5 | No | Add `Data Accessibility Statement` (no empirical data generated; protocol materials in **Supplementary File S1** + optional repo URL); pending **`D13`** (**Stage 5**) |
| 27 | **Medium** (Claude) | Refs `[P074]`, `[P075]`, `[P080]` | Othman & Raptis white highlight + `#222222`; Schrepp single underline + `#1155cc` | No | Strip `w:highlight`, `w:shd`, `w:u`, and non-auto `w:color` in `_get_dominant_rpr()` (**Stage 1**) |
| 28 | **Medium** (Both) | Refs `[P066]`, `[P074]`, `[P075]`, `[P076]`, `[P077]` | Check Othman authors, Raptis year/vol, Salminen article #, `Admad` in An et al.; DeepSeek #7 | No | Verified: Othman 5 authors/`17(2):1–19`, Raptis `2018, 114:69–79`, Salminen `Article 543`; confirm `Admad, M` & `Royo-Vela`/`Garzón-Paredes` hyphenation per **`D14`** (**Stage 5**) |
| 29 | **Low** (Both) | §1 heading `[P009]` (`doc_p[14]`) | `"1. 1. Introduction"` doubled numbering from `<w:numPr numId="2">`; DeepSeek #1 | No | Strip `<w:numPr>` and align non-italic bold `Roboto` `sz=26` to `[P013]` (**Stage 1**) |
| 30 | **Low** (Claude) | Figure 1 caption `[P043]` (`doc_p[50]`) | `"(Descriptive: …)"` drafting note + `Nova Mono` mixed font run | No | Delete `"Descriptive: "` and normalize font run to `Roboto` `sz=20` bold `Figure 1 -` lead-in (**Stages 1 & 4**) |
| 31 | **Low** (Claude) | §2 `[P017]` | `"rather than a claim of shrinking biological attention spans"` sounds like reviewer reply | No | Delete clause; keep `"Used strictly as a motivating analogy,"` (**Stage 2**) |
| 32 | **Low** (Claude) | §8 `[P052]`, §9 `[P095]` | `"Typology"` (×10) and `"taxonomy"` (×2) mixed | No | Replace `"taxonomy"` in `[P052]` and `[P095]` with `"typology"` (**Stages 4–5**) |
| 33 | **Low** (Claude) | Throughout (`[P012, P034, P035, P055, P059, P094]`) | Mixed US (`55` tokens) and UK (`6` tokens) spelling | No | Standardize per **`D15`** (recommended: US English — only 6 edits) (**Stages 2–5**) |
| 34 | **Low** (Claude) | §9.2 `[P093]`, Refs (new W3C entry) | `"WCAG 2.2+"` vague and uncited | No | Replace with `"WCAG 2.2"` and add official W3C (2024) Recommendation reference (`https://www.w3.org/TR/WCAG22/`) (**Stage 5**) |
| 35 | **Low** (Claude) | Title page `[P002–P005]` (+ optional End Matter) | `"Aegean University"`; `"mkonstadakis"`; name order; optional `Author Contributions` | No | Update to `"University of the Aegean"`; preserve superscript XML via `^...^` support (**Stage 1**); confirm email, name order, and CRediT per **`D16`** (**Stages 2 & 5**) |
| 36 | **Low** (DeepSeek) | `## Table 1` | `"Requires dynamic data"` is vague; DeepSeek #5 | No | Change to `"Requires ongoing profile/context data and content curation"` (**Stage 3**) |
| 37 | **Low** (DeepSeek) | §8 Step 2 `[P053]` | Missing caveat that completion time & attrition are unknown; DeepSeek optional | No | Add: `"Completion-time and attrition estimates should be established in future pilot testing."` (**Stage 4**) |
| 38 | **Medium** (Claude) | Figures 1 & 2 (`image1.jpg`, `image2.jpg`) | Fig. 2: `"User selects his persona..."` (gendered, single-persona); Fig. 1: `"optimized"` (untested); DeepSeek optional | No | Replace raster JPEGs via author export or 300-DPI regenerated replacements in `working/figures/`; pending **`D17`** (**Stages 1 & 4**) |

---

## 4. Word-Budget Projection & Supplementary File S1 Strategy (Cap: 5,000 Words)

Naively adding every requested expansion on top of Round #1 (`4,335` MS Word / `4,448` `WORD_RE`) would add **~+760 to +820 words**, pushing the manuscript to **~5,100–5,155 MS Word words (~5,210–5,270 `WORD_RE`) — FAILING the 5,000-word cap**.

### Recommended Three-Part Budget Strategy

1. **Main-text Matching Specification + Supplementary File S1 (Openness/FAIR `2/5 → 5/5`):**
   - Put the concise **200–240w matching mechanism specification** (`#1`) directly in the main text (§6/§8) so a reader immediately understands CCIM's scoring, context filtering, ranking, feedback update, and worked archaeological example.
   - Place the full **8-item ACUX Likert self-identification sheet** (`#9`), pre/post/`+24h` micro-diary prompt card, UEQ-S/GEW administration instructions, and complete worked numerical walkthrough in **`Supplementary File S1`** (`working/supplementary_S1_ccim_protocol.md` + exported `.docx`), referenced in `[P052]` and `Data Accessibility Statement` (`#26`). *(Alternative if author selects inline Table 3 in `D8`: requires trimming an additional `~110w` across §2–§4.)*
2. **Targeted Deduplication & Stub Merging (`−170w to −220w`):**
   - Eliminate repeated stock phrases (`#24`), merge two-sentence stub paragraphs `[P031]` + `[P032]` into one cohesive 4–5 sentence paragraph, shorten duplicated framing phrases (`#3`, `#6`, `#18`, `#31`), and tighten repetitive closing summaries in §3 `[P027]` and §7 `[P049]` without dropping substantive citations or violating the 4–6 sentence paragraph guideline.
3. **Dual-Tokenizer Safety Gate:** Every chunk dry-run reports both `WORD_RE` (`<= 4,950`) and `MS_WORD_APPROX` (`<= 4,840`, leaving `>= 160w` buffer for final MS Word verification).

### Projected Section-by-Section Word Budget (`WORD_RE` / Estimated MS Word)

| Component | Round #1 (`WORD_RE`) | Planned R2 Delta (`WORD_RE`) | Projected R2 (`WORD_RE`) | Key Changes |
|---|---:|---:|---:|---|
| Front Matter (`[P001–P005]`) | 57 | +3 | 60 | `#35` (`University of the Aegean`, email/order) |
| Abstract + Keywords (`[P006–P008]`) | 218 (`[P007]`: 198) | −8 | 210 (`[P007]`: ~190) | `#3`, `#16` (Opt. A), `#17`, `#24` |
| §1 Introduction (`[P009–P012]`) | 264 | −10 | 254 | `#3`, `#11`, `#13`, `#24`, `#29`, `#33` |
| §2 & §2.1 (`[P013–P020]`) | 593 | −45 | 548 | `#3`, `#13`, `#18`, `#24`, `#31`, trim overlap |
| §3 CUX Foundations (`[P021–P027]`) | 522 | −45 | 477 | `#8`, `#14`, trim `[P027]` echo |
| §4 Personas & Context (`[P028–P032]`) | 338 | −25 | 313 | `#14`, merge `[P031]+[P032]` |
| Table 1 (`[P033]` + `## Table 1`) | 39 | +4 | 43 | `#15`, `#36` |
| §5 GEW (`[P034–P037]`) | 254 | −15 | 239 | `#6` (Patch 4a–4b), `#19`, `#33` |
| §6 Walk-Through & Fig. 1 (`[P039–P043]`) | 228 | +45 | 273 | `#11` (archaeological site anchor), `#30` |
| §7 UEQ-S & Micro-Diary (`[P044–P049]`) | 265 | +5 | 270 | `#7` (Patch 5), `#10`, `#18`, `#24` |
| Table 2 (`[P048]` + `## Table 2`) | 60 | +18 | 78 | `#10`, `#23` caption note |
| §8 Framework & Fig. 2 (`[P050–P057]`) | 403 | +215 | 618 | `#1` (+200–240w spec), `#2` (P1/P2), `#3`, `#4`, `#8`, `#9` (Supp. ref), `#20` prose, `#32`, `#37` |
| §9 (`9.1–9.3`, `[P058–P095]`) | 500 | +145 | 645 | `#2`, `#3`, `#4` (Patch 3), `#5` split, `#11`, `#21`, `#22`, `#25`, `#32`, `#33`, `#34` |
| End Matter (`COI`, `Funding`, `Data Access`, `AI Use`) | 26 | +85 | 111 | `#12`, `#26` (add ~25w if CRediT `Author Contributions` selected in `D16`) |
| References (18 → 20 entries: +ACUX-R, +WCAG 2.2) | 681 | +75 | 756 | `#8` (`Konstantakis et al. 2022b`), `#34` (`W3C 2024`), `#28` (`Royo-Vela`) |
| **Total (`WORD_RE` — overcounts DOIs ~+125w)** | **4,448** | **+447** | **~4,895** | **PASS (`~105w` under 5,000 `WORD_RE` cap)** |
| **Estimated MS Word Total (actual JCAA count)** | **4,335** | **+435** | **~4,770** | **PASS (`~230w` under 5,000 MS Word cap)** |

---

## 5. Phased, Chunked Round #2 Execution Plan (Stages 1–6)

All manuscript edits occur exclusively as surgical diffs in `staging_diffs/` (applied sequentially via `scripts/apply_diffs.py` onto `working/manuscript_revised.md` only after explicit `--dry-run` review and author approval). `inputs/original_submitted.docx` and `working/manuscript_mirror.md` are NEVER modified.

### Stage 1 — Tooling, XML Fidelity & Linter Upgrades *(Zero Manuscript Edits)*
- **Files:** `scripts/export_revised_docx.py`, `scripts/lint_manuscript.py`.
- **Changes:**
  1. `_get_dominant_rpr()`: strip `w:highlight`, `w:shd`, `w:u`, and non-automatic `w:color` (`#27`).
  2. `export_from_template()`: strip `<w:numPr>` on `[P009]` and normalize to `[P013]` heading XML (`#29`); strip `<w:numPr>` on `[P056]` and clone `[P051]` body XML (`#20`); add `^...^` superscript parsing in `_populate_p_runs()` (`#35`); normalize `[P043]` to `Roboto` `sz=20` (`#30`); add style-cloning rules for `9.1–9.3` subheadings (from `[P018]`) and new end-matter headings (from `[P060]`/`[P062]`) (`#12, #25, #26`); add optional `--figures-dir working/figures` override to inject updated raster images for Figures 1–2 without touching `inputs/original_submitted.docx` (`#38`).
  3. `lint_manuscript.py`: strip `"adapted from "` prefix in `[P048]`; implement Harvard single-before-multi-author sorting + `a`/`b` suffix tracking; output both `WORD_RE` and `MS_WORD_APPROX`; add UK/US spelling consistency check.
- **Validation Gate:** Export Round #1 MD into `/tmp/stage1_xml_verify.docx` and run an automated XML assertion verifying `0` `<w:numPr>` on `[P009]`/`[P056]`, `0` `<w:highlight>`/`<w:u>` in References, preserved superscripts on `[P002–P003]`, and identical page margins/geometry to `inputs/original_submitted.docx`.

### Stage 2 (Chunk R2-A) — Front Matter, Abstract, §1, §2 & §2.1
- **Diff file:** `staging_diffs/r2_chunk_A_front_sec1_2.diff`
- **Anchors:** `[P002–P003]`, `[P007]`, `[P009–P020]`
- **Closes:** `#3`, `#11` (§1), `#13`, `#16`, `#17`, `#18` (§2), `#24` (early defs), `#29`, `#31`, `#33`, `#35` (title page)
- **Target delta:** `−60w` to `−45w` (`WORD_RE` cumulative: `~4,390–4,405w`).
- **Validation Gate:** `--dry-run`, Abstract `<= 300w`, headings `< 75 chars`, zero reviewer-reply cadence.

### Stage 3 (Chunk R2-B) — §3, §4, Table 1 & §5
- **Diff file:** `staging_diffs/r2_chunk_B_sec3_4_5.diff`
- **Anchors:** `[P022–P037]`, `## Table 1`
- **Closes:** `#6` (Patch 4a–4b), `#8` (§3 ACUX-R cite), `#14`, `#15`, `#19`, `#24`, `#33`, `#36`
- **Target delta:** `−85w` to `−65w` (`WORD_RE` cumulative: `~4,305–4,340w`).
- **Validation Gate:** `--dry-run`, confirm `[P031]+[P032]` merge maintains 4–6 sentence paragraph flow, GEW phrasing matches UNIGE CISA, and `Konstantakis et al. 2022a/2022b` flags cleanly pending Stage 5 References.

### Stage 4 (Chunk R2-C) — §6, §7, Table 2, §8, Figures 1–2 & Supplementary File S1
- **Diff file:** `staging_diffs/r2_chunk_C_sec6_7_8.diff`
- **New artifacts:** `working/supplementary_S1_ccim_protocol.md`, `working/figures/figure1_r2.png`, `working/figures/figure2_r2.png` (per `D17`)
- **Anchors:** `[P039–P057]`, `## Table 2`
- **Closes:** `#1`, `#2` (§8 P1/P2), `#3` (§8), `#4` (§8 pseudonymization), `#7` (Patch 5), `#8` (§8 Step 1), `#9`, `#10`, `#11` (§6 site walk-through), `#18` (§7), `#20` (§8 prose), `#23`, `#24`, `#30`, `#32` (§8), `#37`, `#38`
- **Target delta:** `+270w` to `+305w` (`WORD_RE` cumulative: `~4,580–4,640w`).
- **Validation Gate:** `--dry-run`, visually inspect updated Figure 1 & 2 images, verify zero ungrounded `%` targets anywhere in manuscript, verify UEQ-S/GEW timing matches Figure 2 verbatim.

### Stage 5 (Chunk R2-D) — §9 (`9.1–9.3`), End Matter & Verified 20-Entry References
- **Diff file:** `staging_diffs/r2_chunk_D_sec9_endmatter_refs.diff`
- **Anchors:** `[P058–P095]`, `[P060–P082]` (+ new end-matter paragraphs)
- **Closes:** `#2` (§9.3), `#3` (§9.3), `#4` (Patch 3), `#5`, `#8` (Refs `2022a`/`2022b`), `#11` (§9.1), `#12`, `#16` (if Opt. B), `#21`, `#22`, `#25`, `#26`, `#27`, `#28`, `#32` (§9.3), `#33`, `#34`, `#35` (if CRediT)
- **Target delta:** `+295w` to `+325w` (`WORD_RE` cumulative: `~4,875–4,965w` / MS Word est. `~4,750–4,835w`).
- **Validation Gate:** `--dry-run`, 20/20 citation ↔ reference parity, alphabetical single-before-multi-author Harvard order, `0` APA artifacts, `0` mixed US/UK spelling tokens, all headings `< 75 chars`.

### Stage 6 — Global Audit, Final DOCX Exports & Response Synchronization
- Run `scripts/lint_manuscript.py` → `working/current_audit_report.md`.
- Run `scripts/export_revised_docx.py --track-diff --figures-dir working/figures` → `working/revised_manuscript.docx` + `working/revision_diff_summary.md`.
- Export `working/supplementary_S1_ccim_protocol.docx` (separate upload file, outside main word count).
- Run automated XML audit on `working/revised_manuscript.docx` confirming 1:1 fidelity with `inputs/original_submitted.docx` (page size, margins, Roboto font family, table borders/widths, heading hierarchy, zero highlights/underlines in References, zero double numbering, zero bullets on `[P056]`).
- Visually inspect rendered pages via LibreOffice PDF conversion (`pdftoppm` PNG thumbnails) if available, checking every heading, table, figure, caption, and end-matter block.
- Update `working/rebuttal_matrix.md`, `working/response_to_reviewers.md`, `working/response_to_reviewers_submission.md` & `.docx` (documenting Round #2 refinements, verified MS Word count, AI disclosure, and Supplementary File S1), and prepare PR review summary on `revision-r2`.

---

## 6. Author Decision Checklist (`D1`–`D17`) — Confirmed & Locked

All 17 author decisions (`D1`–`D17`) were explicitly confirmed ("All Confirmed" + A1–A6) prior to staging diffs:

- [x] **`D1` — [REVERSES `R1.6` lock] Matching Mechanism Specification (`Change #1`, Rejection Risk):** Approved: 5-point Likert weights `w_p = (r_p − 1) / sum(r_k − 1)` (`1/8` uniform fallback, manual slider override), curatorial POI/narrative ACUX tags `c_{j,p}` + hard situational filters, weighted affinity ranking + top-3 diversity floor, and bounded `±0.10` user-confirmed post-visit/`+24h` update separating pragmatic UI fixes from hedonic/diary/GEW cultural updates.
- [x] **`D2` — [REVERSES `R1.5` rebuttal lock] Research Propositions (`Change #2` / Patch 1):** Confirmed directional Research Propositions `P1` and `P2` replacing `+15%` and `+20%` in `[P055]` and `[P094]`.
- [x] **`D3` — [UPDATES `R1.1` label lock] Unified Contribution Label (`Change #3` / Patch 2):** Confirmed `"conceptual design-and-evaluation framework"` throughout and `[P050]` renamed to `8. The CCIM Design-and-Evaluation Framework`.
- [x] **`D4` — [MODIFIES `R1.8` prohibition lock] Retrospection & Ecological Validity (`Change #7` / Patch 5):** Confirmed Patch 5 in `[P046]` (`"active mobile prompting"`, zero mid-visit capture, `+24h` retrospective caveat, untested ecological validity definition).
- [x] **`D5` — [MODIFIES R1 18-ref freeze] Cite ACUX-R (`Change #8`):** Confirmed adding `Konstantakis et al. 2022b` (*Big Data and Cognitive Computing*, `6(4): 144`, `10.3390/bdcc6040144`), disambiguating `2022a`/`2022b`, and adding 1-sentence delta vs. ACUX-R.
- [x] **`D6` — [UPDATES R1 locked Ch. 5 draft] GEW Modular Status & Administration (`Changes #6, #19` / Patch 4a–4b):** Confirmed `"optional, modular add-on"` across §5, `[P034]` renamed (`70 chars`), and `[P036]` selective intensity marking per `Scherer et al. (2013)` / UNIGE CISA.
- [x] **`D7` — [UPDATES R1 single-heading §9] §9 Subheadings, GDPR Art. 9 & Study Design (`Changes #4, #5, #21, #22, #25` / Patch 3):** Confirmed `9.1–9.3`, privacy/fairness split, Patch 3, limitations (incl. no Greek GEW, self-selection, attrition, GDPR Art. 8 minors), and primary outcome/comparator/pilot-informed power-planning rationale.
- [x] **`D8` — ACUX Likert Self-Identification Instrument & Placement (`Change #9`):** Confirmed **Option A**: 8 single-item 5-point Likert statements (`1 = not at all like me` to `5 = very much like me`) hosted in **Supplementary File S1**, referenced in §8 Step 1.
- [x] **`D9` — UEQ-S Rated Construct (`Change #10`):** Confirmed UEQ-S targets the **CCIM-supported mobile recommendation interface and delivered interpretive guidance**.
- [x] **`D10` — Archaeological Site Anchor (`Changes #11 & #1`):** Confirmed **Option (b)**: illustrative multi-zone open-air archaeological park and site museum archetype.
- [x] **`D11` — Generative AI Use Disclosure (`Change #12`):** Confirmed end-matter `Declaration of Generative AI Use` disclosing ChatGPT, Claude, DeepSeek, and Google Antigravity/Gemini under author direction with zero AI-generated empirical data.
- [x] **`D12` — Machine Learning in Abstract (`Change #16`):** Confirmed **Option A**: delete `"machine learning integration and "` from `[P007]`.
- [x] **`D13` — Data Accessibility Statement (`Change #26`):** Confirmed **Option A**: no empirical data generated; protocol materials in **Supplementary File S1**.
- [x] **`D14` — `Admad, M` & Surname Hyphenation (`Change #28`):** Confirmed keeping `Admad, M` verbatim in `[P066]` (`10.1145/3265986`) and hyphenating `Royo-Vela and Garzón-Paredes (2023)` in `[P042]` and `[P076]`.
- [x] **`D15` — Spelling Convention (`Change #33`):** Confirmed **Option A: US English** in body/headings/tables (`harmonisation` and `behaviour` kept verbatim in Reference titles only).
- [x] **`D16` — Title Page Metadata & `Author Contributions` (`Change #35`):** Confirmed `"University of the Aegean"`, `Given Surname` order with preserved superscripts, verified published handle **`mkonstadakis@aegean.gr`**, and omitting CRediT `Author Contributions`.
- [x] **`D17` — Figures 1 & 2 Raster Updates (`Change #38`):** Confirmed **Option B**: 300-DPI monochrome replacement diagrams generated in `working/figures/` via `scripts/generate_r2_figures.py`.

---

## 7. Round #2 Final Verification Metrics — Stage 6 Complete (Approved, Applied & Exported)

All 4 staged diff files (`26` hunks) were approved (`Approve & Export`), applied sequentially to `working/manuscript_revised.md`, exported to `working/revised_manuscript.docx` (`--figures-dir working/figures --track-diff`), and paired with exported companion deliverables (`working/supplementary_S1_ccim_protocol.docx`, `working/response_to_reviewers_submission.docx`), updated `working/rebuttal_matrix.md`, `working/response_to_reviewers.md`, `working/current_audit_report.md`, and `working/revision_diff_summary.md`. `inputs/original_submitted.docx`, `working/manuscript_mirror.md`, `main`, and `revision-r1-frozen` remain untouched.

| Gate / Check | Result | Status |
|---|---|---:|
| Total words (`WORD_RE`, incl. URLs, tables, refs) | **4,923** (`+77` headroom vs. 5,000) | PASS |
| Estimated MS Word count (`MS_WORD_EST`, URLs = 1w) | **4,801** (`+199` headroom vs. 5,000) | PASS |
| Abstract (`[P007]`) | **170 words** (vs. 300 cap) | PASS |
| Section headings (`19` total) | All `< 75` chars (max: `[P034]` `70` chars) | PASS |
| Citation ↔ Reference parity (`lint_manuscript.py`) | **68 citations / 20 refs** (`0` missing, `0` unused, `0` mismatch, `0` ambiguous, `0` alpha/APA errors) | PASS |
| Ungrounded `%` / `taxonomy` / duplicate paras / `$` LaTeX | `0` / `0` / `0` / `0` | PASS |
| UK spelling tokens (body & tables vs. verbatim Refs) | `[]` in body/tables; `['harmonisation', 'behaviour']` in Refs only | PASS |
| `sectPr` page size & margins vs. `original_submitted.docx` | Byte-for-byte identical | PASS |
| References raw XML (`20/20` entries) | `0` `w:highlight`, `0` `w:u`, `0` `#1155cc`/`#222222` (after fixing `w:pPr/w:rPr` scrubbing in `export_revised_docx.py`) | PASS |
| Title-page superscripts (`[P002]`, `[P003]`) | `['1,*', '1', '1']` and `['1']` preserved | PASS |
| `1. Introduction`, `[P056]`, `Figure 1 -` | `numPr=False`, `b=True`/`i=False` on `[P009]`; `numPr=False` on `[P056]`; `Nova Mono` removed from `[P043]` | PASS |
| `9.1–9.3` & end-matter headings (`Data Access`, `AI Use`) | `9.1–9.3`: `Roboto sz=23 b=True i=False keepNext`; End matter: `Roboto sz=26 b=True i=True keepNext` (after fixing `w:i w:val="0"` stripping on `proto_end_h1`) | PASS |
| Embedded 300-DPI figures (`word/media/`) | `image1.jpg` (`2082×1172`, `247,110 B`); `image2.jpg` (`2772×1558`, `570,909 B`) | PASS |

**Residual `UNVERIFIED — [MANUAL / EXTERNAL]` items for final author browser check:** `Casillo et al. (2023)` SpringerLink issue `14(4)` vs `(6)`; `Konstantakis (2023)` ACM DL `Article 32`; `Othman et al. (2024)` ACM DL issue `17(2)` vs `(3)`; direct `ubiquitypress.com` Generative AI policy page (HTTP 403).

