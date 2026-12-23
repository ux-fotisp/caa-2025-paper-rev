# Baseline Manuscript Audit Report

- **Source mirror:** `working/manuscript_mirror.md`
- **Source DOCX checked for strikethrough:** `inputs/original_submitted.docx`
- **Total paragraphs indexed:** 92 (`[P001]`–`[P092]`)
- **Total tables:** 2

---

## 1. Word Count Summary (JCAA Hard Cap: 5,000 words)

- **Exact total word count (body + references + tables):** **4,709 words**
- **Status vs. 5,000-word hard cap:** PASS (+291 words headroom)
- **Abstract word count (`[P007]`):** **201 words** (PASS vs. 300-word cap)

| Section ID | Section | Paragraphs | Words |
|---|---|---:|---:|
| `P001–P005` | Front Matter (Title & Authors) | 5 | 57 |
| `P006` | Abstract | 3 | 221 |
| `P009` | Introduction | 4 | 220 |
| `P013` | 2. Research Context and Rationale | 5 | 364 |
| `P018` | 2.1 Theoretical Contribution and Scope | 3 | 226 |
| `P021` | 3. Cultural User Experience (CUX) and User-Profiling Foundations | 7 | 572 |
| `P028` | 4. Importance of User Personas and Profiling in Intelligent Matching—Content and Context in Recommendation Systems | 6 | 382 |
| `P034` | 5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens | 5 | 367 |
| `P039` | 6. ACUX Persona Profiling – Traditionalist Walk-Through | 5 | 231 |
| `P044` | 7. Integrating UEQ-S and Micro-Diary Studies for Holistic, Low-Burden User Experience Evaluation | 6 | 310 |
| `P050` | 8. Proposed Framework for User Experience Evaluation in Cultural Heritage and Tourism | 8 | 332 |
| `P058` | 9. Applicability to Cultural Heritage and Tourism Settings, Future Prospects, Discussion and Conclusion | 2 | 402 |
| `P060` | Conflict of interest disclosure | 2 | 29 |
| `P062` | Funding | 2 | 14 |
| `P064` | References | 29 | 883 |
| Table | Table 1 (6 rows) | — | 39 |
| Table | Table 2 (10 rows) | — | 60 |
| **Total** | **Complete Manuscript** | **92** | **4709** |

---

## 2. Section Headings & Character Length Audit (JCAA Cap: < 75 characters)

- **Total section headings detected:** 14
- **Headings >= 75 characters (FAIL):** **4**
- **Note:** In `inputs/original_submitted.docx`, all paragraphs use the `normal` style (headings are styled via manual bold/font size rather than Word Heading styles), so `extract_docx.py` did not prefix them with `#`.

| ID | Heading | Full Length | Without Number | Status |
|---|---|---:|---:|---|
| `[P006]` | Abstract | 8 | 8 | OK |
| `[P009]` | Introduction | 12 | 12 | OK |
| `[P013]` | 2. Research Context and Rationale | 33 | 30 | OK |
| `[P018]` | 2.1 Theoretical Contribution and Scope | 38 | 34 | OK |
| `[P021]` | 3. Cultural User Experience (CUX) and User-Profiling Foundations | 64 | 61 | OK |
| `[P028]` | 4. Importance of User Personas and Profiling in Intelligent Matching—Content and Context in Recommendation Systems | 114 | 111 | **FLAG (>= 75)** |
| `[P034]` | 5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens | 68 | 65 | OK |
| `[P039]` | 6. ACUX Persona Profiling – Traditionalist Walk-Through | 55 | 52 | OK |
| `[P044]` | 7. Integrating UEQ-S and Micro-Diary Studies for Holistic, Low-Burden User Experience Evaluation | 96 | 93 | **FLAG (>= 75)** |
| `[P050]` | 8. Proposed Framework for User Experience Evaluation in Cultural Heritage and Tourism | 85 | 82 | **FLAG (>= 75)** |
| `[P058]` | 9. Applicability to Cultural Heritage and Tourism Settings, Future Prospects, Discussion and Conclusion | 103 | 100 | **FLAG (>= 75)** |
| `[P060]` | Conflict of interest disclosure | 31 | 31 | OK |
| `[P062]` | Funding | 7 | 7 | OK |
| `[P064]` | References | 10 | 10 | OK |

