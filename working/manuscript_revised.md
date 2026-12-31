# Manuscript mirror

[P001] Culturally Contextualized Intelligent Matching (CCIM): An ACUX-Based Framework for Adaptive Heritage Recommendations and User Experience Evaluation

[P002] Fotios Pastrakis^1,*^, Markos Konstantakis^1^, George Caridakis^1^

[P003] ^1^ Department of Cultural Technology and Communication, University of the Aegean, 81100 Mytilene, Greece, cti24008@ct.aegean.gr, mkonstadakis@aegean.gr, gcari@aegean.gr

[P004] *Corresponding author

[P005] Correspondence: cti24008@ct.aegean.gr

[P006] Abstract

[P007] Cultural heritage venues serve visitors with varied motivations and physical constraints that call for adaptive digital guidance. This paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework extending the ACUX typology and ACUX-R recommender for archaeological parks and museums. Grounded in visitor-motivation research and appraisal emotion theory, CCIM pairs multi-profile cultural matching with tiered situational filters and a low-burden longitudinal UX protocol across pre-visit, post-visit, and +24-hour stages. Before entry, visitors complete an eight-item ACUX Likert sheet and one micro-diary prompt; post-visit and +24-hour checkpoints administer the eight-item User Experience Questionnaire–Short (UEQ-S), micro-diaries, and an optional 20-family Geneva Emotion Wheel (GEW) module. This schedule pairs pragmatic and hedonic interface ratings with immediate and next-day written reflections rather than single exit surveys alone. Persona weights change only via ±0.10 updates confirmed by the visitor, while empirical UX effects, recall-bias properties, and ecological validity await multi-site field trials.

[P008] Keywords: Cultural Heritage, User Experience, Personalization, ACUX Typology, Recommendation Systems, User Personas, Geneva Emotion Wheel, UEQ-S, Micro-Diary, Evaluation Methods

[P009] 1. Introduction

[P010] Archaeological parks and site museums accommodate heterogeneous audiences across physically constrained spaces. Although Cultural User Experience (CUX) and context-aware recommender research increasingly incorporate visitor motivations and affective cues (Konstantakis and Caridakis 2020; Casillo et al. 2023), technology-driven heritage guides have historically prioritized spatial routing, proximity, and content-delivery parameters over explicit socio-cultural alignment (Ardissono, Kuflik and Petrelli 2012). Addressing this separation, this paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework extending the ACUX typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023). CCIM couples multi-profile curation with tiered situational filters and staged UX feedback.

[P011] To evaluate delivered guidance with low respondent burden, the protocol pairs post-visit and +24-hour UEQ-S ratings (Schrepp, Hinderks and Thomaschewski 2017) with short micro-diaries (Bolger, Davis and Rafaeli 2003). At post-visit and +24-hour checkpoints, the 20-family GEW is offered as an optional module for discrete affective reporting (Scherer 2005; Scherer et al. 2013). These instruments record immediate and next-day appraisals without mid-visit prompts. Whether this schedule improves sensitivity over single exit surveys requires empirical testing.

[P012] This article is delimited to conceptual synthesis, deterministic rule specification, and protocol design without software deployment or human-subject data. Specifying mathematical rules and instruments upfront establishes a falsifiable baseline for archaeological computing and human–computer interaction (HCI) trials. Subsequent sections cover research rationale (Section 2), methods (Section 3), CUX profiling and context-aware recommenders (Sections 4–5), optional GEW modeling (Section 6), a Traditionalist walk-through (Section 7), UEQ-S and micro-diaries (Section 8), the CCIM framework and worked trace (Section 9), and deployment, governance, and limitations (Section 10).

[P013] 2. Research Context and Rationale

[P014] Heritage sites combine diverse visitor backgrounds with constrained physical layouts. Although Cultural User Experience (CUX) and context-aware recommender literature already address cultural, contextual, and affective dimensions of visitation (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), many location- and content-based heritage recommenders still decouple situational filtering from structured socio-cultural profiling and post-visit UX evaluation (Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019; Casillo et al. 2023). Visitors consequently often receive static thematic tours or proximity-driven routes detached from longitudinal UX assessment. CCIM addresses that gap by linking persona-weighted routing directly to staged post-visit evaluation.

[P015] Extending ACUX and ACUX-R (Konstantakis et al. 2022a, 2022b; Konstantakis 2023), CCIM models visitor interests as normalized multi-profile weights constrained by on-site feasibility and updated via post-visit feedback. Its evaluation layer draws on appraisal theory, where emotion reflects cognitive evaluation of event relevance rather than valence alone (Scherer 2005). Pairing eight-item UEQ-S ratings with pre-visit, post-visit, and +24-hour micro-diaries separates interface usability diagnostics from cultural content preferences (Schrepp, Hinderks and Thomaschewski 2017; Bolger, Davis and Rafaeli 2003). Technical navigation friction therefore triggers interface simplification rather than distorting cultural persona weights.

[P017] Visitor studies research on museum fatigue demonstrates that prolonged exertion, satiation, and information overload deplete finite attentional resources and reduce selectivity across a visit (Bitgood 2009), while mobile experience-sampling reviews show that frequent active prompts increase participant burden and dropout (van Berkel, Ferreira and Kostakos 2017). Heritage interfaces and evaluation instruments must therefore remain concise and paced around natural visit transitions.

[P018] 2.1 Theoretical Contribution and Scope

