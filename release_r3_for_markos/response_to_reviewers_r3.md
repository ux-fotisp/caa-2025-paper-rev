# Point-by-Point Response to Reviewers — Revision Round #3 (PCI Archaeology Reformation)

**Revised Manuscript Title:** *Culturally Contextualized Intelligent Matching (CCIM): An ACUX-Based Framework for Adaptive Heritage Recommendations and User Experience Evaluation*  
**Previous Title:** *Culturally Contextualized Intelligent Matching: User Profiling Analysis and Model Development based on ACUX typology for Matching Personas and Evaluation of User Experience*  
**Authors:** Fotios Pastrakis, Markos Konstantakis, George Caridakis (Department of Cultural Technology and Communication, University of the Aegean, 81100 Mytilene, Greece)

Dear Recommender and Reviewers,

We sincerely thank Reviewer #1 (Dr. Amalia G. Sabiescu), Reviewer #2 (Anonymous Reviewer), and the Peer Community In (PCI) Archaeology handling recommender for their rigorous and constructive evaluations. In this Round #3 PCI Reformation revision, we consolidated every structural, theoretical, mathematical, epistemic, and editorial improvement into a reproducible, tightly scoped manuscript (**4,974 lexical words / 4,955 whitespace words excluding references**, strictly within the 5,000-word limit; **150-word Abstract**; **27 verified references with DOIs/URLs**) accompanied by a machine-readable Zenodo archive (**Supplementary File S1**, `https://doi.org/[INSERT ZENODO DOI]`).

---

## 1. Three-Column Section-Numbering Crosswalk (`R1 Submitted → R2 → R3 PCI Reformation`)