---

## 3. Structural & Guardrail Anomalies

### 3.1 Duplicate Headings
- None (0 duplicate heading strings; however, Section 5's body text duplicates Section 4 verbatim—see 3.2 and 3.3).

### 3.2 Duplicate Body Paragraphs (Chapter 4 Duplicated in Chapter 5)
- **CRITICAL:** Found **4** verbatim duplicated paragraph pairs:
  - `[P029]` == `[P035]`: "Contemporary recommendation systems deployed in cultural heritage and tourism environments increasin..."
  - `[P030]` == `[P036]`: "Within recommender systems, the adoption of personas supports emotional resonance and facilitates co..."
  - `[P031]` == `[P037]`: "Recent advances in context-aware recommender systems demonstrate that the integration of situational..."
  - `[P032]` == `[P038]`: "Ultimately, persona-driven, context-sensitive matching systems serve a dual role: optimizing recomme..."

### 3.3 Missing Chapter 5 / Geneva Emotion Wheel (GEW) Content
- **CRITICAL:** Section 5 (`[P034]` *5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens*) contains **0 mentions** of the Geneva Emotion Wheel, GEW, or Scherer. Its 4 body paragraphs (`[P035]`–`[P038]`) are a verbatim copy-paste of Section 4 (`[P029]`–`[P032]`).

### 3.4 Section Numbering & Roadmap Mismatches
- **Roadmap mismatch (`[P012]`):** Introduction promises Chapters 3–10 (including Chapter 9 *integration in pipelines* and Chapter 10 *applicability*), but the manuscript only has sections up to **Section 9** (`[P058]`).
- **Inconsistent numbering:** `Introduction` (`[P009]`) is unnumbered while the next section begins at `2.` (`[P013]`).

### 3.5 Struck-Through Text & Tracked Deletions
- **Markdown mirror:** 0 struck-through spans (`~~` or Unicode strikethrough).
- **Source DOCX XML:** 0 active strikethrough runs, 0 tracked deletions (`w:del`), and 14 explicitly disabled `<w:strike w:val="0"/>` tags.

### 3.6 Table, Quantitative Target & Editorial Anomalies
- **Table anomaly:** Table 1: contains completely empty spacer row(s) at row index [2].
- **Table anomaly:** Table 2: contains completely empty spacer row(s) at row index [2].
- **Table anomaly:** Table 2 header column 3 (`Context-Aware with Personas`) duplicates Table 1's column 3 header (likely copy-paste error; caption `[P048]` expects Cultural UX examples).
- **Ungrounded quantitative target (`[P055]`):** `15%` in `...ecommendations increase UEQ-S scores by 15%; diaries reveal 20% more nuances than s...` (violates `GEMINI.md` guardrail; replace with directional Research Propositions).
- **Ungrounded quantitative target (`[P055]`):** `20%` in `...ase UEQ-S scores by 15%; diaries reveal 20% more nuances than surveys alone....` (violates `GEMINI.md` guardrail; replace with directional Research Propositions).
- **Ungrounded quantitative target (`[P059]`):** `15-30%` in `...varied contexts, testing hypotheses of 15-30% gains in metrics like UEQ-S scores and...` (violates `GEMINI.md` guardrail; replace with directional Research Propositions).
- **Editorial/formatting (`[P045]`):** Double opening parenthesis `((`.
- **Editorial/formatting (`[P046]`):** Missing space after period following parenthesis `).X`.
- **Editorial/formatting (`[P053]`):** Stray space inside hyphenated `pre- visit`.
- **Editorial/formatting (`[P061]`):** References `PCI rule` (Peer Community In) instead of JCAA policy.

---

## 4. In-Text Citations vs. Reference List Cross-Check

- **Total in-text citation instances extracted:** 68
- **Total entries in References section (`[P065]`–`[P092]`):** 28
- **Missing from Reference list:** **2** unique works (4 in-text instances)
- **Unused Reference list entries:** **2**
- **Author/et al. mismatches:** **11** instances
- **Ambiguous citations (same first author + year, missing `a`/`b`):** **12** instances across 3 author-year groups
- **APA `&` in-text citations (must convert to `and`):** **17** instances
- **APA comma-before-year in-text citations (must remove comma for JCAA Harvard):** **62** instances
- **Alphabetical ordering violations in Reference list:** **3**
- **Reference entries with APA formatting (`&`, month in year, `Surname, I.`):** **2**

### 4.1 Citations Missing from the Reference List
- **Hinderks et al. (2019)** — cited in `[P045]`, `[P053]` — **NOT FOUND in References**.
- **Serafin et al. (2023)** — cited in `[P059]`, `[P059]` — **NOT FOUND in References**.

### 4.2 Unused References (Present in Reference List, Never Cited in Text)
- `[P069]` Cao (2024): Cao S (2024) Emotion and cognition: On the cognitive processing model of nostalgia. Frontiers in Psychology, 15, 1440536...
- `[P088]` Huang (2025): Huang X, Li Y, Tian F (2025) Enhancing user experience in interactive virtual museums for cultural heritage learning thr...

### 4.3 Author / `et al.` Mismatches
- `[P015]` `Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).
- `[P015]` `Konstantakis, 2022` → In-text cites single surname (`Konstantakis`), but reference `[P076]` has 5 authors (needs `et al.`).
- `[P015]` `Konstantakis, 2018` → In-text cites single surname (`Konstantakis`), but matching 2018/multi-author references have >=3 authors (needs `et al.` + `a`/`b`).
- `[P024]` `Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).
- `[P025]` `Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).
- `[P027]` `Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).
- `[P030]` `Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).
- `[P036]` `Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).
- `[P059]` `e.g., Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).
- `[P059]` `Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).
- `[P059]` `Konstantakis et al., 2023` → In-text uses `et al.`, but reference `[P077]` lists only 1 author (Konstantakis).

