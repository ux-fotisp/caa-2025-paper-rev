# Baseline Manuscript Audit Report

- **Source mirror:** `working/manuscript_revised.md`
- **Source DOCX checked for strikethrough:** `inputs/original_submitted.docx`
- **Total paragraphs indexed:** 93 (`[P001]`–`[P107]`)
- **Total tables:** 2

---

## 1. Word Count Summary (JCAA Hard Cap: 5,000 words)

- **Exact total word count (`WORD_RE`, body + references + tables):** **4,923 words** (PASS, +77 words headroom)
- **Estimated MS Word count (`MS_WORD_EST`, URLs counted as 1 word):** **4,801 words** (PASS, +199 words headroom)
- **Abstract word count (`[P007]`):** **170 words** (PASS vs. 300-word cap)

| Section ID | Section | Paragraphs | Words |
|---|---|---:|---:|
| `P001–P005` | Front Matter (Title & Authors) | 5 | 59 |
| `P006` | Abstract | 3 | 190 |
| `P009` | 1. Introduction | 4 | 281 |
| `P013` | 2. Research Context and Rationale | 5 | 274 |
| `P018` | 2.1 Theoretical Contribution and Scope | 3 | 186 |
| `P021` | 3. Cultural User Experience (CUX) and User-Profiling Foundations | 6 | 441 |
| `P028` | 4. User Personas and Context in Intelligent Matching | 5 | 309 |
| `P034` | 5. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension | 4 | 257 |
| `P039` | 6. ACUX Persona Profiling – Traditionalist Walk-Through | 5 | 231 |
| `P044` | 7. Integrating UEQ-S and Micro-Diary Evaluation | 5 | 285 |
| `P050` | 8. The CCIM Design-and-Evaluation Framework | 9 | 716 |
| `P058` | 9. Discussion, Limitations, and Conclusion | 1 | 5 |
| `P097` | 9.1 Deployment Contexts and Archaeological Operational Fit | 2 | 121 |
| `P098` | 9.2 Ethical Governance, Privacy, and Fairness | 3 | 251 |
| `P100` | 9.3 Limitations, Future Evaluation, and Conclusion | 4 | 310 |
| `P060` | Conflict of interest disclosure | 2 | 12 |
| `P062` | Funding | 2 | 14 |
| `P102` | Data Accessibility Statement | 2 | 45 |
| `P104` | Declaration of Generative AI Use | 2 | 85 |
| `P064` | References | 21 | 744 |
| Table | Table 1 (5 rows) | — | 47 |
| Table | Table 2 (9 rows) | — | 60 |
| **Total** | **Complete Manuscript** | **93** | **4923** |

---

## 2. Section Headings & Character Length Audit (JCAA Cap: < 75 characters)

- **Total section headings detected:** 19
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
| `[P034]` | 5. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension | 70 | 67 | OK |
| `[P039]` | 6. ACUX Persona Profiling – Traditionalist Walk-Through | 55 | 52 | OK |
| `[P044]` | 7. Integrating UEQ-S and Micro-Diary Evaluation | 47 | 44 | OK |
| `[P050]` | 8. The CCIM Design-and-Evaluation Framework | 43 | 40 | OK |
| `[P058]` | 9. Discussion, Limitations, and Conclusion | 42 | 39 | OK |
| `[P097]` | 9.1 Deployment Contexts and Archaeological Operational Fit | 58 | 54 | OK |
| `[P098]` | 9.2 Ethical Governance, Privacy, and Fairness | 45 | 41 | OK |
| `[P100]` | 9.3 Limitations, Future Evaluation, and Conclusion | 50 | 46 | OK |
| `[P060]` | Conflict of interest disclosure | 31 | 31 | OK |
| `[P062]` | Funding | 7 | 7 | OK |
| `[P102]` | Data Accessibility Statement | 28 | 28 | OK |
| `[P104]` | Declaration of Generative AI Use | 32 | 32 | OK |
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

---

## 4. In-Text Citations vs. Reference List Cross-Check

- **Total in-text citation instances extracted:** 68
- **Total entries in References section (`[P065]`–`[P092]`):** 20
- **Missing from Reference list:** **0** unique works (0 in-text instances)
- **Unused Reference list entries:** **0**
- **Author/et al. mismatches:** **0** instances
- **Ambiguous citations (same first author + year, missing `a`/`b`):** **0** instances across 1 author-year groups
- **APA `&` in-text citations (must convert to `and`):** **0** instances
- **APA comma-before-year in-text citations (must remove comma for JCAA Harvard):** **0** instances
- **Alphabetical ordering violations in Reference list:** **0**
- **Reference entries with APA formatting (`&`, month in year, `Surname, I.`):** **0**

### 4.1 Citations Missing from the Reference List
- None.

### 4.2 Unused References (Present in Reference List, Never Cited in Text)
- None.

### 4.3 Author / `et al.` Mismatches
- None.

### 4.4 Ambiguous Author-Year Citations (Need `a`/`b` Disambiguation)
- **Konstantakis (2022)** has 2 reference entries (`[P071]`, `[P106]`); cited without `a`/`b` in none.

### 4.5 Reference List Alphabetical & Formatting Issues
- None.

### 4.6 In-Text Citations Requiring JCAA Harvard Conversion (`&` → `and`, remove comma before year)

| Paragraph | Raw In-Text Citation | Issues |
|---|---|---|
