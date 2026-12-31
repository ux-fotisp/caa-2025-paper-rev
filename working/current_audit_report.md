# Baseline Manuscript Audit Report

- **Source mirror:** `working/manuscript_revised.md`
- **Source DOCX checked for strikethrough:** `inputs/original_submitted.docx`
- **Total paragraphs indexed:** 106 (`[P001]`–`[P107]`)
- **Total tables:** 2

---

## 1. Word Count Summary (JCAA Hard Cap: 5,000 words)

- **Exact total word count (`WORD_RE`, body + references + tables):** **5,950 words** (FAIL, -950 words headroom)
- **Estimated MS Word count (`MS_WORD_EST`, URLs counted as 1 word):** **5,779 words** (FAIL, -779 words headroom)
- **Abstract word count (`[P007]`):** **150 words** (PASS vs. 300-word cap)

| Section ID | Section | Paragraphs | Words |
|---|---|---:|---:|
| `P001–P005` | Front Matter (Title & Authors) | 5 | 53 |
| `P006` | Abstract | 3 | 170 |
| `P009` | 1. Introduction | 4 | 261 |
| `P013` | 2. Research Context and Rationale | 4 | 252 |
| `P018` | 2.1 Theoretical Contribution and Scope | 3 | 190 |
| `P108` | 3. Materials and Methods | 3 | 214 |
| `P021` | 4. Cultural User Experience (CUX) and User-Profiling Foundations | 4 | 267 |
| `P028` | 5. User Personas and Context in Intelligent Matching | 6 | 337 |
| `P034` | 6. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension | 3 | 199 |
| `P039` | 7. ACUX Persona Profiling – Traditionalist Walk-Through | 4 | 213 |
| `P044` | 8. Integrating UEQ-S and Micro-Diary Evaluation | 4 | 206 |
| `P050` | 9. The CCIM Design-and-Evaluation Framework | 7 | 465 |
| `P121` | 9.1 Formal Deterministic Matching and Refinement Rules | 5 | 496 |
| `P126` | 9.2 Hypothetical Six-POI Archaeological Park Worked Example | 3 | 453 |
| `P058` | 10. Discussion, Limitations, and Conclusion | 1 | 5 |
| `P097` | 10.1 Deployment Contexts and Archaeological Operational Fit | 2 | 94 |
| `P098` | 10.2 Ethical Governance, Privacy, and Fairness | 3 | 204 |
| `P100` | 10.3 Limitations, Future Evaluation, and Conclusion | 4 | 288 |
| `P129` | Acknowledgements | 2 | 35 |
| `P060` | Conflict of interest disclosure | 2 | 20 |
| `P062` | Funding | 2 | 14 |
| `P102` | Data, scripts, code, and supplementary information availability | 2 | 57 |
| `P104` | Declaration of Generative AI Use | 2 | 85 |
| `P064` | References | 28 | 975 |
| Table | Table 1 (6 rows) | — | 337 |
| Table | Table 2 (9 rows) | — | 60 |
| **Total** | **Complete Manuscript** | **106** | **5950** |

---

## 2. Section Headings & Character Length Audit (JCAA Cap: < 75 characters)

- **Total section headings detected:** 23
- **Headings >= 75 characters (FAIL):** **0**
- **Note:** In `inputs/original_submitted.docx`, all paragraphs use the `normal` style (headings are styled via manual bold/font size rather than Word Heading styles), so `extract_docx.py` did not prefix them with `#`.

| ID | Heading | Full Length | Without Number | Status |
|---|---|---:|---:|---|
| `[P006]` | Abstract | 8 | 8 | OK |
| `[P009]` | 1. Introduction | 15 | 12 | OK |
| `[P013]` | 2. Research Context and Rationale | 33 | 30 | OK |
| `[P018]` | 2.1 Theoretical Contribution and Scope | 38 | 34 | OK |
| `[P108]` | 3. Materials and Methods | 24 | 21 | OK |
| `[P021]` | 4. Cultural User Experience (CUX) and User-Profiling Foundations | 64 | 61 | OK |
| `[P028]` | 5. User Personas and Context in Intelligent Matching | 52 | 49 | OK |
| `[P034]` | 6. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension | 70 | 67 | OK |
| `[P039]` | 7. ACUX Persona Profiling – Traditionalist Walk-Through | 55 | 52 | OK |
| `[P044]` | 8. Integrating UEQ-S and Micro-Diary Evaluation | 47 | 44 | OK |
| `[P050]` | 9. The CCIM Design-and-Evaluation Framework | 43 | 40 | OK |
| `[P121]` | 9.1 Formal Deterministic Matching and Refinement Rules | 54 | 50 | OK |
| `[P126]` | 9.2 Hypothetical Six-POI Archaeological Park Worked Example | 59 | 55 | OK |
| `[P058]` | 10. Discussion, Limitations, and Conclusion | 43 | 39 | OK |
| `[P097]` | 10.1 Deployment Contexts and Archaeological Operational Fit | 59 | 54 | OK |
| `[P098]` | 10.2 Ethical Governance, Privacy, and Fairness | 46 | 41 | OK |
| `[P100]` | 10.3 Limitations, Future Evaluation, and Conclusion | 51 | 46 | OK |
| `[P129]` | Acknowledgements | 16 | 16 | OK |
| `[P060]` | Conflict of interest disclosure | 31 | 31 | OK |
| `[P062]` | Funding | 7 | 7 | OK |
| `[P102]` | Data, scripts, code, and supplementary information availability | 63 | 63 | OK |
| `[P104]` | Declaration of Generative AI Use | 32 | 32 | OK |
| `[P064]` | References | 10 | 10 | OK |

---

## 3. Structural & Guardrail Anomalies

### 3.1 Duplicate Headings
- None (0 duplicate heading strings).

### 3.2 Duplicate Body Paragraphs (Chapter 4 Duplicated in Chapter 5)
- None.

### 3.3 Missing Emotion Modeling / Geneva Emotion Wheel (GEW) Content
- `6. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension` (`[P034]`) contains GEW/emotion modeling content.

### 3.4 Section Numbering & Roadmap Mismatches

### 3.5 Struck-Through Text & Tracked Deletions
- **Markdown mirror:** 0 struck-through spans (`~~` or Unicode strikethrough).
- **Source DOCX XML:** 0 active strikethrough runs, 0 tracked deletions (`w:del`), and 14 explicitly disabled `<w:strike w:val="0"/>` tags.

### 3.6 Table, Quantitative Target & Editorial Anomalies

---

## 4. In-Text Citations vs. Reference List Cross-Check

- **Total in-text citation instances extracted:** 101
- **Total entries in References section (`[P065]`–`[P092]`):** 27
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