### 4.4 Ambiguous Author-Year Citations (Need `a`/`b` Disambiguation)
- **Casillo (2021)** has 2 reference entries (`[P065]`, `[P070]`); cited without `a`/`b` in `[P014]`, `[P031]`, `[P032]`, `[P037]`, `[P038]`.
- **Konstantakis (2018)** has 2 reference entries (`[P074]`, `[P075]`); cited without `a`/`b` in `[P015]`.
- **Schrepp (2017)** has 2 reference entries (`[P072]`, `[P087]`); cited without `a`/`b` in `[P015]`, `[P020]`, `[P045]`, `[P046]`, `[P053]`, `[P059]`.

### 4.5 Reference List Alphabetical & Formatting Issues
- **Out of alphabetical order:** `[P066]` Almeshari (2019) appears after `[P065]` Casillo (2021)
- **Out of alphabetical order:** `[P073]` Ismail (2014) appears after `[P072]` Schrepp (2017)
- **Out of alphabetical order:** `[P088]` Huang (2025) appears after `[P087]` Schrepp (2017)
- **APA-formatted reference entry:** `[P074]` Konstantakis (2018) uses `&`, month in year, or `Surname, I.` punctuation.
- **APA-formatted reference entry:** `[P075]` Konstantakis (2018) uses `&`, month in year, or `Surname, I.` punctuation.

### 4.6 In-Text Citations Requiring JCAA Harvard Conversion (`&` → `and`, remove comma before year)

