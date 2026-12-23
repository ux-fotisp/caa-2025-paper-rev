# **JCAA Revision Round \#1 — Finalized Agentic Execution Spec for Antigravity Neon (Tier 2, Chunked)**

*Operational Engineering & Revision Specification for Google Antigravity (Model Neon — High) \+ Gemini External Audit Gate*

**Manuscript:** *Culturally Contextualized Intelligent Matching: User Profiling Analysis and Model Development based on ACUX typology for Matching Personas and Evaluation of User Experience*  
**Authors:** Fotios Pastrakis, Markos Konstantakis, George Caridakis (Department of Cultural Technology and Communication, University of the Aegean, 81100 Mytilene, Greece)  
**Target Venue:** *Journal of Computer Applications in Archaeology (JCAA)* (Ubiquity Press)  
**Execution Posture:** **Tier 2 \+ Author-Locked 60%-Target Calibration (LOCKED FOR CHUNK 0\)** — 7 Full Accepts (`R2.1`, `R1.1`, `R1.3`, `R1.4`, `R2.4`, `R1.7`, `R2.3`) \+ 5 Author-Approved Minimal-Touch / Rebuttal Locks (`R1.2`, `R1.5`, `R1.8` ecological-validity removal & primarily conceptual framing, `R2.2`, `R1.6`). Enforces all Tier 1 rigor/sync guardrails (`PC-01`, `PC-02`, `PC-05`, `PC-06`, `PC-08`, `PC-12`, `PC-14`, `PC-15`), Tier 2 calibrations (`PC-09`–`PC-13`, `PC-16`), and Tier 3 lean defaults (`PC-03` delete `#8`, `PC-04` staged freeze, `PC-07` retain \#23).  
Authority Notice: Supersedes bibliography\_todo\_report.md and pre-Batch 22 drafts. All 30 original citations plus recovered Chapter 5 have been externally audited.

# **1\. Agent Operating Rules & Hard Boundaries**

Google Antigravity (Model Neon — High) acts as BOTH Repo Orchestrator and Revision Writer and MUST execute this revision strictly one chunk at a time (Chunks 0 through 6b). Do NOT generate the full manuscript, multiple batches, or the Response-to-Reviewers letter in a single turn. For Chunks 1–5, write the surgical diff to working/batch\_N.diff, run scripts/apply\_diffs.py \--dry-run and scripts/lint\_manuscript.py, report the exact dry-run status and word-count delta, and STOP BEFORE \--apply or git commit so Fotis (with Gemini Chat external audit) can approve first.

## **1.1 Hard Constraints (Verify on Every Chunk)**

* **Word Ceiling:** Revised manuscript MUST stay strictly `<= 5,000` total words (body \+ tables \+ captions \+ in-text citations \+ reference list). Safe landing target: **4,500–4,850 MS Word words** (leaves buffer for Python-vs-MS-Word tokenizer drift on DOIs, URLs, hyphens, and en-dashes — `PC-01`).  
* **Abstract Cap:** `<= 300` words (baseline: \~201 words).  
* **Heading Cap:** Every section/subsection heading strictly `< 75` characters. Use these pre-verified headings:  
  * `1. Introduction` (15 chars; fixes unnumbered heading)  
  * `2. Research Context and Rationale` (33 chars)  
  * `2.1 Theoretical Contribution and Scope` (38 chars)  
  * `3. Cultural User Experience (CUX) and User-Profiling Foundations` (64 chars)  
  * `4. User Personas and Context in Intelligent Matching` (52 chars; shortened from 114 chars)  
  * `5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens` (68 chars)  
  * `6. ACUX Persona Profiling – Traditionalist Walk-Through` (55 chars)  
  * `7. Integrating UEQ-S and Micro-Diary Evaluation` (47 chars; shortened from 96 chars)  
  * `8. Proposed CCIM Evaluation Framework` (37 chars; shortened from 85 chars)  
  * `9. Discussion, Limitations, and Conclusion` (42 chars; shortened from 103 chars)  
* **Reviewer \#1 Section-Number Offset (`-1`):** Reviewer \#1's `"Section 7"` maps to **Manuscript Section 8** (Proposed Framework). Reviewer \#1's `"Section 8"` maps to **Manuscript Section 9** (Discussion, Limitations, and Conclusion). Note this offset politely in Chunk 6b (Response-to-Reviewers letter).  
* **Single Contribution Positioning (`R1.1` \+ `R1.8` Author Lock):** Sustain one consistent positioning across Abstract, Sec. 1, Sec. 2.1, Sec. 8, and Sec. 9: **"primarily a conceptual framework paired with a proposed low-burden methodological protocol for future empirical application"** (short running form: *"primarily conceptual framework with a proposed methodological protocol"*).  
* **Ecological Validity Prohibition (`R1.8` Author Lock):** Do **NOT** use or claim `"ecological validity"` anywhere in the manuscript (Abstract, Sec. 1, Sec. 2, Sec. 2.1, Sec. 7, Sec. 9). Replace with neutral in-situ phrasing (*"temporally situated visitor feedback"*, *"reduced retrospection bias"*) and leave an explicit open space noting that real-world/ecological validity remains to be established when CCIM is empirically applied.  
* **UEQ-S & GEW Figure 2 Timing Lock (Consistency Gate):** Align Abstract, Sec. 8 para 1, and Sec. 8 Step 2 strictly to Figure 2: **Pre-Visit** \= ACUX Likert \+ Micro-Diary ONLY (NO Pre-Visit UEQ-S); **Post-Visit & \+24h** \= UEQ-S \+ Micro-Diary \+ optional standard 20-family GEW.  
* **No Overclaiming / No Fabrication:** Treat CCIM strictly as a pre-empirical conceptual and methodological protocol. Do NOT present conceptual claims, offline clustering, or hypotheses as empirical user-trial outcomes. Do NOT invent sample sizes, citations, DOIs, or quotes. Do NOT quote paywalled unverified sample sizes (`#1`, `#7` EEG N, `#12` TripAdvisor N, `#15`, `#18`, `#19` Exp. 1/3, `#21` reviewed-study count, `#23` total dataset N).  
* **ACUX Persona Integrity:** Keep all 8 persona names verbatim: Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, Leisure Seeker.  
* **Citation Style (`PC-05`):** Format ALL in-text citations and reference entries uniformly in **JCAA / Ubiquity Press Harvard house style** (do NOT leave APA 7 formatting or mixed Harvard/APA styles).  
* **Diff Syntax Safety:** Because the opening delimiter of `scripts/apply_diffs.py` was not included in the external audit handoff, inspect `scripts/apply_diffs.py` directly in **Chunk 0** before emitting any edit blocks. Match its exact opening/closing delimiters, `<!-- DELETE -->`, `>>>>> REVISED`, `<<<<<<< INSERT AFTER [P###]`, and table-edit rules verbatim.  
* **Git Guardrail:** Do NOT push directly to `main`. All applied diffs run on a dedicated revision branch (e.g., `revision-r1`).

# **2\. Context & Enclosure Rules (Token-Safe Reads)**

| Repo File / Path | Workspace Status | When Antigravity Reads It | Purpose |
| :---- | :---- | :---- | :---- |
| `working/revision_spec.md` *(exported from this Google Doc)* | `ACTIVE — Single Source of Truth` | `Every chunk (compact authority)` | `Contains all locked Tier 2 + 60%-target rules, 18-entry JCAA Harvard roster, 3-para Ch. 5 draft, and chunk targets` |
| `working/manuscript_mirror.md` | `ACTIVE — Target Manuscript` | `ONLY the target [P###] range per chunk` | `Avoids blowing input tokens on unrelated sections` |
| `scripts/apply_diffs.py`, `scripts/lint_manuscript.py`, `scripts/export_revised_docx.py` | `ACTIVE — Deterministic Tooling` | `Chunk 0 (syntax/baseline) & post-chunk dry-run/lint/export` | `Locks exact diff delimiters, word-count parity (ENG-01), and tracked .docx export` |
| `reviewer_comments.md` | `ACTIVE — Verbatim Feedback` | `Chunk 6b only (+ spot-check R1.2/R1.5/R1.6/R1.7)` | `Verbatim quotes for the point-by-point Response-to-Reviewers letter` |
| `docs_archive/OBSOLETE_bibliography_todo_report.md` *(archived from root during house cleaning)* | `EXCLUDED — BLACKLISTED` | `Never` | `Obsolete; holds stale Casillo 2021a/b and Konstantakis 2022a/b assumptions (PC-02)` |
| `docs_archive/citation_verification_base.md` *(optional archive export)* | `ARCHIVE ONLY — Do Not Digest` | `Only if Fotis explicitly overrides a Lean cut` | `Prevents token bloat and stale pre-Batch 22 placeholder confusion (PC-04, PC-16)` |
| `docs_archive/premise_checks_manual_checklist.md` *(optional archive export)* | `ARCHIVE ONLY — Human Sign-Off` | `Never during drafting` | `Active PC-01–PC-15 rules and MAN-01–MAN-04 items are already embedded in working/revision_spec.md` |
| `docs_archive/schrepp_etal2017-benchmark_ueq.pdf` *(optional archive)* | `EXCLUDED — Do Not Digest` | `Only if overriding #8 Option B -> A` | `Saves context tokens; #8 is dropped under Tier 3 lean default (PC-03)` |

# **3\. Word-Budget Arithmetic (Re-Grounded Estimate)**

| Stage / Chunk | Estimated Net Delta | Running Projected Total | Note |
| :---- | :---- | :---- | :---- |
| `Baseline (original_submitted.docx)` | `0w` | `~4,709w` | `Raw word count reported from manuscript_mirror.md` |
| `Chunk 1 (Front Matter, Sec. 1, Sec. 2/2.1)` | `+70 to +100w` | `~4,779–4,809w` | `R1.2 brief ack, R1.3 cites, R1.8 remove eco-validity, lean R2.2 (~40–50w)` |
| `Chunk 2 (Sec. 3, Sec. 4, Restored Sec. 5)` | `−170 to −210w` | `~4,569–4,639w` | `Sec. 5 swap alone is −131w (−356w dup + ~225w verified 3-para draft) + Sec. 3–4 light trims` |
| `Chunk 3 (Sec. 6, Sec. 7, Tables 1–2)` | `−40 to −80w` | `~4,489–4,599w` | `Citation prunes, R1.8 eco-validity removal, typo fixes, light redundancy trims` |
| `Chunk 4 (Sec. 8 + Fig. 2 caption)` | `+40 to +70w` | `~4,529–4,669w` | `R1.4 framing, Fig. 2 UEQ-S/GEW sync, R1.5 illustrative +15%/+20%, lean R1.6 (~40–50w)` |
| `Chunk 5 (Sec. 9 prose + COI)` | `+50 to +100w` | `~4,579–4,769w` | `4 cohesive paragraphs (R1.7, R2.3), delete phantom Serafin & 15–30% / retention drift` |
| `Chunk 5 (References: 28 raw -> 18 locked)` | `−150 to −210w` | `~4,369–4,619w` | `Replaces 28 raw entries (~−10 net entries) after upgraded metadata` |

*Note:* These figures are estimates prior to Antigravity's `ENG-01` Python-vs-MS-Word tokenizer check. Because the lean 18-reference roster likely leaves \~230–500 words of margin under the 5,000-word cap, Antigravity (Model Neon — High) does not need to aggressively strip substantive prose in Sections 3, 4, 6, or 7—trim only clear repetition. If the post-Chunk-5 MS Word count sits `<= 4,800` words, the author may optionally unlock one or two Tier 3 additions (e.g., Scopus-verified Hinderks et al. 2018 WEBIST UEQ-S benchmark, \~+35w; or `Konstantakis et al. 2018a` CURE architecture, \~+35w).

# **4\. Tier 2 Active Premise-Check Guardrails (Enforce During Drafting)**

* **PC-01 (Tokenizer Safety):** Track cumulative word delta after every chunk using Antigravity's `apply_diffs.py --dry-run`. Do not assume Python equals MS Word.  
* **PC-02 (No Stale `2021a/b`):** `Casillo et al.` (JAIHC survey) is **`2023`**, NOT `2021`. Never emit `Casillo et al. 2021a/b`.  
* **PC-03 / PC-07 (UEQ-S Suffix Lock):** `#8 Schrepp et al. (2017a)` is deleted under the lean default, so `#23 Schrepp, Hinderks and Thomaschewski (2017)` stays **unsuffixed `2017`** everywhere (including Table 2 caption). Note: *IJIMAI* Scopus Q2 / SCIE indexing is verified; proceed without flagging.  
* **PC-05 (Single Style):** Use JCAA / Ubiquity Press Harvard style consistently (no APA `&` inside references if JCAA uses `and`, no mixed month dates, uniform DOI URL format `https://doi.org/...`).  
* **PC-06 (Self-Citation Precision):** `Konstantakis et al. (2022)` \= 5 authors (*Digital*, ACUX); `Konstantakis (2023)` \= **single author** (CHIGreece DC — fix all 9 `et al.` errors caused by the source PDF's header artifact). Do NOT cite `Konstantakis et al. (2018b)` REPEAT (deleted).  
* **PC-08 (Workplace-to-Museum Fallacy):** Replace `Mark (2023)` with `Dabbish, Mark and González (2011)` (ACM CHI '11). Frame workplace self-interruption strictly as a motivating analogy alongside situated visitor fatigue and mobile distraction—never claim a universal shrinking biological attention span.  
* **PC-09 (McKercher Pruning \+ Backfill):** Remove the 3 off-scope uses of `McKercher and du Cros (2003)` (Sec. 2.1 1st use, Sec. 3 para 3, Sec. 3 para 6\) and backfill narrowed claims using already-retained `#6 Casillo et al. (2023)`, `#12 Konstantakis et al. (2022)`, and `#13 Konstantakis (2023)`.  
* **PC-10 (ESM vs. Reflective Micro-Diary):** Anchor `van Berkel, Ferreira and Kostakos (2017)` (ACM CSUR) strictly to active mobile prompting, notification burden, and in-situ data collection (do NOT claim ecological validity — `R1.8` lock); never equate multi-ping daily ESM identically with CCIM's 3-point pre-/post-/+24h reflective micro-diary. Keep `Bolger, Davis and Rafaeli (2003)` for temporal diary dynamics and reduced retrospection bias.  
* **PC-11 (MR Case Study Equivalence):** Frame `Vosinakis and Koutsabasis (2025)` (Springer) strictly as an illustrative museum MR/ICH deployment context (three case studies) where CCIM's low-burden protocol could be embedded—never as an existing evaluation of CCIM's pipeline.  
* **PC-12 (Offline ACUX vs. CCIM Likert UI):** Soften Sec. 3 para 4 (`"empirically validated"`) to reflect `Konstantakis et al. (2022)`'s offline TripAdvisor recommender evaluation. Explicitly credit the interactive **Likert-scale self-identification UI** and dynamic feedback adaptation to **CCIM**.  
* **PC-13 (General Persona Theory vs. Heritage):** Restrict `Nielsen (2013)` to the Engaging Perspective empathy theory and `Salminen et al. (2022)` (`Article 543`, NOT `265`; soften `"indispensable/essential"`) to descriptive cross-domain persona use cases—neither tests heritage recommender systems.  
* **PC-14 (Asymmetric Soft Revision):** Keep Title, Abstract structure, and Sections 3, 4, 6, 7 minimally disrupted (surgical trims, citation fixes, typos only). Put real prose rewriting effort into the **4 hotspots**: Sec. 2/2.1, restored Sec. 5, Sec. 8 Step 4, and Sec. 9\.  
* **PC-15 (Cross-Section UEQ-S & GEW Sync with Figure 2):** Align Abstract, Sec. 2.1, restored Sec. 5, Sec. 8 Step 2, and Figure 2 caption together so Pre-Visit administers ACUX Likert \+ Micro-Diary ONLY (no Pre-Visit UEQ-S), while Post-Visit and \+24h administer UEQ-S \+ Micro-Diary \+ optional standard 20-family GEW (5 radial intensity levels \+ None/Other; delete contradictory 3-stage GEW claim and unvalidated `"Hate–Love 1–10"` attribution; flag any future mobile simplification for psychometric validation).

# **5\. Locked 18-Entry Citation Roster (JCAA Harvard Draft — Alphabetized)**

*(Keep `[MAN-01]`–`[MAN-04]` tags visible inside Chunk 5 until the author/Antigravity resolves those 4 publisher locators before final `.docx` export. Do NOT guess them.)*

1. Almeshari, M, Dowell, J and Nyhan, J (2019) Using personas to model museum visitors. In: *Adjunct Publication of the 27th Conference on User Modeling, Adaptation and Personalization (UMAP '19 Adjunct)*, pp. 401–405. ACM. https\://doi.org/10.1145/3314183.3323867 *(Re-anchor Sec. 3 para 2 to motivation & perceived success criteria; drop unverified engagement/satisfaction claim.)*  
2. An, J, Kwak, H, Jung, S, Salminen, J, Admad, M and Jansen, BJ (2018) Imaginary people representing real numbers: Generating personas from online social media data. *ACM Transactions on the Web*, 12(4): Article 27\. https\://doi.org/10.1145/3265986 *(Retain `Admad, M.` for DOI parity; do not attribute empathy.)*  
3. Bolger, N, Davis, A and Rafaeli, E (2003) Diary methods: Capturing life as it is lived. *Annual Review of Psychology*, 54: 579–616. https\://doi.org/10.1146/annurev.psych.54.101601.145030 *(Drop `(1)`; prune Sec. 7 para 3 & Sec. 9.)*  
4. Casillo, M, Colace, F, Conte, D, Lombardi, M, Santaniello, D and Valentino, C (2023) Context-aware recommender systems and cultural heritage: A survey. *Journal of Ambient Intelligence and Humanized Computing*, 14(`[MAN-01: confirm 4 vs 6]`): 3109–3127. https\://doi.org/10.1007/s12652-021-03438-9 *(Year \= 2023; decouple Sec. 4 para 4 from CCIM novelty claim.)*  
5. Dabbish, L, Mark, G and González, VM (2011) Why do I keep interrupting myself? Environment, habit and self-interruption. In: *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '11)*, pp. 3127–3130. ACM. https\://doi.org/10.1145/1978942.1979405 *(Replaces rejected `Mark 2023`; workplace analogy only.)*  
6. Konstantakis, M (2023) Augmented cultural user experience – ACUX. In: *CHIGREECE 2023: 2nd International Conference of the ACM Greek SIGCHI Chapter*, `[MAN-03: confirm Article 32]`, pp. 1–5. ACM. https\://doi.org/10.1145/3609987.3610017 *(Single author; fix 9x `et al.`; prune trailing Sec. 9 ethics stretch.)*  
7. Konstantakis, M, Christodoulou, Y, Alexandridis, G, Teneketzis, A and Caridakis, G (2022) ACUX typology: A harmonisation of cultural-visitor typologies for multi-profile classification. *Digital*, 2(3): 365–378. https\://doi.org/10.3390/digital2030020 *(Fix singular `Konstantakis, 2022`; swap into Sec. 3 para 4 & Sec. 4 para 2; offline TripAdvisor eval; delete Sec. 7 para 3.)*  
8. McKercher, B and du Cros, H (2003) Testing a cultural tourism typology. *International Journal of Tourism Research*, 5(1): 45–58. https\://doi.org/10.1002/jtr.417 *(Keep for static segmentation only; delete 3 off-scope uses.)*  
9. Nielsen, L (2013) *Personas – User focused design*. Springer. https\://doi.org/10.1007/978-1-4471-4084-9 *(Engaging Perspective empathy anchor in Sec. 4 para 1.)*  
10. Othman, MK, Norman Anuar, N, Barawi, MH, Yahya, ASA-H and Abdul Manaf, AA (2024) A comprehensive user experience analysis of cultural heritage progressive web app using a hybrid UEQ-IPA approach. *ACM Journal on Computing and Cultural Heritage*, 17(`[MAN-04: confirm 2 vs 3]`): 1–19. https\://doi.org/10.1145/3647998 *(Verified 5 authors; rewrite Sec. 8 Step 4 to hybrid UEQ–IPA, N \= 239.)*  
11. Raptis, GE, Fidas, C and Avouris, N (2018) Effects of mixed-reality on players' behaviour and immersion in a cultural tourism game: A cognitive processing perspective. *International Journal of Human-Computer Studies*, 114: 69–79. https\://doi.org/10.1016/j.ijhcs.2018.02.003 *(Fix `2019, Vol. 126` \-\> `2018, Vol. 114`; narrow Sec. 9 para 1 to adaptive MR cognitive differences; delete 2nd Sec. 9 cite.)*  
12. Royo-Vela, M and Garzón-Paredes, A (2023) Effects of heritage on destination image: Multi-method research based on an appraisal approach to emotional response in-situ. *Journal of Heritage Tourism*, 18(4): 531–555. https\://doi.org/10.1080/1743873X.2023.2178926 *(Flipped authors, moved G \-\> R; `[MAN-02: confirm surname hyphenation]`; narrow Sec. 6 para 3 to multi-stage in-situ emotional appraisal, survey N \= 657 \+ EEG without EEG N; delete Sec. 7 para 3.)*  
13. Salminen, J, Guan, KW, Jung, S-G and Jansen, BJ (2022) Use cases for design personas: A systematic review and new frontiers. In: *Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems (CHI '22)*, Article 543, pp. 1–21. ACM. https\://doi.org/10.1145/3491102.3517589 *(Fix `Article 265 -> 543`; soften `"indispensable/essential"`.)*  
14. Scherer, KR (2005) What are emotions? And how can they be measured? *Social Science Information*, 44(4): 695–729. https\://doi.org/10.1177/0539018405058216 *(CPM \+ original GEW design; participant load framed as CCIM trade-off.)*  
15. Scherer, KR, Shuman, V, Fontaine, JJR and Soriano, C (2013) The GRID meets the Wheel: Assessing emotional feeling via self-report. In: Fontaine, JJR, Scherer, KR and Soriano, C (eds.), *Components of emotional meaning: A sourcebook*, pp. 281–298. Oxford University Press. https\://doi.org/10.1093/acprof:oso/9780199592746.003.0019 *(Replaces `Sacharin et al. 2012`; verified pp. 281–298.)*  
16. Schrepp, M, Hinderks, A and Thomaschewski, J (2017) Design and evaluation of a short version of the User Experience Questionnaire (UEQ-S). *International Journal of Interactive Multimedia and Artificial Intelligence*, 4(6): 103–108. https\://doi.org/10.9781/ijimai.2017.09.001 *(Unsuffixed `2017`; fix `((Schrepp`; cite in Table 2 caption; soften "outperforms"; delete Sec. 9 cite.)*  
17. van Berkel, N, Ferreira, D and Kostakos, V (2017) The experience sampling method on mobile devices. *ACM Computing Surveys*, 50(6): Article 93, 1–40. https\://doi.org/10.1145/3123988 *(Replaces `Spillers 2023` & `User Interviews 2024`; anchor to active mobile prompting / burden / in-situ capture — do NOT claim ecological validity.)*  
18. Vosinakis, S and Koutsabasis, P (2025) Conveying intangible cultural heritage via mixed-reality installations in museums: Reflections from three case studies. In: Liarokapis, F, Shehade, M, Aristidou, A and Chrysanthou, Y (eds.), *Interactive media for cultural heritage*, pp. 3–26. Springer Nature Switzerland. https\://doi.org/10.1007/978-3-031-61018-9\_1 *(Replaces misattributed `Vosinakis 2025` thesis; illustrative MR/ICH deployment context — `PC-11`.)*

## **Excluded Entries (Do NOT Retain or Re-Introduce)**

* **Corrupted / Phantom / Prohibited:** `#9 Ismail et al. 2014` (chimera), `#14 Mark 2023` (trade book \-\> Dabbish 2011), `#20 Sacharin et al. 2012` (grey lit \-\> Scherer et al. 2013), `#25 Spillers 2023` & `#27 User Interviews 2024` (blogs \-\> van Berkel et al. 2017), `#28 Vosinakis 2025` thesis (author swap \-\> Springer chapter), `#29 Hinderks et al. 2019` (32-item KPI mismatch), `#30 Serafin et al. 2023` (phantom).  
* **Orphans / Lean Cuts:** `#1 Casillo et al. 2021` SMARTCOMP, `#5 Cao 2024`, `#8 Schrepp et al. 2017a` UEQ Benchmark, `#10 Konstantakis et al. 2018a` CURE, `#11 Konstantakis et al. 2018b` REPEAT, `#19 Saariluoma and Jokinen 2014`, `#24 Huang et al. 2025`, `#26 Travis and Hodgson 2023/2024`.  
* **Optional Post-Chunk-5 Upgrades (ONLY if MS Word total `<= 4,800w` and explicitly approved by Fotis):** `Hinderks, A, Schrepp, M and Thomaschewski, J (2018)` (WEBIST 2018 UEQ-S benchmark, Scopus verified, pp. 373–377, \~+35w); `Konstantakis et al. (2018a)` (CURE, pp. 1–8, \~+35w, contrast implicit vs. explicit profiling).

# **6\. Verified Drop-In Draft for Restored Section 5 (\~225 Words — Used in Chunk 2\)**

Emotions are multi-componential cognitive-affective processes driven by subjective appraisal rather than simple positive–negative reactions, making affective modelling central to understanding how visitors interpret and connect with cultural heritage (Scherer 2005). To capture this complexity in future iterations of the CCIM framework, the Geneva Emotion Wheel (GEW) is adopted as a prospective affective lens. Grounded in appraisal theory, the GEW organizes 20 discrete emotion families along two primary dimensions—valence and control/power—rated across five radial intensity levels, alongside 'None' and 'Other' response options (Scherer 2005; Scherer et al. 2013).

Although this circular self-report structure offers high affective granularity, completing 20 multi-level emotion ratings introduces greater cognitive and attentional load than brief pragmatic–hedonic scales. In time-constrained museum and heritage visits, deploying the full GEW across every touchpoint risks participant fatigue and attrition. Accordingly, CCIM positions the GEW as an optional, phased extension rather than a mandatory core instrument, reserved for post-visit and 24-hour follow-up stages (Figure 2\) once baseline UX patterns are established through UEQ-S and micro-diaries.

Within heritage recommendation contexts, standard GEW families—such as interest, admiration, pleasure, contentment, and disappointment—can help evaluate how ACUX-aligned content resonates emotionally across distinct visitor personas (Konstantakis et al. 2022), while the 'Other' response option provides a pathway to capture heritage-specific states such as nostalgia or awe. Future empirical work should validate whether optional GEW integration improves affective interpretability without degrading completion rates, and test any simplified mobile adaptation psychometrically before operational deployment.

# **7\. Seven-Chunk Execution Schedule (Token-Safe Diff Pipeline)**

## **Chunk 0 — Preflight, Delimiter Lock & `[P###]` Map *(NO Manuscript Edits)***

* **Read:** `scripts/apply_diffs.py`, `scripts/lint_manuscript.py`, and headings/paragraph index list of `working/manuscript_mirror.md` only.  
* **Tasks:**  
  1. Confirm git branch is NOT `main` (record baseline commit hash).  
  2. Document the exact opening/separator/closing syntax of `apply_diffs.py` (including table edits, deletes, and inserts).  
  3. Map every manuscript heading, Table 1, Table 2, Figure 1, Figure 2, Conflict of Interest, Funding, and References range to exact `[P###]` IDs.  
  4. Verify current `lint_manuscript.py` word count vs. MS Word word count (`ENG-01`).  
* **Output cap:** `<= 400` words (`chunk0_preflight.md`).  
* **Gate:** Save `working/chunk0_preflight.md` and STOP — Fotis (with Gemini Chat external audit) verifies `[P###]` map, `MAN-01`–`MAN-04` results, and diff syntax before Chunk 1\.

## **Chunk 1 — Front Matter, Section 1 & Section 2 / 2.1 *(Hotspot 1\)***

* **Read:** `[P###]` for Title, Abstract, Intro, Sec. 2, and Sec. 2.1 only.  
* **Tasks:**  
  * Title: Preserve unchanged. Abstract: Apply locked `R1.1`\+`R1.8` primarily conceptual label; remove `"ecological validity"` (replace with neutral temporally situated UX feedback wording \+ open future empirical application); align UEQ-S timing with Figure 2 (Post-Visit & \+24h; stay `<= 300w`).  
  * `1. Introduction`: Add `1.` numbering; add early citations (`R1.3`) for ACUX (`Konstantakis et al. 2022; Konstantakis 2023`), UEQ-S (`Schrepp, Hinderks and Thomaschewski 2017`), diary methods (`Bolger, Davis and Rafaeli 2003`), and GEW (`Scherer 2005; Scherer et al. 2013`); rewrite roadmap from `"Chapters 3-4... Chapter 10"` to actual `Sections 2–9` (`R2.4`); apply locked `R1.1`\+`R1.8` primarily conceptual label; remove any `"ecological validity"` claim.  
  * Sec. 2: Minimal-touch `R1.2`/`R2` compromise (add 1 brief acknowledging sentence citing `Konstantakis et al. 2022; Konstantakis 2023; Casillo et al. 2023` and narrow gap to `"many operational deployments"`, \~+15w). Delete `Casillo et al. 2021` SMARTCOMP, `Konstantakis 2018` CURE/REPEAT, and `Saariluoma & Jokinen 2014`. Replace `Mark 2023` with `Dabbish, Mark and González (2011)` (`PC-08`). **Remove "ecological validity" (`R1.8` author lock)** — frame diary methods strictly around temporally situated feedback and reduced retrospection bias (`Bolger, Davis and Rafaeli 2003`) while explicitly leaving real-world/ecological applicability open for future empirical testing.  
  * Sec. 2.1 (`R2.2` minimal-touch lock, **\~+40–50w**): Backfill pruned `McKercher` gap (`PC-09`); add 2 concise sentences contrasting UEQ-S speed-vs-granularity (`Schrepp, Hinderks and Thomaschewski 2017`) and micro-diary attribution-vs-attrition trade-offs (`Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017`) plus optional phased GEW (`Scherer 2005; Scherer et al. 2013`), explicitly cross-referencing Section 7 for full instrument rationale.  
* **Output cap:** Diff block only (`~600–850` words) \+ short word-delta line.  
* **Gate:** Write `working/batch_1.diff`, run `apply_diffs.py --dry-run` \+ `lint_manuscript.py`, and STOP BEFORE `--apply` or `git commit` awaiting Fotis / Gemini Chat audit approval.

## **Chunk 2 — Sections 3, 4 & Restored Section 5 *(Hotspot 2\)***

* **Read:** `[P###]` for Sec. 3, Sec. 4, Table 1, and Sec. 5 only.  
* **Tasks:**  
  * Sec. 3: Fix `"raises the need for traditional one-size-fits-all models"` \-\> `"questions traditional one-size-fits-all models"`; delete chimeric `Ismail et al. 2014` cite; re-anchor `Almeshari et al. (2019)` strictly to visit motivations and perceived success criteria (drop unverified engagement/satisfaction outcome claim); capitalize `UNESCO Thesaurus`; swap `Konstantakis et al. (2022)` into ¶4 and soften `"empirically validated"` to offline TripAdvisor recommender evaluation (`PC-12`); fix `Konstantakis (2023)` singular; prune 2 off-scope `McKercher` uses (¶3, ¶6; `PC-09`). Lightly trim obvious repetition.  
  * Sec. 4: Shorten heading to `4. User Personas and Context in Intelligent Matching` (`52 chars`); preserve `Nielsen (2013)` for Engaging Perspective empathy; fix `Salminen et al. (2022)` normative wording (`"indispensable/essential"` \-\> descriptive cross-domain use cases, `PC-13`); swap/pair `Konstantakis et al. (2022)` & singular `Konstantakis (2023)`; update `Casillo et al. 2021` \-\> `2023` and decouple Sec. 4 ¶4 from CCIM's novelty claim (`PC-02`); clean Table 1 double space and spacer row.  
  * Sec. 5 (`R2.1`, `PC-15`): Delete duplicated 356-word Sec. 4 text and insert the verified \~225-word GEW draft from Section 6 verbatim as THREE separate paragraphs.  
* **Output cap:** Diff block only (`~550–800` words) \+ short word-delta line.  
* **Gate:** Write `working/batch_2.diff`, run `apply_diffs.py --dry-run` \+ `lint_manuscript.py`, and STOP BEFORE `--apply` or `git commit` awaiting Fotis / Gemini Chat audit approval.

## **Chunk 3 — Sections 6, 7 & Table 2**

* **Read:** `[P###]` for Sec. 6, Fig. 1 caption, Sec. 7, and Table 2 only.  
* **Tasks:**  
  * Sec. 6: Preserve Traditionalist walk-through structure; fix `Konstantakis et al. (2022)` attributions (credit dynamic feedback updates to CCIM, `PC-12`); replace `Garzón-Paredes & Royo-Vela (2023)` with **`Royo-Vela and Garzón-Paredes (2023)`** and narrow strictly to multi-stage in-situ emotional appraisal (surveys \+ physiological metrics; drop recommender-alignment claim; do not quote EEG N). Keep Fig. 1 caption aligned.  
  * Sec. 7: Shorten heading to `7. Integrating UEQ-S and Micro-Diary Evaluation` (`47 chars`); replace `Mark (2023)` with `Dabbish, Mark and González (2011)` (`PC-08`, delete trailing end cite); fix `((Schrepp` double parenthesis typo and `2023).Triangulating` spacing typo; remove `Hinderks et al. (2019)`, `Spillers (2023)`, `User Interviews (2024)`, `Travis and Hodgson (2023)`, `Royo-Vela`, `Konstantakis et al. (2022)`, and `Bolger` (¶3); insert `van Berkel, Ferreira and Kostakos (2017)` strictly for active mobile prompting (`PC-10`); soften `"outperforms longer scales"` to speed-vs-granularity trade-off. Remove all `"ecological validity"` claims (`R1.8` author lock; replace with reduced retrospection bias and in-situ feedback wording, leaving real-world validity open for future application). Lightly trim filler.  
  * Table 2: Fix double space in caption and add source citation `Adapted from Schrepp, Hinderks and Thomaschewski (2017).` (`R1.3`); change Col 3 header from `Context-Aware with Personas` \-\> `Example in Cultural UX`; strip spacer row; fix `"Cutting - edge personalization"` \-\> `"Cutting-edge personalization"`.  
* **Output cap:** Diff block only (`~500–750` words) \+ short word-delta line.  
* **Gate:** Write `working/batch_3.diff`, run `apply_diffs.py --dry-run` \+ `lint_manuscript.py`, and STOP BEFORE `--apply` or `git commit` awaiting Fotis / Gemini Chat audit approval.

## **Chunk 4 — Section 8 Proposed Framework & Figure 2 Caption *(Hotspot 3\)***

* **Read:** `[P###]` for Sec. 8 and Figure 2 caption only.  
* **Tasks:**  
  * Shorten heading to `8. Proposed CCIM Evaluation Framework` (`37 chars`).  
  * `R1.4` & `R1.1`/`R1.8`: Delete `"No results are assumed; this is conceptual."`; replace with 1 concise sentence stating that CCIM is proposed primarily as a conceptual framework paired with a methodological protocol awaiting empirical field application. Fix brief GDPR/consent wording cleanly.  
  * Step 1 (`PC-12`): Credit `Konstantakis et al. (2022)` for UNESCO-aligned 8-persona taxonomy; explicitly credit the interactive Likert self-identification UI to **CCIM**.  
  * Step 2 (`PC-15` \+ Figure 2 lock): Fix `"pre- visit,  post-visit"` spacing; delete `Hinderks et al. (2019)` and `Sacharin et al. (2012)`; REMOVE unvalidated `"bipolar pairs (e.g., Hate–Love) rated 1–10"` and contradictory 3-stage GEW/Pre-Visit UEQ-S claims. Sync verbatim with Sec. 5 & Fig. 2: **Pre-Visit** \= ACUX Likert \+ Micro-Diary only; **Post-Visit and \+24h** \= UEQ-S \+ Micro-Diary \+ optional standard 20-family GEW (`Scherer 2005; Scherer et al. 2013`; flag any simplified mobile adaptation for future psychometric validation).  
  * Step 3 (`PC-10`): Replace `User Interviews (2024)` with `van Berkel, Ferreira and Kostakos (2017)` (lightweight mobile prompting) paired with `Bolger, Davis and Rafaeli (2003)`.  
  * Step 4 (`R1.5` & `R1.6` author locks, **\~+40–50w**): **Retain `+15%` UEQ-S and `+20%` diary-nuance figures** explicitly framed as *illustrative pre-empirical planning hypotheses for future power analysis* (never as empirical findings). Correct the 2-sentence pre-Figure-2 block cleanly into \~40–50 words: (a) **`Othman et al. (2024)`** accurately cited as **hybrid full UEQ–IPA** (N \= 239 — NOT UEQ-S/diaries) contrasted against CCIM's lower-burden pipeline; (b) **`Vosinakis and Koutsabasis (2025)`** framed strictly as an illustrative museum MR/ICH deployment context (three case studies — `PC-11`). Do NOT add a second Traditionalist walkthrough (cross-reference Section 6).  
  * Update Figure 2 caption to match Pre-Visit (ACUX Likert \+ Micro-Diary) and Post-Visit/+24h (UEQ-S \+ Micro-Diary \+ optional GEW) consistently.  
* **Output cap:** Diff block only (`~600–850` words) \+ short word-delta line.  
* **Gate:** Write `working/batch_4.diff`, run `apply_diffs.py --dry-run` \+ `lint_manuscript.py`, and STOP BEFORE `--apply` or `git commit` awaiting Fotis / Gemini Chat audit approval. Verify `Figure 2` image matches caption (`ENG-03`).

## **Chunk 5 — Section 9, COI Boilerplate & Locked 18-Entry Reference List *(Hotspot 4\)***

* **Read:** `[P###]` for Sec. 9, Conflict of Interest, Funding, and References only.  
* **Tasks:**  
  * Shorten heading to `9. Discussion, Limitations, and Conclusion` (`42 chars`).  
  * Rewrite the single compressed block into **4 cohesive, unhurried academic paragraphs** (`R1.7`, `R2.3`; zero list-like AI cadence; remove `"Claims are justified by literature, not overstated."`, remove `"ecological validity"` claims \[`R1.8`\], delete mismatched `"15–30%"` and `"retention"` drift \[`R1.5` harmonization — keep Sec. 9 qualitative or echo \+15%/+20% strictly as illustrative hypotheses\], phantom `Serafin et al. 2023`, and off-scope `Bolger`, `Schrepp`, `Raptis` \[2nd\], `Konstantakis` \[trailing\]):  
    1. **Deployment Variability & Operational Contexts:** Mobile kiosks, AR/MR tours (anchoring `Raptis, Fidas and Avouris 2018` strictly to cognitive processing differences in adaptive MR heritage interaction), and offline/low-bandwidth rural sites (design requirement without phantom citations).  
    2. **Ethical, Privacy, Fairness & Accessibility Implications (`R2.3`):** GDPR data minimization, explicit informed consent, anonymization, privacy–personalization trade-off; ACUX personas as **fluid, user-correctable hypotheses** (anti-stereotyping); **filter bubbles**, **cold-start inequity**, **emotion-model cultural bias**; **WCAG 2.2+** accessibility and offline equity.  
    3. **Limitations & Concrete Future Empirical Protocol:** State clearly that CCIM awaits human field trials; explicitly leave an open space stating that real-world/ecological validity remains to be tested once CCIM is empirically applied in live heritage settings; sketch a multi-site evaluation protocol (crossover/controlled comparison vs. non-persona baseline, mixed-effects UEQ-S analysis, thematic coding of micro-diaries, phased validation of optional GEW, interdisciplinary curator–HCI collaboration).  
    4. **Conclusion:** Brief, calibrated synthesis echoing the `R1.1` label without overclaiming.  
  * Replace leftover `"comply with the PCI rule"` in Conflict of Interest with JCAA / Ubiquity Press wording (`The authors have no competing interests to declare.`). Preserve Funding line.  
  * Replace the ENTIRE References list with the exact **18 locked JCAA Harvard entries** from Section 5 above (preserving `[MAN-01]`–`[MAN-04]` tags if not yet manually resolved).  
* **Output cap:** Diff block only (`~800–1,050` words) \+ short word-delta line.  
* **Gate:** Write `working/batch_5.diff`, run `apply_diffs.py --dry-run` \+ `lint_manuscript.py`, and STOP BEFORE `--apply` or `git commit`; after Fotis approves and applies, generate `working/current_audit_report.md` and `working/revision_diff_summary.md`.

## **Chunk 6a — Global Consistency & Quality Gate *(No Rewriting Unless Flagged)***

* **Read:** `working/current_audit_report.md`, `working/manuscript_revised.md` (headings, citations, refs, Abstract, Sec. 8 Step 2, Sec. 9 counts).  
* **Audit Checks:** 18/18 in-text \<-\> ref parity; zero `Konstantakis et al. 2023`, zero `Casillo 2021`, zero `Raptis 2019`, zero `Ismail`/`Cao`/`Sacharin`/`Mark 2023`/`Spillers`/`User Interviews`/`Serafin`/`Hinderks 2019`/`Article 265`/`PCI rule`; zero `"ecological validity"` claims anywhere in manuscript (replaced by open future-application note); \+15% / \+20% framed strictly as illustrative pre-empirical hypotheses with zero 15–30% / retention drift; UEQ-S and GEW timing match Figure 2 across Abstract, Sec. 2.1, Sec. 5, Sec. 8 Step 2, and Fig. 2 caption; consistent `R1.1`\+`R1.8` primarily conceptual label across Abstract, Sec. 1, Sec. 2.1, Sec. 8, and Sec. 9; Section 5 rendered as 3 clean paragraphs; zero APA artifacts; every heading `< 75` chars; Abstract `<= 300w`; MS Word total `<= 4,880w` (hard cap 5,000w).  
* **Output cap:** Compact audit table saved to `working/chunk6a_consistency_audit.md` (`<= 500` words) \+ micro-patch diffs ONLY if a defect is found. Fotis will also paste `working/current_audit_report.md` and `working/revision_diff_summary.md` into Gemini Chat for an independent external `/consistency` gate.

## **Chunk 6b — Point-by-Point Response-to-Reviewers Letter**

* **Read:** `reviewer_comments.md`, `working/revision_diff_summary.md` (or applied change log).  
* **Tasks:** Draft polite, specific responses covering `R1.1`–`R1.8` and `R2.1`–`R2.4` with exact verbatim reviewer excerpts, concrete changes made, final section/paragraph locations, and explicit note on Reviewer \#1's `-1` section-number offset (`R1 Sec. 7` \= MS Sec. 8; `R1 Sec. 8` \= MS Sec. 9). Follow the exact locked response matrix:  
  **7 Full Accepts:** `R2.1` (restored 3-para Ch. 5 \+ Fig. 2 sync), `R1.1` (unified primarily conceptual \+ methodological protocol label), `R1.3` (early authorship \+ 18-entry verified JCAA Harvard roster), `R1.4` (pre-empirical protocol sentence), `R2.4` (numbering, roadmap, \<75-char headings, typos, Table 2, JCAA COI), `R1.7` (4-paragraph Sec. 9 rewrite), `R2.3` (GDPR, fluid personas, filter bubbles, cold-start inequity, emotion-model cultural bias, privacy–personalization trade-off, WCAG 2.2+).  
  **5 Author-Approved Minimal-Touch / REBUTTAL Responses:**  
  • `R1.2` (**MINIMAL \+ REBUTTAL**): Brief CUX acknowledgment in Sec. 2 narrowing gap to operational deployments; politely note R2 endorsed the demographic/behavioral filtering rationale.  
  • `R1.5` (**KEEP \+ REBUTTAL**): Retained \+15% UEQ-S and \+20% diary nuances as illustrative pre-empirical planning hypotheses for future power analysis; removed Sec. 9's mismatched 15–30% / retention text.  
  • `R1.8` (**REMOVE \+ OUT OF SCOPE**): Accepted critique by removing all "ecological validity" claims across the manuscript, positioning CCIM primarily as a conceptual framework that leaves real-world/ecological validity open for future empirical application; politely mark broader ecological-design theory OUT OF SCOPE.  
  • `R2.2` (**MINIMAL \+ REBUTTAL**): Added concise \~40–50w instrument trade-off rationale in Sec. 2.1 and cross-referenced Section 7 to avoid duplication under JCAA's 5,000-word cap.  
  • `R1.6` (**MINIMAL \+ REBUTTAL**): Corrected \#17 Othman et al. (2024) (hybrid UEQ–IPA) and \#28 Vosinakis and Koutsabasis (2025) (illustrative MR/ICH cases) in \~40–50w; politely note Section 6 already provides the Traditionalist walkthrough within JCAA's 5,000-word cap.  
* **Output cap:** `<= 1,100` words (split into `6b-R1` and `6b-R2` if output nears token limit). Save output to `working/response_to_reviewers.md`.

# **8\. Copy-Pasteable Per-Chunk Trigger Template for Fotis**

Replace `[N]` and `[P###–P###]` on each turn in Google Antigravity (Model Neon — High):

```
Execute ONLY Chunk [N] from `working/revision_spec.md` using Model Neon (High).
Read ONLY `[P###–P###]` from `working/manuscript_mirror.md` (NEVER read `docs_archive/` or `OBSOLETE_bibliography_todo_report.md`).
Write the exact `apply_diffs.py` edit block (matching Chunk 0 syntax) to `working/batch_[N].diff`, run `scripts/apply_diffs.py --dry-run` and `scripts/lint_manuscript.py`, and DO NOT run `--apply` or `git commit` yet.
End with: (1) Exact dry-run status & net word delta for Chunk [N], (2) Which R#/PC-# items this chunk closes, (3) Full diff preview, and (4) STOP — awaiting Fotis / Gemini external audit approval.
```

# **9\. Residual Manual Checks Before Final `.docx` Export (`[MANUAL / EXTERNAL]`)**

* **`MAN-01` (`#6 Casillo et al. 2023`):** Confirm print issue `(4)` vs `(6)` (or volume-only `14: 3109–3127`) on SpringerLink (`10.1007/s12652-021-03438-9`).  
* **`MAN-02` (`#7 Royo-Vela and Garzón-Paredes 2023`):** Confirm surname hyphenation on Taylor & Francis (`10.1080/1743873X.2023.2178926`).  
* **`MAN-03` (`#13 Konstantakis 2023`):** Confirm `Article 32` / page span (`1–5` vs `32:1–32:5`) on ACM DL (`10.1145/3609987.3610017`).  
* **`MAN-04` (`#17 Othman et al. 2024`):** Confirm issue `(2)` vs `(3)` and article/page locator on ACM DL (`10.1145/3647998`).  
* **`ENG-01`–`ENG-04` (Antigravity):** Benchmark `lint_manuscript.py` vs. MS Word `.docx` count; verify `< 75`\-char headings, `1. Introduction`, `Sections 2–9` roadmap, COI wording, Table 2 header & source, Figure 2 visual sync with Post-Visit/+24h optional GEW, and revision-branch PR workflow (`export_revised_docx.py --track-diff`).