[P019] This study contributes a conceptual design-and-evaluation framework for culturally adaptive heritage guidance. Extending ACUX, ACUX-R, and context-aware recommender research (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), CCIM targets heritage deployments where reliance on static visitor stereotypes, content similarity, or sparse behavioral logs exacerbates first-time visitor cold start and limits adaptive socio-cultural alignment (Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019). Unlike tourism typologies built for static market segmentation (McKercher and du Cros 2003), CCIM specifies persona weights as inspectable runtime variables linked to post-visit feedback. Empirical gains over static baselines remain open to controlled testing.

[P020] Combining UEQ-S with micro-diaries reflects a deliberate trade-off between diagnostic detail and respondent effort. The eight-item UEQ-S enables quick post-visit and +24-hour screening of pragmatic and hedonic quality in place of the six sub-scales of the 26-item UEQ (Schrepp, Hinderks and Thomaschewski 2017). Brief micro-diaries supply qualitative context under capped mobile notifications (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). The 20-family GEW is therefore reserved as an optional post-visit and +24-hour module (Scherer 2005; Scherer et al. 2013; Sections 6 and 9).

[P108] 3. Materials and Methods

[P109] This pre-empirical study reports no human-subject trials or software implementation; future sample sizes are deferred to pilot-informed power planning from observed UEQ-S variance and +24-hour retention. Framework design synthesized peer-reviewed work on CUX, tourism typologies, heritage recommenders, museum fatigue, appraisal theory, and mobile experience sampling (McKercher and du Cros 2003; Bitgood 2009; Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019; Konstantakis and Caridakis 2020; Casillo et al. 2023). Instrument selection extended ACUX and ACUX-R (Konstantakis et al. 2022a, 2022b; Konstantakis 2023) by pairing UEQ-S (Schrepp, Hinderks and Thomaschewski 2017) with pre-visit, post-visit, and +24-hour micro-diaries (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). To limit pre-visit burden, the 20-family GEW was restricted to optional post-visit and +24-hour use (Scherer 2005; Scherer et al. 2013).

[P110] Deterministic consistency across Likert normalization, uniform fallback, tiered filtering, diversity substitution, greedy route budgeting, and ±0.10 updates was verified on a hypothetical six-POI trace. Replicable instruments, tagging schemas, prompts, and calculations are archived in Supplementary File S1 on Zenodo (Pastrakis, Konstantakis and Caridakis 2026). All rules, equations, and diagrams (Figures 1–2) were manually designed and verified by the authors without AI figure or data generation. Assistive AI tools supported author-supervised language editing and consistency checks only (see Declaration of Generative AI Use).

[P021] 4. Cultural User Experience (CUX) and User-Profiling Foundations

[P022] Heritage visitors differ in prior knowledge, trip goals, and cultural expectations. Cultural tourism research classifies audiences along the centrality of culture to visit motivation and the depth of engagement sought, from purposeful study to casual sightseeing (McKercher and du Cros 2003). Museum UX research translates this variation into personas built around visitor motivations and visit-success criteria to guide adaptive content design (Almeshari, Dowell and Nyhan 2019). Fixed single-label personas, however, can miss mixed interests when visitors combine specialist curiosity with leisure goals.

[P024] Cultural User Experience (CUX) situates digital interaction within cultural, social, and spatial context rather than task efficiency alone (Konstantakis 2023). CUX studies examine how visitors' backgrounds and expectations shape both usability judgments and historical interpretation. Matching narrative framing to cultural orientation supports perceived relevance in digital heritage guides (Konstantakis et al. 2022a; Casillo et al. 2023). Operationalizing CUX nevertheless requires transparent profile weights that curators can tag consistently across collections.

[P025] The Augmented Cultural User Experience (ACUX) typology harmonizes eight UNESCO-aligned visitor profiles: Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, and Leisure Seeker (Konstantakis et al. 2022a; Konstantakis 2023). Building on ACUX, the mobile ACUX-R recommender derives multi-profile scores from at least five of 40 preference icons, permits manual slider edits, and allocates POIs via `DISP_i = ROUNDUP(SCORE_i/100 × p_i, 0)` (Konstantakis et al. 2022b). ACUX-R, however, excludes crowding, weather, and cumulative route-budget filters and uses single-stage post-use evaluation. CCIM extends ACUX-R into revisable runtime weights linked to eight-item Likert onboarding, tiered context filters, a top-three diversity floor, and staged post-visit feedback under curatorial control.

[P028] 5. User Personas and Context in Intelligent Matching

[P029] Personas link behavioral analytics with human-centered design in recommender systems. Social media studies show that interaction logs can be distilled into quantitative persona profiles for content targeting (An et al. 2018). Complementing statistical construction, Nielsen (2013) outlines the Engaging Perspective of persona design, where narrative descriptions help design teams reason about concrete user situations. A systematic review by Salminen et al. (2022) further documents persona applications across product design, communication, and ideation.

[P031] Because cultural centrality and desired depth vary across visitors and companions (McKercher and du Cros 2003), ACUX assigns continuous multi-profile weights across eight cultural orientations to guide stop selection and narrative detail (Konstantakis et al. 2022a, 2022b; Konstantakis 2023). Surveys of context-aware heritage recommenders likewise show that situational inputs such as location, remaining time, crowding, and social setting improve responsiveness to on-site conditions (Casillo et al. 2023). Spatial routing efficiency alone, however, does not align content with visitors' cultural motivations. CCIM therefore combines tiered situational constraints with weighted ACUX personas and longitudinal UX feedback in one auditable loop.

