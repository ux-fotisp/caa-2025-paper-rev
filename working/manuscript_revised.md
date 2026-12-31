# Manuscript mirror

[P001] Culturally Contextualized Intelligent Matching (CCIM): An ACUX-Based Framework for Adaptive Heritage Recommendations and User Experience Evaluation

[P002] Fotios Pastrakis^1,*^, Markos Konstantakis^1^, George Caridakis^1^

[P003] ^1^ Department of Cultural Technology and Communication, University of the Aegean, 81100 Mytilene, Greece, cti24008@ct.aegean.gr, mkonstadakis@aegean.gr, gcari@aegean.gr

[P004] *Corresponding author

[P005] Correspondence: cti24008@ct.aegean.gr

[P006] Abstract

[P007] Cultural heritage environments present diverse visitor profiles and contextual complexities, motivating adaptive systems that support meaningful engagement. This paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework for future empirical application in museums, archaeological parks, and heritage tourism settings. Extending the ACUX typology and ACUX-R recommender—a harmonized multi-profile classification of visitor personas (e.g., Traditionalist, Art Seeker)—CCIM specifies dynamic socio-cultural matching grounded in visitor motivations and appraisal-based perspectives on emotion to prioritize authenticity, relevance, and emotional resonance. To evaluate user experience without overburdening visitors' finite attentional resources, the protocol pairs pre-visit ACUX Likert self-identification and micro-diaries with post-visit and 24-hour delayed administration of the User Experience Questionnaire–Short (UEQ-S), reflective micro-diaries, and an optional Geneva Emotion Wheel (GEW) add-on. This three-stage design captures pragmatic–hedonic evaluations alongside temporally situated reflections with reduced retrospection bias to support iterative refinement. Conceptually, CCIM treats personas as adaptable variables updated through bounded, user-confirmed feedback while reserving empirical effectiveness and ecological validity for multi-site field validation across inclusive cultural heritage applications.

[P008] Keywords: Cultural Heritage, User Experience, Personalization, ACUX Typology, Recommendation Systems, User Personas, Geneva Emotion Wheel, UEQ-S, Micro-Diary, Evaluation Methods

[P009] 1. Introduction

[P010] Archaeological parks, site museums, and broader cultural heritage environments feature diverse visitor profiles and layered spatial contexts that complicate adaptive system design. Although Cultural User Experience (CUX) and context-aware recommender research increasingly incorporate visitor motivations and affective cues (Konstantakis and Caridakis 2020; Casillo et al. 2023), technology-driven heritage guides have historically prioritized spatial routing, proximity, and content-delivery parameters over explicit socio-cultural alignment (Ardissono, Kuflik and Petrelli 2012). Addressing this gap, this paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework for future empirical testing. Building on the ACUX visitor-persona typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023), CCIM connects multi-profile archaeological curation with situational filtering and iterative UX feedback to support relevance and experiential authenticity.

[P011] To assess delivered guidance without imposing excessive cognitive load, the protocol pairs post-visit and +24-hour User Experience Questionnaire–Short (UEQ-S) ratings (Schrepp, Hinderks and Thomaschewski 2017) with brief reflective micro-diaries capturing temporally situated impressions (Bolger, Davis and Rafaeli 2003). The Geneva Emotion Wheel (GEW) serves as an optional, modular add-on at post-visit and follow-up stages to enrich affective granularity and cross-cultural interpretability (Scherer 2005; Scherer et al. 2013). Together, these instruments form a lightweight evaluation sequence aimed at curbing reliance on distant summative recall, while reserving empirical validity for live heritage field trials.

[P012] This study is intentionally delimited to conceptual synthesis, matching specification, and protocol design, stopping short of software implementation or human-subject trials. That boundary supports rigorous analysis across cultural informatics, archaeological computing, human–computer interaction (HCI), and heritage UX research prior to empirical deployment. Subsequent sections present research context (Section 2), materials and methods (Section 3), CUX profiling and context-aware matching (Sections 4–5), optional GEW emotion modeling (Section 6), an archaeological Traditionalist walk-through (Section 7), UEQ-S and micro-diary integration (Section 8), the CCIM framework (Section 9), and discussion, governance, limitations, and conclusion (Section 10).

[P013] 2. Research Context and Rationale