Because the original submitted manuscript (`R1`) had an unnumbered *Introduction*, a duplicated *Chapter 4* in place of *Chapter 5*, and no standalone *Materials and Methods* section, inserting top-level **Section 3 (*3. Materials and Methods*)** in `R3` (Approved Option A) shifts downstream numbered sections by `+1` relative to `R2` (`+2` relative to Reviewer #1's numbering of original Sections 7 and 8). The crosswalk below maps every section unambiguously across all three versions:

| R1 (Original Submitted) | R2 (Interim Revision) | R3 (Current PCI Reformation) | Summary of Structural Evolution |
|---|---|---|---|
| Title & Abstract | Title & Abstract | **Title & Abstract (`[P001]`, `[P007]`)** | Retitled to reflect ACUX-based adaptive recommendations and UX evaluation; Abstract tightened to 150 words with strict pre-empirical framing |
| *Introduction* (unnumbered) | `1. Introduction` | **`1. Introduction`** | Narrowed historical gap claim with primary heritage-recommender citations; updated roadmap (`Secs. 2–10`) |
| `2. Research Context and Rationale` | `2. Research Context and Rationale` | **`2. Research Context and Rationale`** | Replaced `Dabbish et al. (2011)` workplace self-interruption citation with domain-native museum fatigue (`Bitgood 2009`) and mobile ESM burden (`van Berkel, Ferreira and Kostakos 2017`) |
| `2.1 Theoretical Contribution and Scope` | `2.1 Theoretical Contribution and Scope` | **`2.1 Theoretical Contribution and Scope`** | Expanded mixed-method speed-vs-granularity (`UEQ-S`), diary-burden, and optional `GEW` rationale |
| *(Not present as standalone section)* | *(Not present as standalone section)* | **`3. Materials and Methods`** *(New)* | Explicit pre-empirical design methodology, purposive literature synthesis scope, pilot-informed power-planning note, deterministic 6-POI math verification, Zenodo `S1` link, and manual-figures / assistive-AI disclosure |
| `3. Cultural User Experience (CUX)...` | `3. Cultural User Experience (CUX) and User-Profiling Foundations` | **`4. Cultural User Experience (CUX) and User-Profiling Foundations`** | Early authorship attributions for CUX, ACUX, and ACUX-R (`DISP_i` delta) |
| `4. User Personas and Context...` | `4. User Personas and Context in Intelligent Matching` | **`5. User Personas and Context in Intelligent Matching`** | Replaced generic 3-column `Table 1` with 6-column × 5-system **Comparative Recommender Table (`Table 1`)** contrasting `ACUX-R` (`Partial*`), `SMARTMUSEUM`, `Bartolini et al. (2016)`, and `Cicero` against `CCIM` |
| `5. [Duplicated Ch. 4 text; GEW missing]` | `5. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension` | **`6. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension`** | Duplicated text removed; restored full `GEW` appraisal-theory section (`Scherer 2005; Scherer et al. 2013`) strictly as an optional post-visit / `+24h` module |
| `6. ACUX Persona Profiling...` *(R1 Sec. 5/6)* | `6. ACUX Persona Profiling – Traditionalist Walk-Through` | **`7. ACUX Persona Profiling – Traditionalist Walk-Through`** | Multi-zone open-air archaeological park and site museum walk-through (`Figure 1`) |
| `7. Integrating UEQ-S and Micro-Diary...` *(R1 Sec. 6)* | `7. Integrating UEQ-S and Micro-Diary Evaluation` | **`8. Integrating UEQ-S and Micro-Diary Evaluation`** | Unmodified 8-item `UEQ-S` (`Table 2`) targeting the CCIM recommendation interface/guidance; strict pre-empirical framing of recall bias and ecological validity |
| **Sabiescu's `"Section 7"`** (*Proposed Framework...*) | `8. The CCIM Design-and-Evaluation Framework` | **`9. The CCIM Design-and-Evaluation Framework`** (`Stages 1–4`, `9.1`, `9.2`) | Deduplicated into one unified four-stage architecture mapped 1:1 to `Figure 2`, plus **`9.1` Formal Deterministic Rules 1–4 (`Eqs. 1–7`)** and **`9.2` Hypothetical Six-POI Worked Example** |
| **Sabiescu's `"Section 8"`** (*Applicability...*) | `9. Discussion, Limitations, and Conclusion` (`9.1–9.3`) | **`10. Discussion, Limitations, and Conclusion`** (`10.1–10.3`) | Unpacked into **`10.1` Operational Fit**, **`10.2` Ethical Governance, Privacy, and Fairness** (strict design-intent epistemic guardrails), and **`10.3` Limitations, Future Evaluation, and Conclusion** |
| COI & Funding | COI, Funding, Data Accessibility, GenAI | **PCI Mandatory End-Matter & `References` (27 entries)** | Added `Acknowledgements` (+ PCI badge placeholder), PCI verbatim `Conflict of interest disclosure`, `Funding`, `Data, scripts, code, and supplementary information availability` (Zenodo `S1`), and `Declaration of Generative AI Use` |

---

## 2. Point-by-Point Response to Reviewer #1 (Dr. Amalia G. Sabiescu)

### Critique R1.1 — Clarifying and Sustaining Contribution Positioning (and Removing `"No results are assumed; this is conceptual"`)
> **Reviewer #1:** *"My main comment concerns the need to clarify the paper's contribution and maintain that positioning consistently throughout. In Section 7 [R3 Sec. 9], the proposed framework is described as a conceptual framework, whereas Section 8 [R3 Sec. 10] begins by discussing evaluation frameworks, implicitly positioning CCIM as one... Is CCIM intended primarily as a conceptual framework, a methodological framework, a design framework, an evaluation framework, or a combination of these? ... Similarly, the statement 'No results are assumed; this is conceptual' is somewhat puzzling."*

**Response (Accepted):** We fully agree and unified the manuscript's title, terminology, and framing from the Abstract through the Conclusion:
- **Updated Title (`[P001]`):** Retitled to *Culturally Contextualized Intelligent Matching (CCIM): An ACUX-Based Framework for Adaptive Heritage Recommendations and User Experience Evaluation* so both halves of the contribution—adaptive recommendation design and staged UX evaluation—are explicit upfront.
- **Consistent Contribution Identity:** Across the **Abstract (`[P007]`)**, **Section 1 (`[P010]`, `[P012]`)**, **Section 2.1 (`[P019]`)**, **Section 3 (`[P109]`)**, **Section 9 (`[P050]`, `[P051]`)**, and **Section 10.3 (`[P095]`)**, CCIM is consistently defined as a **pre-empirical conceptual design-and-evaluation framework** extending the ACUX typology and ACUX-R recommender with dynamic socio-cultural matching rules and a three-stage longitudinal UX evaluation protocol (`pre-visit`, `post-visit`, `+24h`).
- **Removal of Puzzling Phrasing:** We deleted *"No results are assumed; this is conceptual"* and stated plainly in **Section 1 (`[P012]`)**, **Section 3 (`[P109]`)**, and **Section 10.3 (`[P094]`)** that this study is delimited to conceptual synthesis, deterministic rule specification, and evaluation-protocol design prior to software implementation and human-subject field trials.

---

### Critique R1.2 — Moderating Overstated Claims on Prior Literature, Grounding Fatigue in Heritage Research, and Adding Comparative Recommender Benchmarks
> **Reviewer #1:** *"In the first part, the rationale for the study is not always convincing, particularly in light of substantial advances in Cultural User Experience (CUX) research and cultural experience design. For example, the paper states that current approaches 'often prioritize functional optimization without adequately addressing the underlying cultural and emotional dimensions...' ... Similarly, the statement that 'personalization in cultural heritage is often restricted to demographic or behavioral filtering, neglecting the role of socio-cultural and experiential dimensions' appears somewhat overstated..."*

**Response (Accepted):** We removed every broad generalization suggesting prior literature ignores or neglects culture or emotion, grounded every historical rationale statement in peer-reviewed heritage-recommender surveys, replaced out-of-domain workplace interruption citations, and added a five-system Comparative Recommender Table:
1. **Narrowed, Cited Rationale Statements:**
   - **Section 1 (`[P010]`):** Explicitly acknowledges CUX and context-aware recommender advances (`Konstantakis and Caridakis 2020; Casillo et al. 2023`) while narrowing the historical engineering gap to spatial routing, proximity, and content-delivery parameters in earlier heritage guides (`Ardissono, Kuflik and Petrelli 2012`).
   - **Section 2 (`[P014]`) & Section 2.1 (`[P019]`):** Frames CCIM as targeting heritage deployments where location- and content-based recommenders decouple situational filtering from structured socio-cultural profiling and post-visit UX evaluation, or where reliance on static visitor stereotypes, content similarity, or sparse behavioral logs exacerbates first-time visitor cold start (`Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019; Casillo et al. 2023`).
2. **Domain-Native Museum Fatigue & Mobile ESM Rationale:** In **Section 2 (`[P017]`)** and **References**, we removed `Dabbish, Mark and González (2011)` (workplace self-interruption) completely and grounded attentional limits directly in museum-fatigue scholarship (`Bitgood 2009`) paired with mobile experience-sampling burden reviews (`van Berkel, Ferreira and Kostakos 2017`).
3. **Five-System Comparative Recommender Table (`Section 5`, `[P116]`, `Table 1`, `[P120]`):** Replaced the generic two-column placeholder table with a 6-column comparative matrix benchmarking **ACUX-R** (`Konstantakis et al. 2022b`), **SMARTMUSEUM** (`Ruotsalo et al. 2013`), **Multimedia Visiting Path RS** (`Bartolini et al. 2016`), and **Cicero** (`Sansonetti et al. 2019`) against **CCIM** across visitor profiling, situational context filters, persona refinement (entering `ACUX-R` accurately as `Partial*` with mandatory footnote `[P120]` crediting its manual slider Adjustment Stage), route budget and diversity, and longitudinal UX evaluation.

---

### Critique R1.3 — Explicit Early Authorship Attribution of Prior Models, Typologies, and Instruments
> **Reviewer #1:** *"It would therefore be important to acknowledge from the outset the substantial body of work on which the present study builds and to position the paper more explicitly as an extension or refinement of that literature. Relatedly, the paper should always refer authorship of the specific models, typologies, and frameworks on which it builds by citing the relevant authors early in the manuscript."*

**Response (Accepted):** Every foundational model, typology, recommender, and psychometric instrument is now explicitly attributed to its authors upon first mention in **Sections 1–3** and sustained throughout **Sections 4–10** with 100% reciprocal 1:1 citation-to-reference parity across all **27 alphabetical references**:
- **CUX, ACUX Typology, and ACUX-R Recommender:** `Konstantakis and Caridakis (2020)`, `Konstantakis et al. (2022a, 2022b)`, and `Konstantakis (2023)` are cited from **Section 1 (`[P010]`)** onward, with **Section 4 (`[P025]`)** and **Section 5 (`Table 1`, `[P120]`)** explicitly specifying ACUX-R's 40-icon initialization, manual slider adjustment, and proportional allocation rule (`DISP_i = ROUNDUP(SCORE_i/100 × p_i, 0)`) to delineate CCIM's exact architectural delta.
- **Cultural Tourism Typology:** `McKercher and du Cros (2003)` is cited precisely for cultural centrality and depth of engagement (**Sections 2.1, 3, 4, 5**).
- **Evaluation Instruments & Standards:** `Schrepp, Hinderks and Thomaschewski (2017)` for the unmodified 8-item `UEQ-S` (**Sections 1–3, 8–9**, and **`Table 2` caption `[P048]`**), `Bolger, Davis and Rafaeli (2003)` and `van Berkel, Ferreira and Kostakos (2017)` for reflective diary and mobile experience-sampling design (**Sections 1–3, 8–9**), `Scherer (2005)` and `Scherer et al. (2013)` for appraisal theory and the optional 20-family `GEW` (**Sections 1–3, 6, 9**), and `W3C (2024)` for `WCAG 2.2 Level AA` (**Section 10.2**).

---

### Critique R1.4 — Removing Ungrounded Quantitative Percentage Projections (`15%`, `20%`)
> **Reviewer #1:** *"In the same section, the authors propose hypotheses such as: 'Persona-refined recommendations increase UEQ-S scores by 15%; diaries reveal 20% more nuances than surveys alone.' The basis for these projected values is unclear. Why were these specific figures selected, and are such quantitative estimates necessary at this stage of framework development?"*

**Response (Accepted):** We removed all arbitrary percentage projections (`15%`, `20%`, `15–30%`) across the entire manuscript. In **Section 9, Stage 4 (`[P055]`)**, we replaced them with two directional, falsifiable **Research Propositions**:
- **`(P1)`** Context-filtered, CCIM-refined routes yield higher post-visit and +24-hour UEQ-S pragmatic and hedonic interface scores than a non-persona static-route baseline.
- **`(P2)`** Three-stage micro-diary and UEQ-S triangulation surfaces interpretive and affective shifts missed by numerical scale ratings alone.

In **Section 3 (`[P109]`)** and **Section 10.3 (`[P101]`)**, we specify that target sample sizes for future controlled or crossover trials will be determined through **pilot-informed power planning** based on observed UEQ-S variance and `+24h` retention rather than assumed percentage gains.

---

### Critique R1.5 — Unpacking the Core Framework Section (Sabiescu's `"Section 7"` → R3 `Section 9`) and Illustrative Applications
> **Reviewer #1:** *"Given the intended contribution of the paper, Section 7 [R3 Sec. 9] also feels very brief. In particular, the final bullet point preceding Figure 2, which appears to refer to illustrative case studies or applications, is treated very cursorily and would benefit from much fuller development. Additional detail and exemplification would help readers better understand how the proposed framework would operate in practice."*

**Response (Accepted):** We substantially expanded and formalized the core framework across **Section 3**, **Section 7**, **Section 9 (`Stages 1–4`, `9.1`, `9.2`)**, and **Zenodo Supplementary File S1**:
1. **Top-Level `Section 3 (Materials and Methods)` (`[P108]`–`[P110]`):** Documents the pre-empirical synthesis scope, instrument selection rationale, deterministic rule verification methodology, and Zenodo archive.
2. **Unified Four-Stage Architecture Mapped 1:1 to `Figure 2` (`Section 9`, `[P051]`–`[P055]`, `[P057]`):** Eliminated dual list repetition and organized operation into **Stage 1** (*Pre-Visit Profiling and Baseline Capture*), **Stage 2** (*Context-Filtered Matching and Multi-Stop Route Construction*), **Stage 3** (*Post-Visit and +24-Hour Staged UX Evaluation*), and **Stage 4** (*Bounded Profile Refinement and Planned Empirical Validation*). Stage 4 (`[P055]`) unpacks the former cursory bullet into explicit methodological positioning relative to the progressive web-app `UEQ–IPA` study (`N = 239`) by `Othman et al. (2024)` and the three museum mixed-reality intangible-heritage installations by `Vosinakis and Koutsabasis (2025)`, complementing the open-air archaeological park walk-through in **Section 7 (`[P040]`–`[P043]`, `Figure 1`)**.
3. **Formal Deterministic Rules 1–4 (`Section 9.1`, `[P121]`–`[P125]`, `Eqs. 1–7`):** Specifies shifted 5-point Likert normalization and `1/8 = 0.125` cold-start fallback (`Eq. 1`); **Rule 1** pragmatic-cultural usability separation gate (*PQ* < `0.0` → *Δw_k*^prop^ = `0`) and diary + optional GEW signed-intensity mapping capped in `[−0.10, +0.10]` (`Eq. 2`, noting `α = 0.10` and equal weighting as conceptual defaults awaiting empirical calibration); **Rule 2** unit clamping, re-normalization, `1/8` manual all-zero slider protection, and formal stability proof (*Z* ≥ `1.0 − 8(0.10) = 0.20 > 0`, `Eqs. 3–4`); **Rule 3** inviolable Tier-0 vs. ordered Tier-1 filter relaxation (`Crowding → Weather/Shelter → Leg walking distance`), `S(j)` inner-product ranking (`Eq. 5`), and Slot 3 diversity-floor promotion; and **Rule 4** closed-loop cumulative multi-stop route budgeting via sequential greedy packing (`Eqs. 6–7`).
4. **Explicitly Hypothetical Six-POI Archaeological Park Worked Example (`Section 9.2`, `[P126]`–`[P128]` & `Supplementary File S1`):** Walks step-by-step through six curated POIs (`P1`–`P6`) under *T_max* = `90 min`, showing Tier-0/Tier-1 exclusions (`P5`, `P6`), Slot 3 diversity promotion (`P4` *Epigraphic Gallery* `0.550` promoted ahead of `P3` `0.565`), greedy closed-loop packing (`E → P1 → P2 → P4 → E`, `89 ≤ 90 min`; `P3` at `116 > 90 min` skipped), and a user-confirmed post-visit feedback cycle (*PQ* = `+1.75`, *Z* = `1.04`, re-normalized *w*^(1)^ summing to `1.0000`) lifting next-cycle `P4` from `0.5500` to `0.5865` above `P3` at `0.5404`.

---

### Critique R1.6 — Revising the Discussion/Conclusion Style (Sabiescu's `"Section 8"` → R3 `Section 10`) and AI-Assisted Editing Transparency
> **Reviewer #1:** *"Section 8 [R3 Sec. 10] requires more substantial revision. A large number of claims are introduced but not sufficiently unpacked or substantiated. At times, the discussion reads as though generative AI may have been overused in drafting this section, resulting in a compressed and list-like style of argumentation."*

**Response (Accepted):** We thoroughly rewrote **Section 10** and audited prose register across the entire manuscript (verified programmatically via `scripts/audit_manuscript_r3.py`):
- **Substantiated Three-Part Discussion (`Sections 10.1–10.3`):** Unpacked the former compressed single-paragraph summary into focused academic subsections covering **10.1 Deployment Contexts and Archaeological Operational Fit** (`[P059]`, grounded in cognitive-processing findings from `Raptis, Fidas and Avouris 2018` and offline-first archaeological park constraints), **10.2 Ethical Governance, Privacy, and Fairness** (`[P093]`, `[P099]`), and **10.3 Limitations, Future Evaluation, and Conclusion** (`[P094]`, `[P101]`, `[P095]`).
- **Full-Manuscript Prose Cleanup (`R2 → R3` Verified Reductions):** Eliminated body-prose em-dashes (`30 → 0`), trailing `-ing` participial clauses (`19 → 0`), filler rule-of-three triads (`6 → 0`), and AI-register copula avoidance / stock vocabulary (`20 → 0`, removing *"serves as"*, *"functions as"*, *"multifaceted"*, *"substantive"*, *"resonance"*, *"scaffolding"*, *"blueprint"*, *"cultivate"*, and *"Realizing its value now depends on..."*), while reducing mean sentence length from `27.7` to `24.7` words.
- **Transparent AI Disclosure:** Added explicit disclosures in **Section 3 (`[P110]`)** and the end-matter **`Declaration of Generative AI Use` (`[P105]`)** confirming that assistive AI tools were used strictly for author-directed language editing and consistency checks, that zero empirical data or figures (`Figures 1–2`) were generated by AI, and that the authors verified and take full responsibility for every claim, citation, and equation.

---

### Critique R1.7 — Removing Unsupported `"Ecological Validity"` and Anti-Bias Efficacy Overclaims
> **Reviewer #1:** *"More generally, I would encourage the authors to moderate some of the stronger claims. For example, the paper argues that the integration of the User Experience Questionnaire–Short (UEQ-S) and micro-diary methodologies 'enhances the ecological validity of user experience research.' ... What exactly is meant by 'ecological validity' in this context, and on what basis is this claim made? ... This leap needs to be more carefully justified and grounded in relevant literature."*

**Response (Accepted):** We removed all positive claims that CCIM *"enhances ecological validity"*, engages *"ecological design"*, *"attenuates recall bias"*, or *"counters filter bubbles / reduces disadvantage"*, enforcing strict pre-empirical epistemic boundaries across the manuscript:
- **Ecological Validity & Recall Bias Defined as Untested (`Abstract [P007]`, `Section 1 [P011]`, `Section 8 [P046]`, `Section 10.3 [P094]`):** Replaced *"active in-situ prompting"* with *"paced mobile prompting"*, stated explicitly that zero prompts occur mid-visit and that `+24h` entries remain retrospective, and defined **ecological validity** (how closely protocol participation reflects unconstrained visitor behavior) and **recall-bias reduction** relative to single post-hoc surveys as open empirical questions awaiting live field trials.
- **Design-Intent Framing for Fairness Mechanisms (`Section 9 [P053]`, `Section 10.2 [P099]`):** Reframed the uniform `1/8` cold-start fallback and top-3 diversity floor strictly as deterministic design rules *intended* to prevent single-persona lock-in on initial routes, explicitly noting in **`[P099]`** that whether these rules measurably mitigate filter-bubble exposure or representational bias for underrepresented visitors remains an empirical question for future audits.

---

## 3. Point-by-Point Response to Reviewer #2 (Anonymous Reviewer)

### Critique R2.1 — Resolving Structural Duplication of Chapter 4 and Restoring Missing Chapter 5 (`GEW`)
> **Reviewer #2:** *"However, its assessment is currently hindered by a structural issue: Chapter 5, devoted to emotion modeling (The Geneva Emotion Wheel), appears to be missing, while Chapter 4 is duplicated. This prevents a comprehensive understanding of the framework. I would therefore encourage the authors to verify and correct the manuscript's structure."* *(Also noted under Materials and methods rubric.)*

**Response (Accepted):** We removed the duplicated Chapter 4 body text completely and restored the dedicated emotion-modeling section—now **Section 6 (*6. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension*, `[P034]`–`[P036]`)** following insertion of **Section 3 (*3. Materials and Methods*)**:
- Grounded in appraisal theory (`Scherer 2005; Scherer et al. 2013`), **Section 6** specifies the standard 20-family GEW across valence and control/power axes with five radial intensity rings plus `'None'` and `'Other'` options, clarifying selective family marking (rather than 20 separate mandatory ratings).
- Across the **Abstract (`[P007]`)**, **Section 1 (`[P011]`)**, **Section 2.1 (`[P020]`)**, **Section 3 (`[P109]`)**, **Section 6 (`[P035]`–`[P036]`)**, **Section 9 (`Stage 3 [P054]`, `Rule 1 [P122]`, `Figure 2 [P057]`)**, and **Supplementary File S1**, GEW is synchronized strictly as an **optional post-visit and `+24h` module** (never administered pre-visit or mid-visit, with no unvalidated simplified mobile layouts).
- Added top-level **Section 3 (*3. Materials and Methods*)**, **Section 9.1 (`Eqs. 1–7`)**, **Section 9.2 (6-POI worked trace)**, and the Zenodo **Supplementary File S1** archive (`https://doi.org/[INSERT ZENODO DOI]`) so the entire conceptual specification is independently replicable.

---

### Critique R2.2 — Expanding `Section 2.1` Rationale for Selecting `UEQ-S` and Micro-Diary Instruments
> **Reviewer #2:** *"I would also suggest expanding Section 2.1 to provide a clearer theoretical rationale for the selection of the methodological instruments, particularly the UEQ-S and micro-diary studies. A more explicit discussion of their strengths, limitations, and contribution to the conceptualization and operationalization of CCIM would strengthen the theoretical and methodological positioning of the paper."*

**Response (Accepted):** We expanded the theoretical and operational rationale across **Section 2 (`[P015]`, `[P017]`)**, **Section 2.1 (`[P020]`)**, **Section 3 (`[P109]`)**, and **Section 8 (`[P045]`–`[P046]`, `Table 2`)**:
- **Speed-versus-Granularity Trade-Off (`UEQ-S`):** Explains why the 8-item `UEQ-S` (`Schrepp, Hinderks and Thomaschewski 2017`) is selected over the 26-item `UEQ` to counter museum fatigue (`Bitgood 2009`), explicitly acknowledging the loss of six diagnostic sub-scales in exchange for rapid pragmatic and hedonic screening at exit and `+24h`.
- **Target Construct Clarity & Pragmatic-Cultural Separation Gate:** Clarifies in **Section 8 (`[P045]`, `Table 2` caption `[P048]`)** and **Section 9 (`Stage 3 [P054]`, `Rule 1 [P122]`)** that `UEQ-S` evaluates the **CCIM mobile recommendation interface and delivered interpretive guidance** (not the physical heritage site alone), and formalizes `Rule 1` (`Eq. 2`) so low pragmatic usability (*PQ* < `0.0`) triggers UI/routing simplification without distorting cultural persona weights.
- **Micro-Diary Burden vs. Contextual Nuance:** Details how three-point reflective micro-diaries (`Bolger, Davis and Rafaeli 2003`) adapt mobile ESM guidelines under capped notifications (`van Berkel, Ferreira and Kostakos 2017`), while candidly noting their retrospective `+24h` boundary and untested recall-bias / ecological-validity properties.

---

### Critique R2.3 — Deeper Examination of Visitor Privacy, Profiling Biases, and Real-World Limitations
> **Reviewer #2:** *"Furthermore, the Discussion and Conclusions could address more thoroughly the implications and open questions associated with the proposed framework, particularly regarding visitor privacy and potential biases arising from profiling, personalization, and intelligent matching. A deeper examination of these issues would help clarify the ethical implications and practical limitations of implementing CCIM in real-world cultural heritage contexts."* *(Also noted under Discussion rubric.)*

**Response (Accepted):** We dedicated **Sections 10.1, 10.2, and 10.3** (complemented by **Supplementary File S1.4**) to operational, ethical, privacy, bias, and methodological limitations:
- **GDPR Data Governance & Special-Category Protections (`Section 10.2 [P093]`):** Distinguishes pseudonymous longitudinal linkage (`study_id` separated from encrypted contact tokens during `+24h` follow-up) from post-linkage anonymization; specifies retention limits, withdrawal controls, non-personalized site-guide access for declining visitors, and **GDPR Article 9** granular opt-in consent and human de-identification for *Religious Seeker* (`ACUX-2`) ratings and free-text micro-diaries.
- **Representational Bias, Profile Narrowing & Accessibility (`Section 10.2 [P099]`):** Specifies ACUX personas as provisional, visitor-editable profiles with slider reset controls, pairs uniform `1/8` cold-start fallback with the Slot 3 diversity floor as design-intent safeguards (explicitly reserving empirical filter-bubble and bias outcomes for future audits), requires local cultural partner review of optional GEW emotion labels, and targets **WCAG 2.2 Level AA** (`W3C 2024`) plus offline caching (`Section 10.1 [P059]`).
- **Pre-Empirical, Cross-Cultural, Attrition & Minors Limitations (`Section 10.3 [P094]`):** Highlights the absence of human-subject trial data, cross-cultural equivalence constraints (noting that official University of Geneva GEW documentation currently lists full validated packages with instructions only in English, French, and German, with **no validated Greek version yet available**, necessitating forward–backward translation and psychometric validation before Greek trials), voluntary smartphone self-selection and `+24h` dropout bias, and **GDPR Article 8** parental-consent requirements for minors.

---

### Critique R2.4 — Linguistic, Editorial, Typographical, and Structural Revision
> **Reviewer #2:** *"Finally, I recommend a linguistic and editorial revision to correct minor typographical errors and improve the overall clarity of the manuscript."*

**Response (Accepted):** We completed an end-to-end linguistic, typographic, bibliographic, and OOXML audit across the entire submission package:
- Standardized US English across all headings, prose, and tables (preserving British spellings such as *harmonisation* and *behaviour* strictly inside verbatim published Reference titles); removed all struck-through/highlighted runs, auto-numbering defects (`"1. 1. Introduction"`), caption font mismatches, and duplicate/telegraphic phrasing.
- Verified all **23 section/end-matter headings `< 75` characters**, **100% reciprocal 1:1 citation-to-reference parity** across **105 citation instances** and **27 alphabetical references with DOIs/URLs**, crisp 300-DPI monochrome **Figures 1–2** with gender-neutral, non-overclaiming labels, and full PCI end-matter compliance (`Acknowledgements`, `Conflict of interest disclosure`, `Funding`, `Data, scripts, code, and supplementary information availability`, and `Declaration of Generative AI Use`).

---

> **[VERIFY AGAINST DOWNLOADED PCI REVIEW]**  
> *Author Pre-Submission Check:* Before uploading the revised package to PCI Archaeology, compare this response letter against the official downloaded PCI Archaeology Recommender decision letter (and any handling recommender cover notes not included in `inputs/reviewer_comments.md`) to confirm that any recommender-specific administrative or formatting directives are addressed explicitly above, and replace `https://doi.org/[INSERT ZENODO DOI]` once the Zenodo `Supplementary File S1` deposit is minted.