[P116] Prior heritage recommenders reflect distinct trade-offs across semantic, multimedia, social-graph, and persona-based designs (Ruotsalo et al. 2013; Bartolini et al. 2016; Sansonetti et al. 2019; Konstantakis et al. 2022b). SMARTMUSEUM (Ruotsalo et al. 2013), multimedia path planners (Bartolini et al. 2016), and Linked Open Data social-graph systems such as Cicero (Sansonetti et al. 2019) adapt to spatial, environmental, or trajectory context without cultural persona typologies or cross-persona diversity floors. Conversely, ACUX-R models multi-profile cultural personas with slider adjustments, yet omits crowding, weather, and cumulative route-time filters and relies on single-stage evaluation (Konstantakis et al. 2022b). Table 1 compares these four empirical systems against CCIM's pre-empirical specification.

[P033] Table 1 - Comparison of Representative Cultural Heritage Recommender Systems and the Proposed CCIM Framework

[P120] Note: *ACUX-R is entered as Partial under Persona Refinement because its Adjustment Stage supports manual slider adjustments with immediate POI recalculation (Konstantakis et al. 2022b), whereas CCIM adds closed-loop post-visit and +24-hour UX feedback proposals alongside manual slider override.

[P034] 6. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension

[P035] Appraisal theory defines emotions as multi-componential processes shaped by cognitive evaluation of relevance and coping potential rather than valence alone (Scherer 2005). Within CCIM, the Geneva Emotion Wheel (GEW) is an optional add-on module rather than a mandatory core instrument. The standard GEW arranges 20 emotion families across valence and control/power axes with five radial intensity rings plus 'None' and 'Other' options (Scherer 2005; Scherer et al. 2013). Including this module permits discrete affective analysis when study goals require finer detail than hedonic UEQ-S scores.

[P036] GEW respondents selectively mark one experienced family or a blend of families rather than rating all 20 items, or select 'None' or 'Other' for states such as awe or nostalgia (Scherer et al. 2013). Because scanning 20 circular labels on mobile screens demands higher effort than an eight-item scale, CCIM excludes GEW pre-visit and offers it only at post-visit and +24-hour checkpoints (Figure 2). Discrete selections such as interest, admiration, or disappointment can then be analyzed alongside ACUX-tagged narratives (Konstantakis et al. 2022a). Future pilots must verify +24-hour completion impact, and any simplified mobile GEW layout requires dedicated psychometric validation before deployment.

[P039] 7. ACUX Persona Profiling – Traditionalist Walk-Through

[P040] In the ACUX typology, the Traditionalist profile characterizes visitors drawn to local customs, vernacular craft history, and quieter spaces away from crowded primary corridors (Konstantakis et al. 2022a). Consider an illustrative open-air archaeological park and site museum combining a central monumental avenue with excavated artisan workshops, epigraphic galleries, and masonry conservation terraces. When a visitor with high Traditionalist and Archaeologist weights arrives for 90 minutes during midday heat and peak crowding, CCIM's tiered filters (Section 9) exclude exposed, high-congestion monumental stops. Ranking then prioritizes shaded workshops, masonry restoration notes, and indoor epigraphic displays, while the top-three diversity rule promotes a non-dominant persona stop into Slot 3 whenever ranks 1–3 share one dominant tag.

[P042] In-situ heritage research supports tracking cognitive and affective appraisals across visit stages rather than at a single exit point (Royo-Vela and Garzón-Paredes 2023). Consistent with ACUX's multi-profile model, visitors hold fractional weights across multiple personas rather than one exclusive label (Konstantakis et al. 2022a). Post-visit and +24-hour feedback can then propose ±0.10 weight updates for future tours while preserving manual slider control. Figure 1 summarizes this loop from profiling variables through ACUX matching and visitor feedback to updated recommendations.

[P043] Figure 1 - Profiling to Matching Process (Variables → ACUX Matching → Feedback Loop → Refined Recommendations).

[P044] 8. Integrating UEQ-S and Micro-Diary Evaluation

[P045] On-site heritage evaluation occurs under physical fatigue and competing visual stimuli that discourage long questionnaires (Section 2). CCIM pairs the eight-item User Experience Questionnaire–Short (UEQ-S) with short micro-diaries to evaluate the mobile recommendation interface and its delivered interpretive guidance rather than the physical site alone. Derived from the 26-item UEQ, UEQ-S measures pragmatic and hedonic quality across four bipolar pairs each (Schrepp, Hinderks and Thomaschewski 2017). That compression sacrifices six sub-scales in exchange for rapid completion at exit and +24 hours.

[P046] Reflective micro-diaries collect one- or two-sentence qualitative entries at pre-visit, post-visit, and +24-hour checkpoints to contextualize scale ratings (Bolger, Davis and Rafaeli 2003). Brief prompts adapt mobile experience-sampling guidelines while capping notifications at three scheduled touchpoints (van Berkel, Ferreira and Kostakos 2017). Because zero prompts occur mid-visit and the +24-hour entry remains retrospective, whether this schedule measurably reduces recall bias compared with single post-hoc surveys requires empirical testing, and ecological validity remains unverified prior to field trials. Table 2 maps the eight unmodified UEQ-S item pairs onto illustrative heritage interface examples.

[P048] Table 2 - Original UEQ-S Items and Illustrative Cultural UX Examples for the CCIM Recommendation Interface (adapted from Schrepp, Hinderks and Thomaschewski 2017; original eight item pairs unchanged).

[P050] 9. The CCIM Design-and-Evaluation Framework