[P014] Cultural heritage environments combine heterogeneous visitor profiles with dense interpretive and spatial contexts. Although Cultural User Experience (CUX) and context-aware recommender literature already address cultural, contextual, and affective dimensions of visitation (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), many location- and content-based heritage recommenders still decouple situational filtering from structured socio-cultural profiling and post-visit UX evaluation (Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019; Casillo et al. 2023). This study therefore extends established CUX foundations into a unified matching-and-evaluation design tailored to heritage settings.

[P015] Building on the ACUX typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023), CCIM structures recommendation logic around weighted cultural personas, situational constraints, and iterative UX feedback to support relevance, authenticity, and interpretive resonance. Complementing the matching layer, its low-burden evaluation protocol pairs UEQ-S screening with brief reflective micro-diaries across three stages (Schrepp, Hinderks and Thomaschewski 2017; Bolger, Davis and Rafaeli 2003). Moving beyond lengthy post-hoc surveys alone, this sequence aims to record pragmatic–hedonic quality alongside evolving reflections while leaving empirical performance open to future field trials.

[P016] Emotionally, the framework draws on appraisal-based theories viewing affect as a multi-componential cognitive–affective process shaping how visitors interpret heritage material (Scherer 2005). Combining concise quantitative scales with brief post-experience narratives therefore records pragmatic–hedonic judgments alongside changing affective appraisals rather than relying purely on delayed recall (Bolger, Davis and Rafaeli 2003).

[P017] Visitor studies research on museum fatigue demonstrates that prolonged exertion, satiation, and information overload deplete finite attentional resources and reduce selectivity across a visit (Bitgood 2009), while mobile experience-sampling reviews show that frequent active prompts increase participant burden and dropout (van Berkel, Ferreira and Kostakos 2017). Heritage interfaces and evaluation instruments must therefore remain concise and paced around natural visit transitions.

[P018] 2.1 Theoretical Contribution and Scope

[P019] This work contributes a conceptual design-and-evaluation framework awaiting empirical testing within culturally adaptive heritage systems. Extending ACUX, ACUX-R, and context-aware recommender research (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), CCIM targets heritage deployments where reliance on static visitor stereotypes, content similarity, or sparse behavioral logs exacerbates first-time visitor cold start and limits adaptive socio-cultural alignment (Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019). Unlike cultural tourism typologies designed for static market segmentation (McKercher and du Cros 2003), CCIM operationalizes personas as adjustable variables coupled to a structured feedback loop for iterative content refinement.

[P020] Integrating UEQ-S and micro-diaries balances analytical utility against respondent burden through an explicit speed-versus-granularity trade-off. The eight-item UEQ-S enables rapid post-visit and delayed screening across pragmatic and hedonic meta-dimensions while sacrificing the finer sub-scales of longer instruments (Schrepp, Hinderks and Thomaschewski 2017). Brief micro-diaries add contextualized qualitative nuance, though active mobile prompting must weigh timely recall against notification fatigue and attrition (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). The GEW therefore remains an optional, modular add-on for post-visit and +24-hour affective probing (Scherer 2005; Scherer et al. 2013), as detailed in Sections 6 and 9.

[P108] 3. Materials and Methods

[P109] This pre-empirical conceptual design study involves no human-subject trials or software deployment; sample sizes for future controlled field studies are reserved for pilot-informed power planning using observed UEQ-S variance and +24-hour retention. Framework formulation drew on a purposive synthesis of peer-reviewed literature across Cultural User Experience (CUX), cultural tourism typologies, heritage recommenders, museum fatigue, appraisal theory, and mobile experience sampling (McKercher and du Cros 2003; Bitgood 2009; Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019; Konstantakis and Caridakis 2020; Casillo et al. 2023). Component selection balanced analytical depth against visitor burden by extending the eight-persona ACUX typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023) while pairing the eight-item UEQ-S (Schrepp, Hinderks and Thomaschewski 2017) with pre-visit, post-visit, and +24-hour micro-diaries (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). To avoid pre-visit fatigue while enabling finer affective probing, the 20-family Geneva Emotion Wheel (GEW) was included strictly as an optional post-visit and +24-hour module (Scherer 2005; Scherer et al. 2013).

