# Baseline Manuscript Audit Report

- **Source mirror:** `working/manuscript_revised.md`
- **Source DOCX checked for strikethrough:** `inputs/original_submitted.docx`
- **Total paragraphs indexed:** 84 (`[P001]`–`[P082]`)
- **Total tables:** 2

---

## 1. Word Count Summary (JCAA Hard Cap: 5,000 words)

- **Exact total word count (body + references + tables):** **4,448 words**
- **Status vs. 5,000-word hard cap:** PASS (+552 words headroom)
- **Abstract word count (`[P007]`):** **198 words** (PASS vs. 300-word cap)

| Section ID | Section | Paragraphs | Words |
|---|---|---:|---:|
| `P001–P005` | Front Matter (Title & Authors) | 5 | 57 |
| `P006` | Abstract | 3 | 218 |
| `P009` | 1. Introduction | 4 | 264 |
| `P013` | 2. Research Context and Rationale | 5 | 349 |
| `P018` | 2.1 Theoretical Contribution and Scope | 3 | 244 |
| `P021` | 3. Cultural User Experience (CUX) and User-Profiling Foundations | 7 | 522 |
| `P028` | 4. User Personas and Context in Intelligent Matching | 6 | 338 |
| `P034` | 5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens | 4 | 254 |
| `P039` | 6. ACUX Persona Profiling – Traditionalist Walk-Through | 5 | 228 |
| `P044` | 7. Integrating UEQ-S and Micro-Diary Evaluation | 6 | 265 |
| `P050` | 8. Proposed CCIM Evaluation Framework | 8 | 403 |
| `P058` | 9. Discussion, Limitations, and Conclusion | 5 | 500 |
| `P060` | Conflict of interest disclosure | 2 | 12 |
| `P062` | Funding | 2 | 14 |
| `P064` | References | 19 | 681 |
| Table | Table 1 (5 rows) | — | 39 |
| Table | Table 2 (9 rows) | — | 60 |
| **Total** | **Complete Manuscript** | **84** | **4448** |

---

## 2. Section Headings & Character Length Audit (JCAA Cap: < 75 characters)

- **Total section headings detected:** 14
- **Headings >= 75 characters (FAIL):** **0**
- **Note:** In `inputs/original_submitted.docx`, all paragraphs use the `normal` style (headings are styled via manual bold/font size rather than Word Heading styles), so `extract_docx.py` did not prefix them with `#`.

| ID | Heading | Full Length | Without Number | Status |
|---|---|---:|---:|---|
| `[P006]` | Abstract | 8 | 8 | OK |
| `[P009]` | 1. Introduction | 15 | 12 | OK |
| `[P013]` | 2. Research Context and Rationale | 33 | 30 | OK |
| `[P018]` | 2.1 Theoretical Contribution and Scope | 38 | 34 | OK |
| `[P021]` | 3. Cultural User Experience (CUX) and User-Profiling Foundations | 64 | 61 | OK |
| `[P028]` | 4. User Personas and Context in Intelligent Matching | 52 | 49 | OK |
| `[P034]` | 5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens | 68 | 65 | OK |
| `[P039]` | 6. ACUX Persona Profiling – Traditionalist Walk-Through | 55 | 52 | OK |
| `[P044]` | 7. Integrating UEQ-S and Micro-Diary Evaluation | 47 | 44 | OK |
| `[P050]` | 8. Proposed CCIM Evaluation Framework | 37 | 34 | OK |
| `[P058]` | 9. Discussion, Limitations, and Conclusion | 42 | 39 | OK |
| `[P060]` | Conflict of interest disclosure | 31 | 31 | OK |
| `[P062]` | Funding | 7 | 7 | OK |
| `[P064]` | References | 10 | 10 | OK |

---

## 3. Structural & Guardrail Anomalies

### 3.1 Duplicate Headings
- None (0 duplicate heading strings; however, Section 5's body text duplicates Section 4 verbatim—see 3.2 and 3.3).

### 3.2 Duplicate Body Paragraphs (Chapter 4 Duplicated in Chapter 5)
- None.

### 3.3 Missing Chapter 5 / Geneva Emotion Wheel (GEW) Content
- Section 5 contains GEW/emotion modeling content.

### 3.4 Section Numbering & Roadmap Mismatches

### 3.5 Struck-Through Text & Tracked Deletions
- **Markdown mirror:** 0 struck-through spans (`~~` or Unicode strikethrough).
- **Source DOCX XML:** 0 active strikethrough runs, 0 tracked deletions (`w:del`), and 14 explicitly disabled `<w:strike w:val="0"/>` tags.

### 3.6 Table, Quantitative Target & Editorial Anomalies
- **Ungrounded quantitative target (`[P055]`):** `15%` in `...hypothesized to raise UEQ-S scores by +15% and micro-diaries to surface +20% more...` (violates `GEMINI.md` guardrail; replace with directional Research Propositions).
- **Ungrounded quantitative target (`[P055]`):** `20%` in `...s by +15% and micro-diaries to surface +20% more nuances than surveys alone....` (violates `GEMINI.md` guardrail; replace with directional Research Propositions).

---

## 4. In-Text Citations vs. Reference List Cross-Check

- **Total in-text citation instances extracted:** 63
- **Total entries in References section (`[P065]`–`[P092]`):** 18
- **Missing from Reference list:** **1** unique works (1 in-text instances)
- **Unused Reference list entries:** **0**
- **Author/et al. mismatches:** **0** instances
- **Ambiguous citations (same first author + year, missing `a`/`b`):** **0** instances across 0 author-year groups
- **APA `&` in-text citations (must convert to `and`):** **0** instances
- **APA comma-before-year in-text citations (must remove comma for JCAA Harvard):** **0** instances
- **Alphabetical ordering violations in Reference list:** **1**
- **Reference entries with APA formatting (`&`, month in year, `Surname, I.`):** **0**

### 4.1 Citations Missing from the Reference List
- **adapted from Schrepp, Hinderks and Thomaschewski (2017)** — cited in `[P048]` — **NOT FOUND in References**.

### 4.2 Unused References (Present in Reference List, Never Cited in Text)
- None.

### 4.3 Author / `et al.` Mismatches
- None.

### 4.4 Ambiguous Author-Year Citations (Need `a`/`b` Disambiguation)
- None.

### 4.5 Reference List Alphabetical & Formatting Issues
- **Out of alphabetical order:** `[P071]` Konstantakis (2022) appears after `[P070]` Konstantakis (2023)

### 4.6 In-Text Citations Requiring JCAA Harvard Conversion (`&` → `and`, remove comma before year)

| Paragraph | Raw In-Text Citation | Issues |
|---|---|---|