[P051] CCIM is a conceptual design-and-evaluation framework combining auditable socio-cultural matching rules with a three-stage UX protocol. Interaction proceeds across four stages mapped 1:1 to Figure 2 across pre-visit, on-site, post-visit, and +24-hour phases. Workflows apply GDPR minimization, granular consent, pseudonymous linkage, and visitor-editable profiles (Section 10.2). Sections 9.1–9.2 define the deterministic rules and a hypothetical six-POI trace (Supplementary File S1).

[P052] **Stage 1: Pre-Visit Profiling and Baseline Capture:** Extending ACUX and ACUX-R (Konstantakis et al. 2022a, 2022b), visitors rate an eight-item, five-point Likert sheet before entry. Ratings normalize via Eq. (1) with a uniform 1/8 fallback and manual slider override. Pre-visit capture includes one micro-diary prompt ("What influenced your choices?") without UEQ-S or GEW items. Onboarding records GDPR consent, assigns a separated pseudonymous ID, and preserves non-personalized guide access if profiling is declined.

[P053] **Stage 2: Context-Filtered Matching and Multi-Stop Route Construction:** Curators assign each POI *j* ACUX tags *c_jk* ∈ [0, 1] and duration, walk-leg, accessibility, shelter, crowding, offline, and serendipity metadata. Rule 3 applies Tier-0 and Tier-1 filters and ranks feasible stops by weighted affinity *S*(*j*) (Eq. 5). A deterministic top-3 diversity floor and ordered fallback reserve Slot 3 for a non-dominant or serendipitous stop so initial routes are not confined to one persona. Rule 4 then packs a closed-loop route within budget *T_max* (Eqs. 6–7).

[P054] **Stage 3: Post-Visit and +24-Hour Staged UX Evaluation:** Consistent with Figure 2, zero survey prompts occur mid-visit. At exit and +24 hours, visitors complete the unmodified eight-item UEQ-S targeting the CCIM recommendation interface and delivered guidance rather than the site alone (Schrepp, Hinderks and Thomaschewski 2017). Paced micro-diaries ("What impressions stayed?"; "What stands out now?") record immediate and delayed reflections (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). The standard 20-family GEW is strictly an optional post-visit and +24-hour module without unvalidated simplified mobile variants (Scherer 2005; Scherer et al. 2013).

[P055] **Stage 4: Bounded Profile Refinement and Planned Empirical Validation:** Rules 1–2 (Eqs. 2–4) apply a pragmatic-cultural separation gate, bounded weight updates, clamping, re-normalization, and visitor confirmation. Future trials will test Research Propositions (P1) that context-filtered, CCIM-refined routes yield higher post-visit and +24-hour UEQ-S pragmatic and hedonic scores than a non-persona static baseline, and (P2) that three-stage diary and UEQ-S triangulation surfaces interpretive and affective shifts missed by scales alone. CCIM adapts UX prioritization from the heritage web-app UEQ–Importance–Performance Analysis (N = 239) by Othman et al. (2024) while shortening survey length for mobile visits. Three museum mixed-reality intangible-heritage studies by Vosinakis and Koutsabasis (2025) similarly inform curatorial integration alongside Section 7's archaeological park setting.

[P057] Figure 2 - CCIM Four-Stage Architecture: Pre-Visit (ACUX Likert affinity ratings and Micro-Diary only), Post-Visit and +24h (UEQ-S, Micro-Diary, and optional standard GEW), analysis, and recommendation adaptation.

[P121] 9.1 Formal Deterministic Matching and Refinement Rules

[P122] For pre-visit Likert ratings *r_k* ∈ {1, ..., 5} across personas *k* ∈ {1, ..., 8}, **Initialization Eq. (1)** sets *w_k*^(0)^ = (*r_k* − 1) / ∑_(m=1..8) (*r_m* − 1), and assigns 1/8 = 0.125 if all *r_m* = 1. **Rule 1 (Feedback-to-Weight Mapping, Eq. 2)** gates updates on mean UEQ-S Pragmatic Quality *PQ* ∈ [−3, +3]: when *PQ* < 0.0, CCIM simplifies routing or interface layout only and sets automatic *Δw_k*^prop^ = 0. When *PQ* ≥ 0.0, coded diary polarity *d_k* ∈ {−1, 0, +1} combines with optional GEW signed intensity *g_k* = (1 / |*M_k*|) ∑_(m ∈ *M_k*) *v_m* (*I_m* / 5) ∈ [−1, +1] (valence *v_m* ∈ {−1, +1}; ring *I_m* ∈ {1, ..., 5}; 'None' or unmapped 'Other' = 0). The merged signal is *u_k* = (*d_k* + *g_k*) / 2 if GEW is completed for *k* and *d_k* otherwise, and Eq. (2) sets *Δw_k*^prop^ = clip(0.10 × *u_k*, −0.10, +0.10). Every update requires user confirmation, and *α* = 0.10 plus equal weighting are conceptual defaults awaiting empirical calibration.

[P123] **Rule 2 (Clamping and Re-Normalization, Eqs. 3–4)** maintains normalized weights at cycle *t*. Eq. (3) clamps *w̃_k* = min(1, max[0, *w_k*^(t)^ + *Δw_k*]) and sums *Z* = ∑_(m=1..8) *w̃_m*; Eq. (4) sets *w_k*^(t+1)^ = *w̃_k* / *Z* if *Z* > 10^−6^ and 1/8 otherwise. From any normalized vector (sum = 1.0) under *Δw_k* ∈ [−0.10, +0.10], stability holds because *Z* ≥ 1.0 − 8(0.10) = 0.20 > 0. The 1/8 fallback protects against manual all-zero slider overrides.