[P110] Internal mathematical consistency—spanning five-point Likert normalization, uniform cold-start fallback, hard situational filtering, top-three diversity-floor substitution, and bounded ±0.10 updates—was verified deterministically on a non-empirical six-POI archaeological trace. Complete replicable instruments, curatorial tagging schemas, prompts, and worked calculations are archived in Supplementary File S1 on Zenodo (Pastrakis, Konstantakis and Caridakis 2026). All conceptual rules, equations, and schematic diagrams (Figures 1–2) were manually designed and verified by the authors without AI figure or data generation. Generative AI tools assisted strictly with author-supervised language editing and consistency checks (see Declaration of Generative AI Use).

[P021] 4. Cultural User Experience (CUX) and User-Profiling Foundations

[P022] Visitor motivations and behaviors in cultural heritage tourism exhibit marked heterogeneity shaped by cultural background, prior knowledge, and situational goals. Cultural tourism scholarship distinguishes visitors primarily along the centrality of culture in the decision to visit and the depth of experience sought, ranging from purposeful immersion to incidental encounters (McKercher and du Cros 2003). This variation undermines one-size-fits-all interpretation and motivates adaptive user experience frameworks tailored to differentiated visitor intentions. Integrating culturally grounded profiling therefore helps heritage sites align interpretive depth and routing with diverse audience expectations.

[P023] Visitor interactions with exhibits contribute to shaping an overall user experience that is diverse and multifaceted. This user experience reflects the dynamic relationship between visitors and content, influenced by individual motivations, prior knowledge, and social context. Contemporary research indicates that understanding this experiential complexity benefits from segmenting visitors into personas—fictional yet data-driven representations embodying characteristic behavioral patterns, goals, and preferences. In museum contexts, personas have been constructed around visitor motivations and perceived visit success criteria to inform the design of adaptive heritage experiences (Almeshari, Dowell and Nyhan 2019), providing a structured basis for tailoring content delivery and interaction modalities to distinct visitor groups.

[P024] Cultural User Experience (CUX) frames interaction as deeply embedded in cultural, contextual, and social references rather than solely functional usability (Konstantakis 2023). CUX scholarship examines how cultural background, attitudes, and prior knowledge shape both subjective interpretation and pragmatic engagement with digital heritage systems. Across HCI and cultural informatics, aligning system behaviors and interpretive content with culturally salient expectations is recognized as vital to perceived authenticity and meaningful participation (Konstantakis et al. 2022a; Casillo et al. 2023).

[P025] Persona-driven adaptation operationalizes CUX principles through pathways reflecting visitors' cultural orientations. The ACUX (Augmented Cultural User Experience) typology harmonizes eight visitor profiles—Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, and Leisure Seeker—grounded in the UNESCO Thesaurus (Konstantakis et al. 2022a; Konstantakis 2023). Building on that typology, the mobile ACUX-R recommender infers multi-profile weights from selecting at least five of 40 visiting-preference icons, permits manual slider adjustment, and allocates points of interest proportionally via a static count rule (`DISP_i = ROUNDUP(SCORE_i/100 × p_i, 0)`) (Konstantakis et al. 2022b). Whereas ACUX-R stops at static preference-based allocation, CCIM introduces brief Likert self-identification, hard situational context filters, a top-three diversity floor, and a longitudinal post-visit and +24-hour UX feedback loop.

[P026] Extending ACUX and ACUX-R into CCIM turns personas from static classification outputs into adaptable runtime variables linking profiling, context-filtered matching, and staged evaluation. Narratives, pacing, and information granularity can then respond both to explicit visitor input and to structured post-visit feedback without abandoning human curatorial control.

[P028] 5. User Personas and Context in Intelligent Matching

[P029] Contemporary recommendation systems in cultural heritage and tourism increasingly rely on user profiling to support personalization and contextual relevance. Personas—structured archetypes representing real user segments—help bridge statistical analytics and human-centered design. Data-driven approaches demonstrate how personas generated from online social media data can translate quantitative behavioral statistics into structured user profiles that inform content strategy (An et al. 2018). From a theoretical standpoint, Nielsen (2013) frames the Engaging Perspective of persona creation as a narrative lens enabling design teams to envision user stories and cultivate deeper empathy. Complementing these perspectives, a systematic review by Salminen et al. (2022) documents diverse cross-domain persona use cases—spanning product alignment, communication, and user-centered ideation—that illustrate how teams organize design decisions around distinct user attitudes and goals.