| Paragraph | Raw In-Text Citation | Issues |
|---|---|---|
| `[P014]` | `Casillo et al., 2021` | Comma before year |
| `[P015]` | `Konstantakis et al., 2023` | Comma before year |
| `[P015]` | `Konstantakis, 2022` | Comma before year |
| `[P015]` | `Konstantakis, 2018` | Comma before year |
| `[P015]` | `Schrepp, Hinderks & Thomaschewski, 2017` | APA `&` → `and`, Comma before year |
| `[P015]` | `Bolger et al., 2003` | Comma before year |
| `[P016]` | `Saariluoma & Jokinen, 2014` | APA `&` → `and`, Comma before year |
| `[P017]` | `Mark, 2023` | Comma before year |
| `[P019]` | `McKercher & du Cros, 2003` | APA `&` → `and`, Comma before year |
| `[P019]` | `e.g., McKercher & du Cros, 2003` | APA `&` → `and`, Comma before year |
| `[P020]` | `Schrepp, Hinderks & Thomaschewski, 2017` | APA `&` → `and`, Comma before year |
| `[P020]` | `Bolger et al., 2003` | Comma before year |
| `[P020]` | `Scherer, 2005` | Comma before year |
| `[P022]` | `Ismail et al., 2014` | Comma before year |
| `[P022]` | `McKercher & du Cros, 2003` | APA `&` → `and`, Comma before year |
| `[P023]` | `Almeshari et al., 2019` | Comma before year |
| `[P024]` | `Konstantakis et al., 2023` | Comma before year |
| `[P024]` | `McKercher & du Cros, 2003` | APA `&` → `and`, Comma before year |
| `[P025]` | `Konstantakis et al., 2023` | Comma before year |
| `[P027]` | `Konstantakis et al., 2023` | Comma before year |
| `[P027]` | `McKercher & du Cros, 2003` | APA `&` → `and`, Comma before year |
| `[P030]` | `McKercher & du Cros, 2003` | APA `&` → `and`, Comma before year |
| `[P030]` | `Konstantakis et al., 2023` | Comma before year |
| `[P031]` | `Casillo et al., 2021` | Comma before year |
| `[P032]` | `Casillo et al., 2021` | Comma before year |
| `[P036]` | `McKercher & du Cros, 2003` | APA `&` → `and`, Comma before year |
| `[P036]` | `Konstantakis et al., 2023` | Comma before year |
| `[P037]` | `Casillo et al., 2021` | Comma before year |
| `[P038]` | `Casillo et al., 2021` | Comma before year |
| `[P040]` | `Konstantakis et al., 2022` | Comma before year |
| `[P042]` | `Garzón-Paredes & Royo-Vela, 2023` | APA `&` → `and`, Comma before year |
| `[P042]` | `Konstantakis et al., 2022` | Comma before year |
| `[P045]` | `Mark, 2023` | Comma before year |
| `[P045]` | `Schrepp, Hinderks & Thomaschewski, 2017` | APA `&` → `and`, Comma before year |
| `[P045]` | `Hinderks et al., 2019` | Comma before year |
| `[P046]` | `Bolger et al., 2003` | Comma before year |
| `[P046]` | `Spillers, 2023` | Comma before year |
| `[P046]` | `Travis & Hodgson, 2023` | APA `&` → `and`, Comma before year |
| `[P046]` | `User Interviews, 2024` | Comma before year |
| `[P046]` | `Travis & Hodgson, 2023` | APA `&` → `and`, Comma before year |
| `[P046]` | `Schrepp et al., 2017` | Comma before year |
| `[P047]` | `Bolger et al., 2003` | Comma before year |
| `[P047]` | `Konstantakis et al., 2022` | Comma before year |
| `[P047]` | `Travis & Hodgson, 2023` | APA `&` → `and`, Comma before year |
| `[P047]` | `Garzón-Paredes & Royo-Vela, 2023` | APA `&` → `and`, Comma before year |
| `[P049]` | `Mark, 2023` | Comma before year |
| `[P052]` | `Konstantakis et al., 2022` | Comma before year |
| `[P053]` | `Schrepp, Hinderks & Thomaschewski, 2017` | APA `&` → `and`, Comma before year |
| `[P053]` | `Hinderks et al., 2019` | Comma before year |
| `[P053]` | `Sacharin et al., 2012` | Comma before year |
| `[P054]` | `User Interviews, 2024` | Comma before year |
| `[P056]` | `Vosinakis, 2025` | Comma before year |
| `[P056]` | `Othman et al., 2024` | Comma before year |
| `[P059]` | `Raptis et al., 2019` | Comma before year |
| `[P059]` | `Serafin et al., 2023` | Comma before year |
| `[P059]` | `e.g., Konstantakis et al., 2023` | Comma before year |
| `[P059]` | `Konstantakis et al., 2023` | Comma before year |
| `[P059]` | `Schrepp et al., 2017` | Comma before year |
| `[P059]` | `Bolger et al., 2003` | Comma before year |
| `[P059]` | `Raptis et al., 2019` | Comma before year |
| `[P059]` | `Serafin et al., 2023` | Comma before year |
| `[P059]` | `Konstantakis et al., 2023` | Comma before year |