[P124] **Rule 3 (Tiered Hard-Filter Fallback and Top-3 Diversity Floor, Eq. 5)** treats Tier-0 constraints (accessibility, *T_max* feasibility, and offline availability when offline) as inviolable. Tier-1 filters relax strictly in order: (1) Crowding → (2) Weather/Shelter → (3) Leg walking distance, and stop at the first level with |*F*| ≥ 1 with an explicit UI notice. If |*F_0*| = 0, routing halts and displays an accessible site overview; if 1 ≤ |*F_0*| < 3, all feasible stops return without padding. Surviving POIs rank by Eq. (5), *S*(*j*) = ∑_(k=1..8) *w_k* × *c_jk* (tie-break: shorter walk, then POI ID). When |*F*| ≥ 3 and the top three share dominant tag *d*(*j*) = `p*` without `serendipitous = True`, CCIM promotes the highest-scoring feasible non-`p*` or serendipitous POI to Slot 3 and shifts rank-3 to Slot 4; otherwise *S*(*j*) order stands and `diversity_slot_unfilled = True` is logged.

[P125] **Rule 4 (Cumulative Multi-Stop Route Time Budget, Eqs. 6–7)** bounds closed-loop routes *R* = (*E*, *j_1*, ..., *j_m*, *E*) from Entrance *E* (*u_0* = *E*) with walk times *τ* and durations *δ*. Eq. (6) enforces *T*(*R*) = ∑_(i=1..m) [*τ*(*u_(i−1)*, *j_i*) + *δ*(*j_i*)] + *τ*(*j_m*, *E*) ≤ *T_max*. Scanning the post-diversity list sequentially from anchor *u* with elapsed *T_used* (initially *u* = *E*, *T_used* = 0), Eq. (7) accepts candidate *c* iff *T_used* + *τ*(*u*, *c*) + *δ*(*c*) + *τ*(*c*, *E*) ≤ *T_max*. Accepted stops update *T_used* ← *T_used* + *τ*(*u*, *c*) + *δ*(*c*) and *u* ← *c*, whereas rejected candidates are skipped so shorter remaining stops are tested.

[P126] 9.2 Hypothetical Six-POI Archaeological Park Worked Example

[P127] This trace is **strictly hypothetical and illustrative** (zero empirical data). Constraints specify a closed loop (*T_max* = 90 min from Entrance *E*) with Tier-0 step-free and offline requirements plus Tier-1 `Moderate` maximum crowding and shade or shelter. In **Step (i)**, ratings `TR = 5, AR = 4, AS = 3, NA = 2, RS = GO = VS = LS = 1` yield Eq. (1) weights *w*^(0)^: `TR = 0.40, AR = 0.30, AS = 0.20, NA = 0.10`, others `0.00` (sum = 1.00). In **Steps (ii)–(iv)**, feasible `P1` Shaded Artisan Workshop (`TR 0.90, AR 0.70, AS 0.30, NA 0.10`; dom `TR`; 25 min; Pass) and `P2` Conservation and Masonry Terrace (`TR 0.85, AR 0.75, AS 0.25, NA 0.20`; dom `TR`; 20 min; Pass) score *S* = 0.640 (Slot 1) and *S* = 0.635 (Slot 2). Feasible `P3` Site Museum Introduction (`TR 0.80, AR 0.45, AS 0.50, NA 0.10`; dom `TR`; 25 min; Pass) scores *S* = 0.565 (Rank 3), and feasible `P4` Epigraphic Gallery (`TR 0.50, AR 0.90, AS 0.40, NA 0.00`; dom `AR`; 20 min; Pass) scores *S* = 0.550 (Rank 4). `P5` Monumental Agora (`TR 0.30, AR 0.60, AS 0.80, NA 0.10, VS 0.90`; 20 min; 0.470) fails Tier-1 (`High` crowd, unsheltered), and `P6` Panoramic Acropolis Path (`TR 0.20, AR 0.40, AS 0.30, NA 0.90`; 30 min; 0.350) fails Tier-0 (non-step-free) and Tier-1. Rule 3 promotes `P4` (`AR`) to Slot 3 and shifts `P3` to Slot 4 (`[P1, P2, P4, P3]`).

[P128] In **Step (v)**, walk times are `E–P1 = 6`, `P1–P2 = 7`, `P2–E = 8`, `P2–P4 = 6`, `P4–E = 5`, `P4–P3 = 3`, and `P3–E = 4` min. Eq. (7) accepts `P1` (`0 + 6 + 25 + 6 = 37 ≤ 90`; *T_used* = 31), `P2` (`31 + 7 + 20 + 8 = 66 ≤ 90`; *T_used* = 58), and `P4` (`58 + 6 + 20 + 5 = 89 ≤ 90`; *T_used* = 84), then skips `P3` (`84 + 3 + 25 + 4 = 116 > 90`) for final route `E → P1 → P2 → P4 → E` (89 min ≤ 90 min). In **Step (vi)**, post-visit *PQ* = +1.75 (≥ 0.0) and *HQ* = +1.50 pair `AR` diary *d* = +1 and GEW `Interest` ring 5/5 (*g* = +1.00 → *Δw_AR* = +0.10) with `TR` diary *d* = −1 and GEW `Disappointment` ring 1/5 (*g* = −0.20 → *Δw_TR* = −0.06). Confirmed clamped *w̃* `[AR = 0.40, TR = 0.34, AS = 0.20, NA = 0.10]` (*Z* = 1.04) re-normalizes to *w*^(1)^ `[AR = 0.3846, TR = 0.3269, AS = 0.1923, NA = 0.0962]` (sum = 1.0000). Next-cycle `P4` affinity rises from 0.5500 to 0.5865 above `P3` at 0.5404.