[P030] Heritage audiences differ markedly in the centrality of culture to their visit and the depth of experience they pursue (McKercher and du Cros 2003), making persona-informed adaptation essential in recommender design. ACUX-based approaches map interpretive content to distinct multi-profile affinities such as Traditionalist or Viral Seeker, guiding item selection, narrative register, and information granularity (Konstantakis et al. 2022a, 2022b; Konstantakis 2023). Aligning delivery with cultural orientations and visitor motivations aims to strengthen perceived relevance and authenticity while acknowledging that preferences shift across visits and companions.

[P031] Recent surveys of context-aware recommender systems likewise confirm that incorporating situational inputs—such as location, remaining time, crowding, and social setting—improves personalization responsiveness across heritage venues (Casillo et al. 2023). Synthesizing item attributes with real-time context nonetheless requires socio-cultural framing to remain interpretively coherent rather than merely efficient. Building on that foundation, CCIM pairs situational constraints with weighted ACUX personas and ongoing UX feedback to balance feasibility with experiential resonance. Table 1 contrasts this approach with traditional content-based filtering.

[P033] Table 1 - Comparison of Content-Based Filtering and Context-Aware with Personas

[P034] 6. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension

[P035] Emotions are multi-componential cognitive–affective processes driven by subjective appraisal rather than simple valence ratings, making affective modeling valuable for examining how visitors interpret cultural heritage (Scherer 2005). Within the CCIM framework, the Geneva Emotion Wheel (GEW) serves as an optional, modular add-on rather than a mandatory core instrument. Grounded in appraisal theory, the standard GEW arranges 20 discrete emotion families along two axes—valence and control/power—with five radial intensity circles plus 'None' and 'Other' options (Scherer 2005; Scherer et al. 2013).

[P036] Rather than completing 20 separate ratings, GEW respondents selectively mark the intensity of one experienced emotion or a blend of several families, or select 'None' or 'Other' (Scherer et al. 2013). Even selective scanning of 20 circular labels imposes higher visual and cognitive effort on mobile screens than an eight-item semantic differential scale, risking fatigue if administered across every touchpoint. CCIM therefore reserves the optional GEW add-on strictly for post-visit and +24-hour stages (Figure 2), allowing evaluations to pair affective diagnostics with core UEQ-S and micro-diary data when study goals warrant deeper emotional probing.

[P037] Standard GEW families—such as interest, admiration, pleasure, contentment, and disappointment—can help examine how ACUX-aligned heritage content resonates across weighted personas (Konstantakis et al. 2022a), while 'Other' accommodates domain-specific states such as awe or nostalgia. Empirical studies should assess whether adding the optional GEW enriches interpretive insight without depressing completion rates, and any simplified mobile layout remains an unvalidated adaptation requiring dedicated psychometric testing before operational use.

[P039] 7. ACUX Persona Profiling – Traditionalist Walk-Through

[P040] Persona-grounded profiling structures recommendation relevance around visitors' cultural orientations, motivations, and interpretive expectations. Within the ACUX typology, the Traditionalist exemplifies a visitor drawn to local customs, vernacular history, and quieter experiences beyond headline tourist corridors (Konstantakis et al. 2022a). Consider an illustrative multi-zone open-air archaeological park and adjacent site museum combining a monumental main route with excavated artisan workshops, epigraphic displays, and local conservation and craft narratives.

[P041] In this scenario, Traditionalist-leaning profiling captures affinities for community heritage, preservation practices, local language cues, and less congested zones. Applying CCIM's context filters (Section 9), when a visitor with elevated Traditionalist and Archaeologist weights arrives with 90 minutes available during peak midday crowding, the system down-ranks congested monumental stops and elevates shaded workshop remains, epigraphic case labels, and curator notes on traditional masonry restoration. A secondary diversity slot still surfaces one concise monumental overview so multi-zone spatial orientation and discovery remain intact.

[P042] Empirical heritage research demonstrates the value of tracking cognitive and emotional appraisals across visit stages using questionnaires alongside physiological indicators (Royo-Vela and Garzón-Paredes 2023). Consistent with ACUX's multi-profile model—allowing weighted affinities across personas rather than one fixed label (Konstantakis et al. 2022a)—this walk-through shows how profiling inputs, situational filtering, and post-visit UX feedback iterate toward adapted archaeological content delivery (Figure 1).

[P043] Figure 1 - Profiling to Matching Process (Variables → ACUX Matching → Feedback Loop → Refined Recommendations).