[P058] 10. Discussion, Limitations, and Conclusion

[P097] 10.1 Deployment Contexts and Archaeological Operational Fit

[P059] Deploying CCIM across heritage venues requires aligning interface pacing and storage with local infrastructure. Shared museum kiosks suit quick walk-up onboarding and exit ratings, whereas augmented-reality tours must balance narration against visual load. Mixed-reality heritage game research shows that cognitive-processing differences shape player behavior and immersion, which indicates that adaptive delivery cannot assume uniform interaction styles (Raptis, Fidas and Avouris 2018). Open-air archaeological parks also face heat, sparse signage, and unstable connectivity, so mobile clients need pre-cached curatorial packs and offline diary storage with deferred synchronization.

[P098] 10.2 Ethical Governance, Privacy, and Fairness

[P093] Longitudinal UX tracking creates specific obligations under the General Data Protection Regulation (GDPR). Linking pre-visit, post-visit, and +24-hour entries requires a persistent key, so CCIM stores random pseudonymous IDs separately from reminder contact tokens during active collection. Once +24-hour linkage closes, contact mappings are deleted to anonymize stored records under explicit retention and withdrawal rules. Because *Religious Seeker* ratings and free-text diaries can disclose beliefs protected under GDPR Article 9, deployments require granular opt-in consent and human de-identification before coding, while declining visitors keep full non-personalized guide access.

[P099] Responsible heritage personalization requires explicit safeguards regarding stereotyping, profile narrowing, and unequal access. Within CCIM, ACUX personas are specified as provisional profiles that visitors can inspect, edit, or reset at any stage rather than fixed demographic categories. Pairing the uniform 1/8 cold-start fallback with the top-three diversity floor (Section 9) is intended to prevent single-persona lock-in on initial routes, though whether these rules measurably mitigate filter-bubble exposure or representational bias for underrepresented audiences remains an empirical question for future audits. Optional GEW terms require local partner review before cross-cultural use, and interfaces should target Web Content Accessibility Guidelines (WCAG) 2.2 Level AA (W3C 2024) with offline support.

[P100] 10.3 Limitations, Future Evaluation, and Conclusion

[P094] As a pre-empirical framework, CCIM has not yet been tested with human participants; route quality, completion times, attrition, and ecological validity remain unverified pending field deployment. Cross-cultural equivalence poses a direct constraint because official University of Geneva GEW documentation currently lists full validated packages with instructions only in English, French, and German, with no validated Greek version available. Greek or multilingual trials therefore require forward–backward translation and psychometric verification beforehand. Voluntary mobile studies also risk self-selection toward digitally confident visitors and selective +24-hour dropout, which could bias longitudinal comparisons unless attrition is modeled explicitly, and involving minors requires GDPR Article 8 parental consent.

[P101] Future multi-site trials should test Research Propositions P1 and P2 via controlled or crossover designs comparing context-filtered CCIM routes against a non-persona static-route baseline. Primary outcomes are post-visit and +24-hour UEQ-S pragmatic and hedonic interface scores, analyzed via mixed-effects models alongside coded micro-diary themes. Sample sizes will be set via pilot-informed power planning from observed UEQ-S variance and +24-hour retention rather than assumed percentage gains. Secondary arms can test whether the optional 20-family GEW adds affective detail without lowering completion rates in collaboration with archaeologists, curators, and HCI researchers.

[P095] This paper introduced Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework extending ACUX and ACUX-R with dynamic socio-cultural matching, tiered situational filtering, and a three-stage UX evaluation protocol. Combining eight-item ACUX onboarding, cumulative route budgeting, unmodified UEQ-S ratings, micro-diaries, and an optional GEW module provides a reproducible specification for archaeological parks and museums. Deterministic rules and a hypothetical six-POI trace establish mathematical consistency prior to software engineering. Preregistered multi-site field trials are now required to evaluate CCIM's empirical UX outcomes, +24-hour retention, and governance safeguards in practice.

[P129] Acknowledgements

[P130] The authors thank Amalia G. Sabiescu, the anonymous reviewer, and the Peer Community In (PCI) Archaeology handling recommender for constructive critiques that improved the methodological specification, comparative positioning, and epistemic framing of this manuscript.