[P044] 8. Integrating UEQ-S and Micro-Diary Evaluation

[P045] Heritage UX evaluation operates in dynamic, distraction-rich settings where situated fatigue can erode survey completion (Section 2). To balance analytical rigor with low burden, CCIM pairs the User Experience Questionnaire–Short (UEQ-S) with brief reflective micro-diaries to evaluate the CCIM-supported mobile recommendation interface and its delivered interpretive guidance—not the underlying heritage site alone. Derived from the 26-item UEQ, the eight-item UEQ-S assesses pragmatic and hedonic quality across two meta-dimensions, trading six granular sub-scales for rapid administration during time-constrained visits (Schrepp, Hinderks and Thomaschewski 2017).

[P046] Complementing UEQ-S, reflective micro-diaries gather short qualitative entries across pre-visit, post-visit, and +24-hour phases to surface evolving interpretive and affective nuances compared with single summative surveys (Bolger, Davis and Rafaeli 2003). Lightweight prompts—such as "What was on your mind before the visit?" or "Describe a memorable moment"—adapt mobile experience sampling principles for active mobile prompting while capping notifications to limit burden and attrition, separating CCIM's three-point sequence from intensive daily sampling (van Berkel, Ferreira and Kostakos 2017). Because no data are collected mid-visit and the +24-hour entry remains retrospective, these prompts attenuate rather than eliminate recall bias. Triangulating thematically coded diaries with UEQ-S scores contextualizes pragmatic–hedonic ratings, leaving ecological validity—how accurately the protocol reflects visitors' natural, unconstrained heritage behavior—untested prior to field trials.

[P047] Pairing rapid UEQ-S screening with brief micro-diaries supports iterative persona refinement between single post-hoc surveys and intrusive continuous tracking. Table 2 maps the unchanged original eight UEQ-S items onto illustrative examples for evaluating CCIM's recommendation interface and interpretive delivery.

[P048] Table 2 - Original UEQ-S Items and Illustrative Cultural UX Examples for the CCIM Recommendation Interface (adapted from Schrepp, Hinderks and Thomaschewski 2017; original eight item pairs unchanged).

[P050] 9. The CCIM Design-and-Evaluation Framework

[P051] This section specifies CCIM as a conceptual design-and-evaluation framework combining a transparent socio-cultural matching mechanism with a three-stage evaluation protocol awaiting empirical testing in heritage settings. Across pre-visit, post-visit, and +24-hour phases, the protocol sequences ACUX profiling and micro-diaries prior to entry, followed by UEQ-S, micro-diaries, and the optional GEW add-on afterward (Figure 2). Intended for mobile deployment, the workflow embeds GDPR-aligned safeguards including data minimization, explicit informed consent, pseudonymization during longitudinal linkage, and user-correctable profiles (Section 10.2).

[P096] Operationalizing CCIM's matching layer proceeds in four transparent, curator-auditable steps. First, visitors rate eight single-item ACUX persona statements on a five-point Likert scale (*rp* from 1, *not at all like me*, to 5, *very much like me*); ratings normalize into a multi-profile weight vector *wp* = (*rp* − 1) / sum(*rk* − 1) across personas *k* = 1 to 8, defaulting to uniform 1/8 weights if all items are rated 1 and permitting direct manual slider override at any point. Second, heritage curators assign each archaeological point of interest (POI) or interpretive narrative normalized ACUX affinity tags *cjp* in [0, 1] alongside situational metadata covering estimated duration, walking distance, shelter, crowding, and offline availability; hard filters exclude candidates violating immediate constraints such as remaining time, accessibility requirements, weather exposure, crowd thresholds, or connectivity limits. Third, surviving candidates are ranked by weighted affinity *S*(*j*) = sum(*wp* × *cjp*) across all eight personas, subject to a diversity floor reserving at least one top-three slot for a secondary persona or serendipitous zone—such as excavated artisan workshops or epigraphic displays beside a monumental route—to counter filter-bubble lock-in. Fourth, post-visit and +24-hour UX feedback triggers optional, user-confirmed weight updates capped at ±0.10 per cycle: low UEQ-S pragmatic scores simplify routing and interface scaffolding without altering cultural affinities, whereas hedonic scores, coded micro-diary themes, and optional GEW appraisals refine narrative depth and persona weights. Supplementary File S1 provides the complete instrument, tagging schema, and worked numerical trace.

[P052] Step 1: Participant Profiling (ACUX Typology): Building on the UNESCO-aligned eight-persona ACUX typology and ACUX-R baseline (Konstantakis et al. 2022a, 2022b), CCIM replaces icon-only initialization with an eight-item, five-point Likert self-identification sheet (Supplementary File S1) whose normalized weights visitors can inspect and override directly.

[P053] Step 2: UX Instruments: Consistent with Figure 2, pre-visit administration includes only ACUX Likert self-identification and a micro-diary prompt. Post-visit and +24-hour stages apply the eight-item UEQ-S targeting the CCIM recommendation interface and delivered interpretive guidance (Schrepp, Hinderks and Thomaschewski 2017), paired optionally with the standard 20-family GEW allowing selective intensity marking plus 'None' and 'Other' (Scherer 2005; Scherer et al. 2013). Any simplified mobile GEW variant requires dedicated psychometric validation before deployment. Completion-time and attrition estimates should be established in future pilot testing.

[P054] Step 3: Micro-Diary Study Design: Brief reflective entries span pre-visit ("What influenced your choices?"), post-visit ("What impressions stayed?"), and +24-hour ("What stands out now?") checkpoints via paced active mobile prompting designed to moderate notification burden (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017).

[P055] Step 4: Data Collection and Analysis (Future Work): Planned empirical analysis integrates UEQ-S modeling, micro-diary thematic coding, optional GEW mapping, and ACUX triangulation. Rather than presuming numeric targets before pilot data exist, two directional Research Propositions guide future evaluation: (P1) context-filtered, CCIM-refined recommendations will yield higher post-visit and +24-hour UEQ-S pragmatic and hedonic scores than a non-persona static baseline; and (P2) triangulating three-stage micro-diaries with UEQ-S will identify interpretive and affective nuances not surfaced by UEQ-S ratings alone.

[P056] Two recent heritage studies clarify CCIM's complementary positioning and design inputs. From the evaluation by Othman et al. (2024) of a cultural heritage progressive web app (N = 239) using a hybrid full UEQ and Importance–Performance Analysis (IPA), CCIM retains the value of pairing structured UX diagnostics with actionable prioritization while compressing the survey instrument to UEQ-S plus micro-diaries to lower mobile visit burden. Similarly, three museum mixed-reality case studies for intangible cultural heritage reported by Vosinakis and Koutsabasis (2025) inform how adaptive interpretive layers can operate alongside spatial exhibits and curatorial workflows, illustrating concrete environments—alongside the archaeological park scenario in Section 7—where CCIM's matching and evaluation cycle can later be embedded.

[P057] Figure 2 - CCIM Methodology: Pre-Visit (ACUX Likert affinity ratings and Micro-Diary only), Post-Visit and +24h (UEQ-S, Micro-Diary, and optional standard GEW), analysis, and recommendation adaptation.

[P058] 10. Discussion, Limitations, and Conclusion

[P097] 10.1 Deployment Contexts and Archaeological Operational Fit

[P059] Operationalizing CCIM across heritage venues requires adapting both interface pacing and technical architecture to local infrastructure. Shared kiosks in high-throughput site museums favor rapid walk-up profiling and brief immediate ratings, whereas augmented and mixed-reality tours must coordinate adaptive narration with visitors' cognitive load. Empirical work on mixed-reality heritage games shows that individual differences in cognitive processing shape players' behavior and immersion, underscoring why adaptive delivery cannot rest on uniform interaction assumptions (Raptis, Fidas and Avouris 2018). Open-air archaeological parks and rural sites add further constraints—uneven signage, weather exposure, and intermittent cellular coverage—requiring local caching, pre-loaded curatorial packs, and offline-first diary capture with deferred synchronization so guidance degrades gracefully without continuous connectivity.

[P098] 10.2 Ethical Governance, Privacy, and Fairness

[P093] Longitudinal profiling raises substantive privacy and data-governance obligations under the General Data Protection Regulation (GDPR). Because linking pre-visit, post-visit, and +24-hour entries requires a persistent identifier, CCIM specifies pseudonymous study IDs stored separately from contact tokens rather than claiming true anonymization during active data collection; datasets should be anonymized after linkage where research designs permit, with explicit retention limits and straightforward withdrawal or deletion controls. Because *Religious Seeker* affinities and open-ended micro-diary entries may reveal sensitive beliefs or personal circumstances potentially engaging GDPR Article 9 special-category protections, deployments require explicit, granular consent, minimal free-text guidance, and clear human-oversight procedures for de-identification prior to qualitative coding. Visitors who decline profiling or longitudinal follow-up must retain full access to a non-personalized site guide so participation remains genuinely voluntary.