<!-- Post-recommendation PCI Archaeology badge placeholder: Preprint version [X] of this article has been peer-reviewed and recommended by Peer Community In Archaeology (https://doi.org/10.24072/pci.archaeo.[XXXXXX]). -->

[P060] Conflict of interest disclosure

[P061] The authors declare they have no conflict of interest relating to the content of this article.

[P062] Funding

[P063] The authors declare that they have received no specific funding for this study.

[P102] Data, scripts, code, and supplementary information availability

[P103] No empirical datasets were generated or analyzed in this conceptual study. Supplementary File S1 (containing the eight-item ACUX Likert sheet, curatorial tagging schema, deterministic rules, hypothetical six-POI trace, micro-diary prompts, and administration notes) is archived on Zenodo at https://doi.org/10.5281/zenodo.17099756 (Pastrakis, Konstantakis and Caridakis 2026).

[P104] Declaration of Generative AI Use

[P105] Consistent with Section 3 (Materials and Methods), the authors used DeepSeek, Google Gemini, Claude (Anthropic), and Perplexity strictly for author-directed language editing, structural organization, and consistency checks. No generative AI tool was used to generate, fabricate, or alter empirical data, research findings, or any figures or illustrations (Figures 1–2 were manually designed by the authors), and no AI system is an author. The authors verified all claims, citations, equations, and final wording and take full responsibility for the article.

[P064] References

[P065] Almeshari, M, Dowell, J and Nyhan, J (2019) Using personas to model museum visitors. In: *Adjunct Publication of the 27th Conference on User Modeling, Adaptation and Personalization (UMAP '19 Adjunct)*, pp. 401–405. ACM. https://doi.org/10.1145/3314183.3323867

[P066] An, J, Kwak, H, Jung, S, Salminen, J, Admad, M and Jansen, BJ (2018) Imaginary people representing real numbers: Generating personas from online social media data. *ACM Transactions on the Web*, 12(4): Article 27. https://doi.org/10.1145/3265986

[P111] Ardissono, L, Kuflik, T and Petrelli, D (2012) Personalization in cultural heritage: The road travelled and the one ahead. *User Modeling and User-Adapted Interaction*, 22(1–2): 73–99. https://doi.org/10.1007/s11257-011-9104-x

[P117] Bartolini, I, Moscato, V, Pensa, RG, Penta, A, Picariello, A, Sansone, C and Sapino, ML (2016) Recommending multimedia visiting paths in cultural heritage applications. *Multimedia Tools and Applications*, 75(7): 3813–3842. https://doi.org/10.1007/s11042-014-2062-7

[P112] Bitgood, S (2009) Museum fatigue: A critical review. *Visitor Studies*, 12(2): 93–111. https://doi.org/10.1080/10645570903203406

[P067] Bolger, N, Davis, A and Rafaeli, E (2003) Diary methods: Capturing life as it is lived. *Annual Review of Psychology*, 54: 579–616. https://doi.org/10.1146/annurev.psych.54.101601.145030

[P068] Casillo, M, Colace, F, Conte, D, Lombardi, M, Santaniello, D and Valentino, C (2023) Context-aware recommender systems and cultural heritage: A survey. *Journal of Ambient Intelligence and Humanized Computing*, 14(4): 3109–3127. https://doi.org/10.1007/s12652-021-03438-9

[P070] Konstantakis, M (2023) Augmented cultural user experience – ACUX. In: *CHIGREECE 2023: 2nd International Conference of the ACM Greek SIGCHI Chapter*, pp. 1–5. ACM. https://doi.org/10.1145/3609987.3610017

[P113] Konstantakis, M and Caridakis, G (2020) Adding culture to UX: UX research methodologies and applications in cultural heritage. *ACM Journal on Computing and Cultural Heritage*, 13(1): 1–17. https://doi.org/10.1145/3354002

[P071] Konstantakis, M, Christodoulou, Y, Alexandridis, G, Teneketzis, A and Caridakis, G (2022a) ACUX typology: A harmonisation of cultural-visitor typologies for multi-profile classification. *Digital*, 2(3): 365–378. https://doi.org/10.3390/digital2030020

[P106] Konstantakis, M, Christodoulou, Y, Aliprantis, J and Caridakis, G (2022b) ACUX Recommender: A mobile recommendation system for multi-profile cultural visitors based on visiting preferences classification. *Big Data and Cognitive Computing*, 6(4): 144. https://doi.org/10.3390/bdcc6040144

[P072] McKercher, B and du Cros, H (2003) Testing a cultural tourism typology. *International Journal of Tourism Research*, 5(1): 45–58. https://doi.org/10.1002/jtr.417

[P073] Nielsen, L (2013) *Personas – User focused design*. Springer. https://doi.org/10.1007/978-1-4471-4084-9

[P074] Othman, MK, Norman Anuar, N, Barawi, MH, Yahya, ASA-H and Abdul Manaf, AA (2024) A comprehensive user experience analysis of cultural heritage progressive web app using a hybrid UEQ-IPA approach. *ACM Journal on Computing and Cultural Heritage*, 17(2): 1–19. https://doi.org/10.1145/3647998

[P114] Pastrakis, F, Konstantakis, M and Caridakis, G (2026) Supplementary File S1: CCIM conceptual matching and three-stage longitudinal UX protocol. *Zenodo*. https://doi.org/10.5281/zenodo.17099756

[P115] Pavlidis, G (2019) Recommender systems, cultural heritage applications, and the way forward. *Journal of Cultural Heritage*, 35: 183–196. https://doi.org/10.1016/j.culher.2018.06.003

[P075] Raptis, GE, Fidas, C and Avouris, N (2018) Effects of mixed-reality on players' behaviour and immersion in a cultural tourism game: A cognitive processing perspective. *International Journal of Human-Computer Studies*, 114: 69–79. https://doi.org/10.1016/j.ijhcs.2018.02.003

[P076] Royo-Vela, M and Garzón-Paredes, A-R (2023) Effects of heritage on destination image: Multi-method research based on an appraisal approach to emotional response in-situ. *Journal of Heritage Tourism*, 18(4): 531–555. https://doi.org/10.1080/1743873X.2023.2178926

[P118] Ruotsalo, T, Haav, K, Stoyanov, A, Roche, S, Fani, E, Deliai, R, Mäkelä, E, Kauppinen, T and Hyvönen, E (2013) SMARTMUSEUM: A mobile recommender system for the Web of Data. *Web Semantics: Science, Services and Agents on the World Wide Web*, 20: 50–67. https://doi.org/10.1016/j.websem.2013.03.001

[P077] Salminen, J, Guan, KW, Jung, S-G and Jansen, BJ (2022) Use cases for design personas: A systematic review and new frontiers. In: *Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems (CHI '22)*, Article 543, pp. 1–21. ACM. https://doi.org/10.1145/3491102.3517589

[P119] Sansonetti, G, Gasparetti, F, Micarelli, A, Cena, F and Gena, C (2019) Enhancing cultural recommendations through social and linked open data. *User Modeling and User-Adapted Interaction*, 29(1): 121–159. https://doi.org/10.1007/s11257-019-09225-8

[P078] Scherer, KR (2005) What are emotions? And how can they be measured? *Social Science Information*, 44(4): 695–729. https://doi.org/10.1177/0539018405058216

[P079] Scherer, KR, Shuman, V, Fontaine, JJR and Soriano, C (2013) The GRID meets the Wheel: Assessing emotional feeling via self-report. In: Fontaine, JJR, Scherer, KR and Soriano, C (eds.), *Components of emotional meaning: A sourcebook*, pp. 281–298. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199592746.003.0019

[P080] Schrepp, M, Hinderks, A and Thomaschewski, J (2017) Design and evaluation of a short version of the User Experience Questionnaire (UEQ-S). *International Journal of Interactive Multimedia and Artificial Intelligence*, 4(6): 103–108. https://doi.org/10.9781/ijimai.2017.09.001

[P081] van Berkel, N, Ferreira, D and Kostakos, V (2017) The experience sampling method on mobile devices. *ACM Computing Surveys*, 50(6): Article 93, 1–40. https://doi.org/10.1145/3123988

[P082] Vosinakis, S and Koutsabasis, P (2025) Conveying intangible cultural heritage via mixed-reality installations in museums: Reflections from three case studies. In: Liarokapis, F, Shehade, M, Aristidou, A and Chrysanthou, Y (eds.), *Interactive media for cultural heritage*, pp. 3–26. Springer Nature Switzerland. https://doi.org/10.1007/978-3-031-61018-9_1

[P107] World Wide Web Consortium (W3C) (2024) Web Content Accessibility Guidelines (WCAG) 2.2. W3C Recommendation, 12 December 2024. Available at: https://www.w3.org/TR/WCAG22/

## Table 1

| System / Study | Visitor Profiling | Situational Context Filters | Persona Refinement | Route Budget and Diversity | UX and Longitudinal Evaluation |
| --- | --- | --- | --- | --- | --- |
| ACUX-R (Konstantakis et al. 2022b) | Explicit multi-label ACUX typology (≥5 of 40 visual preference icons) | No situational crowding, weather, or time filters in ranking algorithm | Partial* | Proportional POI count allocation; no cumulative multi-stop route time budget or diversity floor | Standalone post-use 26-item UEQ and qualitative discussion |
| SMARTMUSEUM (Ruotsalo et al. 2013) | Semantic Web ontology-based profiles bridging content descriptions and sensor inputs | On-site physical location (GPS, indoor positioning) and visitor motivation | Non-persona (ontology-level profile and query expansion) | Search-result clustering and ontology query expansion | Lab retrieval tests and field usability via modified SUS |
| Multimedia Visiting Path RS (Bartolini et al. 2016) | Explicit questionnaires/social data and implicit viewing logs mapped to multimedia feature-space vectors | Location, route distances, weather/environment, indoor room occupancy/crowding, connectivity | Non-persona (real-time incremental feature-vector updates from viewing logs) | Pre-filtering groups across distinct POIs and post-filtering dynamic indoor/outdoor paths (no cross-persona diversity floor) | Offline MAE/RMSE vs. UPCC/IPCC baselines and NASA-TLX workload survey |
| Cicero (Sansonetti et al. 2019) | Implicit Facebook activity mining enriched with DBpedia/Europeana LOD in a Neo4j social graph (37 categories) | 5 km radius, social friend clusters, scenario time/weather in itinerary trials (no live crowding or accessibility filters) | Non-persona (continuous social-graph updates and gradient-descent parameter tuning) | Multi-stop itineraries inferred from Foursquare trajectories (no enforced diversity floor; LOD fusion lowered diversity) | User studies (N = 50 POI, N = 40 itinerary) measuring nDCG plus single-stage Likert accuracy, novelty, serendipity, diversity |
| CCIM (Proposed, this study) | Explicit 8-item 5-point ACUX Likert self-identification normalized to multi-profile weights (uniform 1/8 fallback) | Tiered hard filters (Tier-0 accessibility, cumulative time budget T_max, offline readiness; Tier-1 crowding, shelter, walking leg) | Closed-loop (proposed): bounded Δw in [−0.10, +0.10] from post-visit/+24h UX feedback, clamped, re-normalized, user-confirmed, plus manual slider override | Greedy cumulative multi-stop route budget and deterministic top-3 diversity floor with ordered fallback rules | Yes (3-stage, pre-empirical): pre-visit ACUX and micro-diary; post-visit and +24h UEQ-S, micro-diaries, and optional standard 20-family GEW |

## Table 2

| UEQ-S Item | Scale | Example in Cultural UX |
| --- | --- | --- |
| Obstructive - Supportive | Pragmatic | Ease of navigating site map |
| Complicated - Easy | Pragmatic | Simplicity of AR interface |
| Inefficient - Efficient | Pragmatic | Speed of recommendations |
| Confusing - Clear | Pragmatic | Clarity of cultural information |
| Boring - Exciting | Hedonic | Engagement with stories |
| Not interesting - Interesting | Hedonic | Relevance to persona |
| Conventional - Inventive | Hedonic | Innovation in delivery |
| Usual - Leading edge | Hedonic | Cutting-edge personalization |