[P099] Equitable adaptation equally demands safeguards against stereotyping, homogenization, and access barriers. ACUX personas function strictly as fluid, user-correctable hypotheses rather than fixed demographic labels, allowing visitors to inspect, edit, or reset normalized weights at any stage. Pairing cold-start uniform fallback weights with the top-three diversity floor (Section 9) counters filter-bubble lock-in and reduces disadvantage for first-time or underrepresented audiences whose preferences depart from curator defaults. Because appraisal-based emotion categories may reflect uneven cultural norms, optional GEW deployments should be reviewed locally with heritage partners before interpretation. Finally, mobile and kiosk interfaces should target Web Content Accessibility Guidelines (WCAG) 2.2 Level AA conformance (W3C 2024) alongside offline-capable workflows so sensory, motor, or connectivity disparities do not exclude visitors.

[P100] 10.3 Limitations, Future Evaluation, and Conclusion

[P094] As a pre-empirical contribution, CCIM has not undergone human-subject field trials; its matching effectiveness, completion rates, attrition dynamics, and ecological validity remain untested pending live deployment. Cross-cultural translation and measurement equivalence pose immediate methodological risks because official University of Geneva GEW documentation currently lists full validated packages with instructions only in English, French, and German, with no validated Greek instrument yet available, requiring forward–backward translation and psychometric verification before Greek or multilingual trials. Voluntary mobile studies also face self-selection toward digitally confident visitors and selective +24-hour dropout, potentially biasing post-visit comparisons unless attrition is tracked transparently. Furthermore, involving minors requires dedicated parental-consent workflows aligned with GDPR Article 8 and age-appropriate assent language rather than adult self-report assumptions.

[P101] To test Research Propositions P1 and P2 rigorously, future multi-site studies should adopt controlled or crossover designs comparing context-filtered CCIM recommendations against a non-persona, static-route comparator across diverse archaeological and museum cohorts. Post-visit and +24-hour UEQ-S pragmatic and hedonic scores targeting the recommendation interface should serve as primary quantitative outcomes, analyzed via mixed-effects modeling alongside systematically coded micro-diary themes, with target sample sizes established through pilot-informed power planning based on observed variance and +24-hour retention rather than assumed effect percentages. Secondary arms can evaluate whether the optional standard GEW deepens affective insight without elevating dropout, while grounding iterative refinement in collaboration among archaeologists, museum curators, and HCI researchers.

[P095] In conclusion, this paper presents Culturally Contextualized Intelligent Matching (CCIM) as a conceptual design-and-evaluation framework extending the ACUX typology and ACUX-R recommender with explicit socio-cultural matching, situational filtering, and a low-burden three-stage evaluation protocol. Pairing eight-item UEQ-S screening with reflective micro-diaries and an optional GEW add-on provides a transparent, ethically governed blueprint for archaeological and museum adaptation. Realizing its value now depends on inclusive, preregistered field trials that examine both interpretive utility and visitor-centered safeguards in practice.

[P060] Conflict of interest disclosure

[P061] The authors have no competing interests to declare.

[P062] Funding

[P063] The authors declare that they have received no specific funding for this study.

[P102] Data Accessibility Statement

[P103] No empirical datasets were generated or analyzed in this conceptual study. All conceptual protocol materials—including the eight-item ACUX Likert self-identification sheet, tagging schema, worked numerical trace, micro-diary prompts, and instrument administration notes—are provided in Supplementary File S1 accompanying this submission.

[P104] Declaration of Generative AI Use

[P105] During the preparation and revision of this manuscript, the authors used ChatGPT, Claude, DeepSeek, and Google Antigravity/Gemini strictly as author-directed assistive tools for language refinement, structural organization, and revision-audit checks. No generative AI tool was used to generate, fabricate, or alter empirical data or research findings, and no AI system is listed as an author. All conceptual claims, citations, technical specifications, and final wording were verified and approved by the authors, who take full responsibility for the published work.

[P064] References

[P065] Almeshari, M, Dowell, J and Nyhan, J (2019) Using personas to model museum visitors. In: *Adjunct Publication of the 27th Conference on User Modeling, Adaptation and Personalization (UMAP '19 Adjunct)*, pp. 401–405. ACM. https://doi.org/10.1145/3314183.3323867

[P066] An, J, Kwak, H, Jung, S, Salminen, J, Admad, M and Jansen, BJ (2018) Imaginary people representing real numbers: Generating personas from online social media data. *ACM Transactions on the Web*, 12(4): Article 27. https://doi.org/10.1145/3265986

[P111] Ardissono, L, Kuflik, T and Petrelli, D (2012) Personalization in cultural heritage: The road travelled and the one ahead. *User Modeling and User-Adapted Interaction*, 22(1–2): 73–99. https://doi.org/10.1007/s11257-011-9104-x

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

[P114] Pastrakis, F, Konstantakis, M and Caridakis, G (2026) Supplementary File S1: CCIM conceptual matching and three-stage longitudinal UX protocol. *Zenodo*. https://doi.org/10.5281/zenodo.XXXXXXX

[P115] Pavlidis, G (2019) Recommender systems, cultural heritage applications, and the way forward. *Journal of Cultural Heritage*, 35: 183–196. https://doi.org/10.1016/j.culher.2018.06.003

[P075] Raptis, GE, Fidas, C and Avouris, N (2018) Effects of mixed-reality on players' behaviour and immersion in a cultural tourism game: A cognitive processing perspective. *International Journal of Human-Computer Studies*, 114: 69–79. https://doi.org/10.1016/j.ijhcs.2018.02.003

[P076] Royo-Vela, M and Garzón-Paredes, A-R (2023) Effects of heritage on destination image: Multi-method research based on an appraisal approach to emotional response in-situ. *Journal of Heritage Tourism*, 18(4): 531–555. https://doi.org/10.1080/1743873X.2023.2178926

[P077] Salminen, J, Guan, KW, Jung, S-G and Jansen, BJ (2022) Use cases for design personas: A systematic review and new frontiers. In: *Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems (CHI '22)*, Article 543, pp. 1–21. ACM. https://doi.org/10.1145/3491102.3517589

[P078] Scherer, KR (2005) What are emotions? And how can they be measured? *Social Science Information*, 44(4): 695–729. https://doi.org/10.1177/0539018405058216

[P079] Scherer, KR, Shuman, V, Fontaine, JJR and Soriano, C (2013) The GRID meets the Wheel: Assessing emotional feeling via self-report. In: Fontaine, JJR, Scherer, KR and Soriano, C (eds.), *Components of emotional meaning: A sourcebook*, pp. 281–298. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199592746.003.0019

[P080] Schrepp, M, Hinderks, A and Thomaschewski, J (2017) Design and evaluation of a short version of the User Experience Questionnaire (UEQ-S). *International Journal of Interactive Multimedia and Artificial Intelligence*, 4(6): 103–108. https://doi.org/10.9781/ijimai.2017.09.001

[P081] van Berkel, N, Ferreira, D and Kostakos, V (2017) The experience sampling method on mobile devices. *ACM Computing Surveys*, 50(6): Article 93, 1–40. https://doi.org/10.1145/3123988

[P082] Vosinakis, S and Koutsabasis, P (2025) Conveying intangible cultural heritage via mixed-reality installations in museums: Reflections from three case studies. In: Liarokapis, F, Shehade, M, Aristidou, A and Chrysanthou, Y (eds.), *Interactive media for cultural heritage*, pp. 3–26. Springer Nature Switzerland. https://doi.org/10.1007/978-3-031-61018-9_1

[P107] World Wide Web Consortium (W3C) (2024) Web Content Accessibility Guidelines (WCAG) 2.2. W3C Recommendation, 12 December 2024. Available at: https://www.w3.org/TR/WCAG22/

## Table 1

| Aspect | Content-Based Filtering | Context-Aware with Personas |
| --- | --- | --- |
| Focus | Item attributes (e.g., keywords) | Situational factors + cultural profiles |
| Example | Recommending similar artifacts | Adapting to Traditionalist's preference for authenticity |
| Advantage | Simple matching | Intended emotional resonance |
| Limitation | Limited use of current user state | Requires ongoing profile/context data and content curation |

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
