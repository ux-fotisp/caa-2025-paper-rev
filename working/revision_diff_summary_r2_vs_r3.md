# Revision Diff Summary (JCAA Resubmission Review)

- **Baseline:** `working/manuscript_revised_r2.md`
- **Revised:** `working/manuscript_revised.md`
- **Paragraphs modified:** 48 | **Added:** 23 | **Removed:** 10
- **Raw Markdown word delta:** 5,025 -> 6,097 (+1,072)

## Paragraph-Level Changes

### `[P001]` MODIFIED
```diff
@@ -1 +1 @@
-Culturally Contextualized Intelligent Matching: User Profiling Analysis and Model Development based on ACUX typology for Matching Personas and Evaluation of User Experience
+Culturally Contextualized Intelligent Matching (CCIM): An ACUX-Based Framework for Adaptive Heritage Recommendations and User Experience Evaluation
```

### `[P007]` MODIFIED
```diff
@@ -1 +1 @@
-Cultural heritage environments present diverse visitor profiles and contextual complexities, motivating adaptive systems that support meaningful engagement. This paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework for future empirical application in museums, archaeological parks, and heritage tourism settings. Extending the ACUX typology and ACUX-R recommender—a harmonized multi-profile classification of visitor personas (e.g., Traditionalist, Art Seeker)—CCIM specifies dynamic socio-cultural matching grounded in visitor motivations and appraisal-based perspectives on emotion to prioritize authenticity, relevance, and emotional resonance. To evaluate user experience without overburdening visitors' finite attentional resources, the protocol pairs pre-visit ACUX Likert self-identification and micro-diaries with post-visit and 24-hour delayed administration of the User Experience Questionnaire–Short (UEQ-S), reflective micro-diaries, and an optional Geneva Emotion Wheel (GEW) add-on. This three-stage design captures pragmatic–hedonic evaluations alongside temporally situated reflections with reduced retrospection bias to support iterative refinement. Conceptually, CCIM treats personas as adaptable variables updated through bounded, user-confirmed feedback while reserving empirical effectiveness and ecological validity for multi-site field validation across inclusive cultural heritage applications.
+Cultural heritage venues serve visitors with varied motivations and physical constraints that call for adaptive digital guidance. This paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework extending the ACUX typology and ACUX-R recommender for archaeological parks and museums. Grounded in visitor-motivation research and appraisal emotion theory, CCIM pairs multi-profile cultural matching with tiered situational filters and a low-burden longitudinal UX protocol across pre-visit, post-visit, and +24-hour stages. Before entry, visitors complete an eight-item ACUX Likert sheet and one micro-diary prompt; post-visit and +24-hour checkpoints administer the eight-item User Experience Questionnaire–Short (UEQ-S), micro-diaries, and an optional 20-family Geneva Emotion Wheel (GEW) module. This schedule pairs pragmatic and hedonic interface ratings with immediate and next-day written reflections rather than single exit surveys alone. Persona weights change only via ±0.10 updates confirmed by the visitor, while empirical UX effects, recall-bias properties, and ecological validity await multi-site field trials.
```

### `[P010]` MODIFIED
```diff
@@ -1 +1 @@
-Archaeological parks, site museums, and broader cultural heritage environments feature diverse visitor profiles and layered spatial contexts that complicate adaptive system design. Some operational heritage personalization tools emphasize functional efficiency over dynamic socio-cultural and affective alignment, leaving interpretive narratives unevenly matched to audience interests. Addressing this gap, this paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework for future empirical testing. Building on the ACUX visitor-persona typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023), CCIM connects multi-profile archaeological curation with situational filtering and iterative UX feedback to support relevance and experiential authenticity.
+Archaeological parks and site museums accommodate heterogeneous audiences across physically constrained spaces. Although Cultural User Experience (CUX) and context-aware recommender research increasingly incorporate visitor motivations and affective cues (Konstantakis and Caridakis 2020; Casillo et al. 2023), technology-driven heritage guides have historically prioritized spatial routing, proximity, and content-delivery parameters over explicit socio-cultural alignment (Ardissono, Kuflik and Petrelli 2012). Addressing this separation, this paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework extending the ACUX typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023). CCIM couples multi-profile curation with tiered situational filters and staged UX feedback.
```

### `[P011]` MODIFIED
```diff
@@ -1 +1 @@
-To assess delivered guidance without imposing excessive cognitive load, the protocol pairs post-visit and +24-hour User Experience Questionnaire–Short (UEQ-S) ratings (Schrepp, Hinderks and Thomaschewski 2017) with brief reflective micro-diaries capturing temporally situated impressions (Bolger, Davis and Rafaeli 2003). The Geneva Emotion Wheel (GEW) serves as an optional, modular add-on at post-visit and follow-up stages to enrich affective granularity and cross-cultural interpretability (Scherer 2005; Scherer et al. 2013). Together, these instruments form a lightweight evaluation sequence aimed at curbing reliance on distant summative recall, while reserving empirical validity for live heritage field trials.
+To evaluate delivered guidance with low respondent burden, the protocol pairs post-visit and +24-hour UEQ-S ratings (Schrepp, Hinderks and Thomaschewski 2017) with short micro-diaries (Bolger, Davis and Rafaeli 2003). At post-visit and +24-hour checkpoints, the 20-family GEW is offered as an optional module for discrete affective reporting (Scherer 2005; Scherer et al. 2013). These instruments record immediate and next-day appraisals without mid-visit prompts. Whether this schedule improves sensitivity over single exit surveys requires empirical testing.
```

### `[P012]` MODIFIED
```diff
@@ -1 +1 @@
-This study is intentionally delimited to conceptual synthesis, matching specification, and protocol design, stopping short of software implementation or human-subject trials. That boundary supports rigorous analysis across cultural informatics, archaeological computing, human–computer interaction (HCI), and heritage UX research prior to empirical deployment. Subsequent sections present research context (Section 2), CUX profiling and context-aware matching (Sections 3–4), optional GEW emotion modeling (Section 5), an archaeological Traditionalist walk-through (Section 6), UEQ-S and micro-diary integration (Section 7), the CCIM framework (Section 8), and discussion, governance, limitations, and conclusion (Section 9).
+This article is delimited to conceptual synthesis, deterministic rule specification, and protocol design without software deployment or human-subject data. Specifying mathematical rules and instruments upfront establishes a falsifiable baseline for archaeological computing and human–computer interaction (HCI) trials. Subsequent sections cover research rationale (Section 2), methods (Section 3), CUX profiling and context-aware recommenders (Sections 4–5), optional GEW modeling (Section 6), a Traditionalist walk-through (Section 7), UEQ-S and micro-diaries (Section 8), the CCIM framework and worked trace (Section 9), and deployment, governance, and limitations (Section 10).
```

### `[P014]` MODIFIED
```diff
@@ -1 +1 @@
-Cultural heritage environments combine heterogeneous visitor profiles with dense interpretive and spatial contexts. Although Cultural User Experience (CUX) and context-aware recommender literature already address cultural, contextual, and affective dimensions of visitation (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), some deployed systems may still emphasize functional routing over dynamic socio-cultural alignment. This study therefore extends established CUX foundations into a unified matching-and-evaluation design tailored to heritage settings.
+Heritage sites combine diverse visitor backgrounds with constrained physical layouts. Although Cultural User Experience (CUX) and context-aware recommender literature already address cultural, contextual, and affective dimensions of visitation (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), many location- and content-based heritage recommenders still decouple situational filtering from structured socio-cultural profiling and post-visit UX evaluation (Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019; Casillo et al. 2023). Visitors consequently often receive static thematic tours or proximity-driven routes detached from longitudinal UX assessment. CCIM addresses that gap by linking persona-weighted routing directly to staged post-visit evaluation.
```

### `[P015]` MODIFIED
```diff
@@ -1 +1 @@
-Building on the ACUX typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023), CCIM structures recommendation logic around weighted cultural personas, situational constraints, and iterative UX feedback to support relevance, authenticity, and interpretive resonance. Complementing the matching layer, its low-burden evaluation protocol pairs UEQ-S screening with brief reflective micro-diaries across three stages (Schrepp, Hinderks and Thomaschewski 2017; Bolger, Davis and Rafaeli 2003). Moving beyond lengthy post-hoc surveys alone, this sequence aims to record pragmatic–hedonic quality alongside evolving reflections while leaving empirical performance open to future field trials.
+Extending ACUX and ACUX-R (Konstantakis et al. 2022a, 2022b; Konstantakis 2023), CCIM models visitor interests as normalized multi-profile weights constrained by on-site feasibility and updated via post-visit feedback. Its evaluation layer draws on appraisal theory, where emotion reflects cognitive evaluation of event relevance rather than valence alone (Scherer 2005). Pairing eight-item UEQ-S ratings with pre-visit, post-visit, and +24-hour micro-diaries separates interface usability diagnostics from cultural content preferences (Schrepp, Hinderks and Thomaschewski 2017; Bolger, Davis and Rafaeli 2003). Technical navigation friction therefore triggers interface simplification rather than distorting cultural persona weights.
```

### `[P016]` REMOVED
- **Original:** Emotionally, the framework draws on appraisal-based theories viewing affect as a multi-componential cognitive–affective process shaping how visitors interpret heritage material (Scherer 2005). Combining concise quantitative scales with brief post-experience narratives therefore records pragmatic–hedonic judgments alongside changing affective appraisals rather than relying purely on delayed recall (Bolger, Davis and Rafaeli 2003).

### `[P017]` MODIFIED
```diff
@@ -1 +1 @@
-Workplace HCI research demonstrates that individuals routinely interrupt ongoing tasks alongside external distractions (Dabbish, Mark and González 2011). Used strictly as a motivating analogy, this pattern may resemble situated visitor fatigue and mobile interruptions in busy museums and archaeological sites. Heritage interfaces and evaluation instruments must consequently remain lightweight and paced to accommodate attentional limits during visitation.
+Visitor studies research on museum fatigue demonstrates that prolonged exertion, satiation, and information overload deplete finite attentional resources and reduce selectivity across a visit (Bitgood 2009), while mobile experience-sampling reviews show that frequent active prompts increase participant burden and dropout (van Berkel, Ferreira and Kostakos 2017). Heritage interfaces and evaluation instruments must therefore remain concise and paced around natural visit transitions.
```

### `[P019]` MODIFIED
```diff
@@ -1 +1 @@
-This work contributes a conceptual design-and-evaluation framework awaiting empirical testing within culturally adaptive heritage systems. Grounded in ACUX, ACUX-R, and context-aware recommender research (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), CCIM addresses settings where systems rely mainly on demographic or behavioral filtering rather than dynamic socio-cultural alignment. Unlike cultural tourism typologies designed for static market segmentation (McKercher and du Cros 2003), CCIM operationalizes personas as adjustable variables coupled to a structured feedback loop for iterative content refinement.
+This study contributes a conceptual design-and-evaluation framework for culturally adaptive heritage guidance. Extending ACUX, ACUX-R, and context-aware recommender research (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), CCIM targets heritage deployments where reliance on static visitor stereotypes, content similarity, or sparse behavioral logs exacerbates first-time visitor cold start and limits adaptive socio-cultural alignment (Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019). Unlike tourism typologies built for static market segmentation (McKercher and du Cros 2003), CCIM specifies persona weights as inspectable runtime variables linked to post-visit feedback. Empirical gains over static baselines remain open to controlled testing.
```

### `[P020]` MODIFIED
```diff
@@ -1 +1 @@
-Integrating UEQ-S and micro-diaries balances analytical utility against respondent burden through an explicit speed-versus-granularity trade-off. The eight-item UEQ-S enables rapid post-visit and delayed screening across pragmatic and hedonic meta-dimensions while sacrificing the finer sub-scales of longer instruments (Schrepp, Hinderks and Thomaschewski 2017). Brief micro-diaries add contextualized qualitative nuance, though active mobile prompting must weigh timely recall against notification fatigue and attrition (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). The GEW therefore remains an optional, modular add-on for post-visit and +24-hour affective probing (Scherer 2005; Scherer et al. 2013), as detailed in Sections 5 and 7.
+Combining UEQ-S with micro-diaries reflects a deliberate trade-off between diagnostic detail and respondent effort. The eight-item UEQ-S enables quick post-visit and +24-hour screening of pragmatic and hedonic quality in place of the six sub-scales of the 26-item UEQ (Schrepp, Hinderks and Thomaschewski 2017). Brief micro-diaries supply qualitative context under capped mobile notifications (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). The 20-family GEW is therefore reserved as an optional post-visit and +24-hour module (Scherer 2005; Scherer et al. 2013; Sections 6 and 9).
```

### `[P021]` MODIFIED
```diff
@@ -1 +1 @@
-3. Cultural User Experience (CUX) and User-Profiling Foundations
+4. Cultural User Experience (CUX) and User-Profiling Foundations
```

### `[P022]` MODIFIED
```diff
@@ -1 +1 @@
-Visitor motivations and behaviors in cultural heritage tourism exhibit marked heterogeneity shaped by cultural background, prior knowledge, and situational goals. Cultural tourism scholarship distinguishes visitors primarily along the centrality of culture in the decision to visit and the depth of experience sought, ranging from purposeful immersion to incidental encounters (McKercher and du Cros 2003). This variation undermines one-size-fits-all interpretation and motivates adaptive user experience frameworks tailored to differentiated visitor intentions. Integrating culturally grounded profiling therefore helps heritage sites align interpretive depth and routing with diverse audience expectations.
+Heritage visitors differ in prior knowledge, trip goals, and cultural expectations. Cultural tourism research classifies audiences along the centrality of culture to visit motivation and the depth of engagement sought, from purposeful study to casual sightseeing (McKercher and du Cros 2003). Museum UX research translates this variation into personas built around visitor motivations and visit-success criteria to guide adaptive content design (Almeshari, Dowell and Nyhan 2019). Fixed single-label personas, however, can miss mixed interests when visitors combine specialist curiosity with leisure goals.
```

### `[P023]` REMOVED
- **Original:** Visitor interactions with exhibits contribute to shaping an overall user experience that is diverse and multifaceted. This user experience reflects the dynamic relationship between visitors and content, influenced by individual motivations, prior knowledge, and social context. Contemporary research indicates that understanding this experiential complexity benefits from segmenting visitors into personas—fictional yet data-driven representations embodying characteristic behavioral patterns, goals, and preferences. In museum contexts, personas have been constructed around visitor motivations and perceived visit success criteria to inform the design of adaptive heritage experiences (Almeshari, Dowell and Nyhan 2019), providing a structured basis for tailoring content delivery and interaction modalities to distinct visitor groups.

### `[P024]` MODIFIED
```diff
@@ -1 +1 @@
-Cultural User Experience (CUX) frames interaction as deeply embedded in cultural, contextual, and social references rather than solely functional usability (Konstantakis 2023). CUX scholarship examines how cultural background, attitudes, and prior knowledge shape both subjective interpretation and pragmatic engagement with digital heritage systems. Across HCI and cultural informatics, aligning system behaviors and interpretive content with culturally salient expectations is recognized as vital to perceived authenticity and meaningful participation (Konstantakis et al. 2022a; Casillo et al. 2023).
+Cultural User Experience (CUX) situates digital interaction within cultural, social, and spatial context rather than task efficiency alone (Konstantakis 2023). CUX studies examine how visitors' backgrounds and expectations shape both usability judgments and historical interpretation. Matching narrative framing to cultural orientation supports perceived relevance in digital heritage guides (Konstantakis et al. 2022a; Casillo et al. 2023). Operationalizing CUX nevertheless requires transparent profile weights that curators can tag consistently across collections.
```

### `[P025]` MODIFIED
```diff
@@ -1 +1 @@
-Persona-driven adaptation operationalizes CUX principles through pathways reflecting visitors' cultural orientations. The ACUX (Augmented Cultural User Experience) typology harmonizes eight visitor profiles—Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, and Leisure Seeker—grounded in the UNESCO Thesaurus (Konstantakis et al. 2022a; Konstantakis 2023). Building on that typology, the mobile ACUX-R recommender infers multi-profile weights from selecting at least five of 40 visiting-preference icons, permits manual slider adjustment, and allocates points of interest proportionally via a static count rule (`DISP_i = ROUNDUP(SCORE_i/100 × p_i, 0)`) (Konstantakis et al. 2022b). Whereas ACUX-R stops at static preference-based allocation, CCIM introduces brief Likert self-identification, hard situational context filters, a top-three diversity floor, and a longitudinal post-visit and +24-hour UX feedback loop.
+The Augmented Cultural User Experience (ACUX) typology harmonizes eight UNESCO-aligned visitor profiles: Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, and Leisure Seeker (Konstantakis et al. 2022a; Konstantakis 2023). Building on ACUX, the mobile ACUX-R recommender derives multi-profile scores from at least five of 40 preference icons, permits manual slider edits, and allocates POIs via `DISP_i = ROUNDUP(SCORE_i/100 × p_i, 0)` (Konstantakis et al. 2022b). ACUX-R, however, excludes crowding, weather, and cumulative route-budget filters and uses single-stage post-use evaluation. CCIM extends ACUX-R into revisable runtime weights linked to eight-item Likert onboarding, tiered context filters, a top-three diversity floor, and staged post-visit feedback under curatorial control.
```

### `[P026]` REMOVED
- **Original:** Extending ACUX and ACUX-R into CCIM turns personas from static classification outputs into adaptable runtime variables linking profiling, context-filtered matching, and staged evaluation. Narratives, pacing, and information granularity can then respond both to explicit visitor input and to structured post-visit feedback without abandoning human curatorial control.

### `[P028]` MODIFIED
```diff
@@ -1 +1 @@
-4. User Personas and Context in Intelligent Matching
+5. User Personas and Context in Intelligent Matching
```

### `[P029]` MODIFIED
```diff
@@ -1 +1 @@
-Contemporary recommendation systems in cultural heritage and tourism increasingly rely on user profiling to support personalization and contextual relevance. Personas—structured archetypes representing real user segments—help bridge statistical analytics and human-centered design. Data-driven approaches demonstrate how personas generated from online social media data can translate quantitative behavioral statistics into structured user profiles that inform content strategy (An et al. 2018). From a theoretical standpoint, Nielsen (2013) frames the Engaging Perspective of persona creation as a narrative lens enabling design teams to envision user stories and cultivate deeper empathy. Complementing these perspectives, a systematic review by Salminen et al. (2022) documents diverse cross-domain persona use cases—spanning product alignment, communication, and user-centered ideation—that illustrate how teams organize design decisions around distinct user attitudes and goals.
+Personas link behavioral analytics with human-centered design in recommender systems. Social media studies show that interaction logs can be distilled into quantitative persona profiles for content targeting (An et al. 2018). Complementing statistical construction, Nielsen (2013) outlines the Engaging Perspective of persona design, where narrative descriptions help design teams reason about concrete user situations. A systematic review by Salminen et al. (2022) further documents persona applications across product design, communication, and ideation.
```

### `[P030]` REMOVED
- **Original:** Heritage audiences differ markedly in the centrality of culture to their visit and the depth of experience they pursue (McKercher and du Cros 2003), making persona-informed adaptation essential in recommender design. ACUX-based approaches map interpretive content to distinct multi-profile affinities such as Traditionalist or Viral Seeker, guiding item selection, narrative register, and information granularity (Konstantakis et al. 2022a, 2022b; Konstantakis 2023). Aligning delivery with cultural orientations and visitor motivations aims to strengthen perceived relevance and authenticity while acknowledging that preferences shift across visits and companions.

### `[P031]` MODIFIED
```diff
@@ -1 +1 @@
-Recent surveys of context-aware recommender systems likewise confirm that incorporating situational inputs—such as location, remaining time, crowding, and social setting—improves personalization responsiveness across heritage venues (Casillo et al. 2023). Synthesizing item attributes with real-time context nonetheless requires socio-cultural framing to remain interpretively coherent rather than merely efficient. Building on that foundation, CCIM pairs situational constraints with weighted ACUX personas and ongoing UX feedback to balance feasibility with experiential resonance. Table 1 contrasts this approach with traditional content-based filtering.
+Because cultural centrality and desired depth vary across visitors and companions (McKercher and du Cros 2003), ACUX assigns continuous multi-profile weights across eight cultural orientations to guide stop selection and narrative detail (Konstantakis et al. 2022a, 2022b; Konstantakis 2023). Surveys of context-aware heritage recommenders likewise show that situational inputs such as location, remaining time, crowding, and social setting improve responsiveness to on-site conditions (Casillo et al. 2023). Spatial routing efficiency alone, however, does not align content with visitors' cultural motivations. CCIM therefore combines tiered situational constraints with weighted ACUX personas and longitudinal UX feedback in one auditable loop.
```

### `[P033]` MODIFIED
```diff
@@ -1 +1 @@
-Table 1 - Comparison of Content-Based Filtering and Context-Aware with Personas
+Table 1 - Comparison of Representative Cultural Heritage Recommender Systems and the Proposed CCIM Framework
```

### `[P034]` MODIFIED
```diff
@@ -1 +1 @@
-5. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension
+6. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension
```

### `[P035]` MODIFIED
```diff
@@ -1 +1 @@
-Emotions are multi-componential cognitive–affective processes driven by subjective appraisal rather than simple valence ratings, making affective modeling valuable for examining how visitors interpret cultural heritage (Scherer 2005). Within the CCIM framework, the Geneva Emotion Wheel (GEW) serves as an optional, modular add-on rather than a mandatory core instrument. Grounded in appraisal theory, the standard GEW arranges 20 discrete emotion families along two axes—valence and control/power—with five radial intensity circles plus 'None' and 'Other' options (Scherer 2005; Scherer et al. 2013).
+Appraisal theory defines emotions as multi-componential processes shaped by cognitive evaluation of relevance and coping potential rather than valence alone (Scherer 2005). Within CCIM, the Geneva Emotion Wheel (GEW) is an optional add-on module rather than a mandatory core instrument. The standard GEW arranges 20 emotion families across valence and control/power axes with five radial intensity rings plus 'None' and 'Other' options (Scherer 2005; Scherer et al. 2013). Including this module permits discrete affective analysis when study goals require finer detail than hedonic UEQ-S scores.
```

### `[P036]` MODIFIED
```diff
@@ -1 +1 @@
-Rather than completing 20 separate ratings, GEW respondents selectively mark the intensity of one experienced emotion or a blend of several families, or select 'None' or 'Other' (Scherer et al. 2013). Even selective scanning of 20 circular labels imposes higher visual and cognitive effort on mobile screens than an eight-item semantic differential scale, risking fatigue if administered across every touchpoint. CCIM therefore reserves the optional GEW add-on strictly for post-visit and +24-hour stages (Figure 2), allowing evaluations to pair affective diagnostics with core UEQ-S and micro-diary data when study goals warrant deeper emotional probing.
+GEW respondents selectively mark one experienced family or a blend of families rather than rating all 20 items, or select 'None' or 'Other' for states such as awe or nostalgia (Scherer et al. 2013). Because scanning 20 circular labels on mobile screens demands higher effort than an eight-item scale, CCIM excludes GEW pre-visit and offers it only at post-visit and +24-hour checkpoints (Figure 2). Discrete selections such as interest, admiration, or disappointment can then be analyzed alongside ACUX-tagged narratives (Konstantakis et al. 2022a). Future pilots must verify +24-hour completion impact, and any simplified mobile GEW layout requires dedicated psychometric validation before deployment.
```

### `[P037]` REMOVED
- **Original:** Standard GEW families—such as interest, admiration, pleasure, contentment, and disappointment—can help examine how ACUX-aligned heritage content resonates across weighted personas (Konstantakis et al. 2022a), while 'Other' accommodates domain-specific states such as awe or nostalgia. Empirical studies should assess whether adding the optional GEW enriches interpretive insight without depressing completion rates, and any simplified mobile layout remains an unvalidated adaptation requiring dedicated psychometric testing before operational use.

### `[P039]` MODIFIED
```diff
@@ -1 +1 @@
-6. ACUX Persona Profiling – Traditionalist Walk-Through
+7. ACUX Persona Profiling – Traditionalist Walk-Through
```

### `[P040]` MODIFIED
```diff
@@ -1 +1 @@
-Persona-grounded profiling structures recommendation relevance around visitors' cultural orientations, motivations, and interpretive expectations. Within the ACUX typology, the Traditionalist exemplifies a visitor drawn to local customs, vernacular history, and quieter experiences beyond headline tourist corridors (Konstantakis et al. 2022a). Consider an illustrative multi-zone open-air archaeological park and adjacent site museum combining a monumental main route with excavated artisan workshops, epigraphic displays, and local conservation and craft narratives.
+In the ACUX typology, the Traditionalist profile characterizes visitors drawn to local customs, vernacular craft history, and quieter spaces away from crowded primary corridors (Konstantakis et al. 2022a). Consider an illustrative open-air archaeological park and site museum combining a central monumental avenue with excavated artisan workshops, epigraphic galleries, and masonry conservation terraces. When a visitor with high Traditionalist and Archaeologist weights arrives for 90 minutes during midday heat and peak crowding, CCIM's tiered filters (Section 9) exclude exposed, high-congestion monumental stops. Ranking then prioritizes shaded workshops, masonry restoration notes, and indoor epigraphic displays, while the top-three diversity rule promotes a non-dominant persona stop into Slot 3 whenever ranks 1–3 share one dominant tag.
```

### `[P041]` REMOVED
- **Original:** In this scenario, Traditionalist-leaning profiling captures affinities for community heritage, preservation practices, local language cues, and less congested zones. Applying CCIM's context filters (Section 8), when a visitor with elevated Traditionalist and Archaeologist weights arrives with 90 minutes available during peak midday crowding, the system down-ranks congested monumental stops and elevates shaded workshop remains, epigraphic case labels, and curator notes on traditional masonry restoration. A secondary diversity slot still surfaces one concise monumental overview so multi-zone spatial orientation and discovery remain intact.

### `[P042]` MODIFIED
```diff
@@ -1 +1 @@
-Empirical heritage research demonstrates the value of tracking cognitive and emotional appraisals across visit stages using questionnaires alongside physiological indicators (Royo-Vela and Garzón-Paredes 2023). Consistent with ACUX's multi-profile model—allowing weighted affinities across personas rather than one fixed label (Konstantakis et al. 2022a)—this walk-through shows how profiling inputs, situational filtering, and post-visit UX feedback iterate toward adapted archaeological content delivery (Figure 1).
+In-situ heritage research supports tracking cognitive and affective appraisals across visit stages rather than at a single exit point (Royo-Vela and Garzón-Paredes 2023). Consistent with ACUX's multi-profile model, visitors hold fractional weights across multiple personas rather than one exclusive label (Konstantakis et al. 2022a). Post-visit and +24-hour feedback can then propose ±0.10 weight updates for future tours while preserving manual slider control. Figure 1 summarizes this loop from profiling variables through ACUX matching and visitor feedback to updated recommendations.
```

### `[P044]` MODIFIED
```diff
@@ -1 +1 @@
-7. Integrating UEQ-S and Micro-Diary Evaluation
+8. Integrating UEQ-S and Micro-Diary Evaluation
```

### `[P045]` MODIFIED
```diff
@@ -1 +1 @@
-Heritage UX evaluation operates in dynamic, distraction-rich settings where situated fatigue can erode survey completion (Section 2). To balance analytical rigor with low burden, CCIM pairs the User Experience Questionnaire–Short (UEQ-S) with brief reflective micro-diaries to evaluate the CCIM-supported mobile recommendation interface and its delivered interpretive guidance—not the underlying heritage site alone. Derived from the 26-item UEQ, the eight-item UEQ-S assesses pragmatic and hedonic quality across two meta-dimensions, trading six granular sub-scales for rapid administration during time-constrained visits (Schrepp, Hinderks and Thomaschewski 2017).
+On-site heritage evaluation occurs under physical fatigue and competing visual stimuli that discourage long questionnaires (Section 2). CCIM pairs the eight-item User Experience Questionnaire–Short (UEQ-S) with short micro-diaries to evaluate the mobile recommendation interface and its delivered interpretive guidance rather than the physical site alone. Derived from the 26-item UEQ, UEQ-S measures pragmatic and hedonic quality across four bipolar pairs each (Schrepp, Hinderks and Thomaschewski 2017). That compression sacrifices six sub-scales in exchange for rapid completion at exit and +24 hours.
```

### `[P046]` MODIFIED
```diff
@@ -1 +1 @@
-Complementing UEQ-S, reflective micro-diaries gather short qualitative entries across pre-visit, post-visit, and +24-hour phases to surface evolving interpretive and affective nuances compared with single summative surveys (Bolger, Davis and Rafaeli 2003). Lightweight prompts—such as "What was on your mind before the visit?" or "Describe a memorable moment"—adapt mobile experience sampling principles for active mobile prompting while capping notifications to limit burden and attrition, separating CCIM's three-point sequence from intensive daily sampling (van Berkel, Ferreira and Kostakos 2017). Because no data are collected mid-visit and the +24-hour entry remains retrospective, these prompts attenuate rather than eliminate recall bias. Triangulating thematically coded diaries with UEQ-S scores contextualizes pragmatic–hedonic ratings, leaving ecological validity—how accurately the protocol reflects visitors' natural, unconstrained heritage behavior—untested prior to field trials.
+Reflective micro-diaries collect one- or two-sentence qualitative entries at pre-visit, post-visit, and +24-hour checkpoints to contextualize scale ratings (Bolger, Davis and Rafaeli 2003). Brief prompts adapt mobile experience-sampling guidelines while capping notifications at three scheduled touchpoints (van Berkel, Ferreira and Kostakos 2017). Because zero prompts occur mid-visit and the +24-hour entry remains retrospective, whether this schedule measurably reduces recall bias compared with single post-hoc surveys requires empirical testing, and ecological validity remains unverified prior to field trials. Table 2 maps the eight unmodified UEQ-S item pairs onto illustrative heritage interface examples.
```

### `[P047]` REMOVED
- **Original:** Pairing rapid UEQ-S screening with brief micro-diaries supports iterative persona refinement between single post-hoc surveys and intrusive continuous tracking. Table 2 maps the unchanged original eight UEQ-S items onto illustrative examples for evaluating CCIM's recommendation interface and interpretive delivery.

### `[P050]` MODIFIED
```diff
@@ -1 +1 @@
-8. The CCIM Design-and-Evaluation Framework
+9. The CCIM Design-and-Evaluation Framework
```

### `[P051]` MODIFIED
```diff
@@ -1 +1 @@
-This section specifies CCIM as a conceptual design-and-evaluation framework combining a transparent socio-cultural matching mechanism with a three-stage evaluation protocol awaiting empirical testing in heritage settings. Across pre-visit, post-visit, and +24-hour phases, the protocol sequences ACUX profiling and micro-diaries prior to entry, followed by UEQ-S, micro-diaries, and the optional GEW add-on afterward (Figure 2). Intended for mobile deployment, the workflow embeds GDPR-aligned safeguards including data minimization, explicit informed consent, pseudonymization during longitudinal linkage, and user-correctable profiles (Section 9.2).
+CCIM is a conceptual design-and-evaluation framework combining auditable socio-cultural matching rules with a three-stage UX protocol. Interaction proceeds across four stages mapped 1:1 to Figure 2 across pre-visit, on-site, post-visit, and +24-hour phases. Workflows apply GDPR minimization, granular consent, pseudonymous linkage, and visitor-editable profiles (Section 10.2). Sections 9.1–9.2 define the deterministic rules and a hypothetical six-POI trace (Supplementary File S1).
```

### `[P052]` MODIFIED
```diff
@@ -1 +1 @@
-Step 1: Participant Profiling (ACUX Typology): Building on the UNESCO-aligned eight-persona ACUX typology and ACUX-R baseline (Konstantakis et al. 2022a, 2022b), CCIM replaces icon-only initialization with an eight-item, five-point Likert self-identification sheet (Supplementary File S1) whose normalized weights visitors can inspect and override directly.
+**Stage 1: Pre-Visit Profiling and Baseline Capture:** Extending ACUX and ACUX-R (Konstantakis et al. 2022a, 2022b), visitors rate an eight-item, five-point Likert sheet before entry. Ratings normalize via Eq. (1) with a uniform 1/8 fallback and manual slider override. Pre-visit capture includes one micro-diary prompt ("What influenced your choices?") without UEQ-S or GEW items. Onboarding records GDPR consent, assigns a separated pseudonymous ID, and preserves non-personalized guide access if profiling is declined.
```

### `[P053]` MODIFIED
```diff
@@ -1 +1 @@
-Step 2: UX Instruments: Consistent with Figure 2, pre-visit administration includes only ACUX Likert self-identification and a micro-diary prompt. Post-visit and +24-hour stages apply the eight-item UEQ-S targeting the CCIM recommendation interface and delivered interpretive guidance (Schrepp, Hinderks and Thomaschewski 2017), paired optionally with the standard 20-family GEW allowing selective intensity marking plus 'None' and 'Other' (Scherer 2005; Scherer et al. 2013). Any simplified mobile GEW variant requires dedicated psychometric validation before deployment. Completion-time and attrition estimates should be established in future pilot testing.
+**Stage 2: Context-Filtered Matching and Multi-Stop Route Construction:** Curators assign each POI *j* ACUX tags *c_jk* ∈ [0, 1] and duration, walk-leg, accessibility, shelter, crowding, offline, and serendipity metadata. Rule 3 applies Tier-0 and Tier-1 filters and ranks feasible stops by weighted affinity *S*(*j*) (Eq. 5). A deterministic top-3 diversity floor and ordered fallback reserve Slot 3 for a non-dominant or serendipitous stop so initial routes are not confined to one persona. Rule 4 then packs a closed-loop route within budget *T_max* (Eqs. 6–7).
```

### `[P054]` MODIFIED
```diff
@@ -1 +1 @@
-Step 3: Micro-Diary Study Design: Brief reflective entries span pre-visit ("What influenced your choices?"), post-visit ("What impressions stayed?"), and +24-hour ("What stands out now?") checkpoints via paced active mobile prompting designed to moderate notification burden (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017).
+**Stage 3: Post-Visit and +24-Hour Staged UX Evaluation:** Consistent with Figure 2, zero survey prompts occur mid-visit. At exit and +24 hours, visitors complete the unmodified eight-item UEQ-S targeting the CCIM recommendation interface and delivered guidance rather than the site alone (Schrepp, Hinderks and Thomaschewski 2017). Paced micro-diaries ("What impressions stayed?"; "What stands out now?") record immediate and delayed reflections (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). The standard 20-family GEW is strictly an optional post-visit and +24-hour module without unvalidated simplified mobile variants (Scherer 2005; Scherer et al. 2013).
```

### `[P055]` MODIFIED
```diff
@@ -1 +1 @@
-Step 4: Data Collection and Analysis (Future Work): Planned empirical analysis integrates UEQ-S modeling, micro-diary thematic coding, optional GEW mapping, and ACUX triangulation. Rather than presuming numeric targets before pilot data exist, two directional Research Propositions guide future evaluation: (P1) context-filtered, CCIM-refined recommendations will yield higher post-visit and +24-hour UEQ-S pragmatic and hedonic scores than a non-persona static baseline; and (P2) triangulating three-stage micro-diaries with UEQ-S will identify interpretive and affective nuances not surfaced by UEQ-S ratings alone.
+**Stage 4: Bounded Profile Refinement and Planned Empirical Validation:** Rules 1–2 (Eqs. 2–4) apply a pragmatic-cultural separation gate, bounded weight updates, clamping, re-normalization, and visitor confirmation. Future trials will test Research Propositions (P1) that context-filtered, CCIM-refined routes yield higher post-visit and +24-hour UEQ-S pragmatic and hedonic scores than a non-persona static baseline, and (P2) that three-stage diary and UEQ-S triangulation surfaces interpretive and affective shifts missed by scales alone. CCIM adapts UX prioritization from the heritage web-app UEQ–Importance–Performance Analysis (N = 239) by Othman et al. (2024) while shortening survey length for mobile visits. Three museum mixed-reality intangible-heritage studies by Vosinakis and Koutsabasis (2025) similarly inform curatorial integration alongside Section 7's archaeological park setting.
```

### `[P056]` REMOVED
- **Original:** Two recent heritage studies clarify CCIM's complementary positioning and design inputs. From the evaluation by Othman et al. (2024) of a cultural heritage progressive web app (N = 239) using a hybrid full UEQ and Importance–Performance Analysis (IPA), CCIM retains the value of pairing structured UX diagnostics with actionable prioritization while compressing the survey instrument to UEQ-S plus micro-diaries to lower mobile visit burden. Similarly, three museum mixed-reality case studies for intangible cultural heritage reported by Vosinakis and Koutsabasis (2025) inform how adaptive interpretive layers can operate alongside spatial exhibits and curatorial workflows, illustrating concrete environments—alongside the archaeological park scenario in Section 6—where CCIM's matching and evaluation cycle can later be embedded.

### `[P057]` MODIFIED
```diff
@@ -1 +1 @@
-Figure 2 - CCIM Methodology: Pre-Visit (ACUX Likert affinity ratings and Micro-Diary only), Post-Visit and +24h (UEQ-S, Micro-Diary, and optional standard GEW), analysis, and recommendation adaptation.
+Figure 2 - CCIM Four-Stage Architecture: Pre-Visit (ACUX Likert affinity ratings and Micro-Diary only), Post-Visit and +24h (UEQ-S, Micro-Diary, and optional standard GEW), analysis, and recommendation adaptation.
```

### `[P058]` MODIFIED
```diff
@@ -1 +1 @@
-9. Discussion, Limitations, and Conclusion
+10. Discussion, Limitations, and Conclusion
```

### `[P059]` MODIFIED
```diff
@@ -1 +1 @@
-Operationalizing CCIM across heritage venues requires adapting both interface pacing and technical architecture to local infrastructure. Shared kiosks in high-throughput site museums favor rapid walk-up profiling and brief immediate ratings, whereas augmented and mixed-reality tours must coordinate adaptive narration with visitors' cognitive load. Empirical work on mixed-reality heritage games shows that individual differences in cognitive processing shape players' behavior and immersion, underscoring why adaptive delivery cannot rest on uniform interaction assumptions (Raptis, Fidas and Avouris 2018). Open-air archaeological parks and rural sites add further constraints—uneven signage, weather exposure, and intermittent cellular coverage—requiring local caching, pre-loaded curatorial packs, and offline-first diary capture with deferred synchronization so guidance degrades gracefully without continuous connectivity.
+Deploying CCIM across heritage venues requires aligning interface pacing and storage with local infrastructure. Shared museum kiosks suit quick walk-up onboarding and exit ratings, whereas augmented-reality tours must balance narration against visual load. Mixed-reality heritage game research shows that cognitive-processing differences shape player behavior and immersion, which indicates that adaptive delivery cannot assume uniform interaction styles (Raptis, Fidas and Avouris 2018). Open-air archaeological parks also face heat, sparse signage, and unstable connectivity, so mobile clients need pre-cached curatorial packs and offline diary storage with deferred synchronization.
```

### `[P061]` MODIFIED
```diff
@@ -1 +1 @@
-The authors have no competing interests to declare.
+The authors declare they have no conflict of interest relating to the content of this article.
```

### `[P069]` REMOVED
- **Original:** Dabbish, L, Mark, G and González, VM (2011) Why do I keep interrupting myself? Environment, habit and self-interruption. In: *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '11)*, pp. 3127–3130. ACM. https://doi.org/10.1145/1978942.1979405

### `[P093]` MODIFIED
```diff
@@ -1 +1 @@
-Longitudinal profiling raises substantive privacy and data-governance obligations under the General Data Protection Regulation (GDPR). Because linking pre-visit, post-visit, and +24-hour entries requires a persistent identifier, CCIM specifies pseudonymous study IDs stored separately from contact tokens rather than claiming true anonymization during active data collection; datasets should be anonymized after linkage where research designs permit, with explicit retention limits and straightforward withdrawal or deletion controls. Because *Religious Seeker* affinities and open-ended micro-diary entries may reveal sensitive beliefs or personal circumstances potentially engaging GDPR Article 9 special-category protections, deployments require explicit, granular consent, minimal free-text guidance, and clear human-oversight procedures for de-identification prior to qualitative coding. Visitors who decline profiling or longitudinal follow-up must retain full access to a non-personalized site guide so participation remains genuinely voluntary.
+Longitudinal UX tracking creates specific obligations under the General Data Protection Regulation (GDPR). Linking pre-visit, post-visit, and +24-hour entries requires a persistent key, so CCIM stores random pseudonymous IDs separately from reminder contact tokens during active collection. Once +24-hour linkage closes, contact mappings are deleted to anonymize stored records under explicit retention and withdrawal rules. Because *Religious Seeker* ratings and free-text diaries can disclose beliefs protected under GDPR Article 9, deployments require granular opt-in consent and human de-identification before coding, while declining visitors keep full non-personalized guide access.
```

### `[P094]` MODIFIED
```diff
@@ -1 +1 @@
-As a pre-empirical contribution, CCIM has not undergone human-subject field trials; its matching effectiveness, completion rates, attrition dynamics, and ecological validity remain untested pending live deployment. Cross-cultural translation and measurement equivalence pose immediate methodological risks because official University of Geneva GEW documentation currently lists full validated packages with instructions only in English, French, and German, with no validated Greek instrument yet available, requiring forward–backward translation and psychometric verification before Greek or multilingual trials. Voluntary mobile studies also face self-selection toward digitally confident visitors and selective +24-hour dropout, potentially biasing post-visit comparisons unless attrition is tracked transparently. Furthermore, involving minors requires dedicated parental-consent workflows aligned with GDPR Article 8 and age-appropriate assent language rather than adult self-report assumptions.
+As a pre-empirical framework, CCIM has not yet been tested with human participants; route quality, completion times, attrition, and ecological validity remain unverified pending field deployment. Cross-cultural equivalence poses a direct constraint because official University of Geneva GEW documentation currently lists full validated packages with instructions only in English, French, and German, with no validated Greek version available. Greek or multilingual trials therefore require forward–backward translation and psychometric verification beforehand. Voluntary mobile studies also risk self-selection toward digitally confident visitors and selective +24-hour dropout, which could bias longitudinal comparisons unless attrition is modeled explicitly, and involving minors requires GDPR Article 8 parental consent.
```

### `[P095]` MODIFIED
```diff
@@ -1 +1 @@
-In conclusion, this paper presents Culturally Contextualized Intelligent Matching (CCIM) as a conceptual design-and-evaluation framework extending the ACUX typology and ACUX-R recommender with explicit socio-cultural matching, situational filtering, and a low-burden three-stage evaluation protocol. Pairing eight-item UEQ-S screening with reflective micro-diaries and an optional GEW add-on provides a transparent, ethically governed blueprint for archaeological and museum adaptation. Realizing its value now depends on inclusive, preregistered field trials that examine both interpretive utility and visitor-centered safeguards in practice.
+This paper introduced Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework extending ACUX and ACUX-R with dynamic socio-cultural matching, tiered situational filtering, and a three-stage UX evaluation protocol. Combining eight-item ACUX onboarding, cumulative route budgeting, unmodified UEQ-S ratings, micro-diaries, and an optional GEW module provides a reproducible specification for archaeological parks and museums. Deterministic rules and a hypothetical six-POI trace establish mathematical consistency prior to software engineering. Preregistered multi-site field trials are now required to evaluate CCIM's empirical UX outcomes, +24-hour retention, and governance safeguards in practice.
```

### `[P096]` REMOVED
- **Original:** Operationalizing CCIM's matching layer proceeds in four transparent, curator-auditable steps. First, visitors rate eight single-item ACUX persona statements on a five-point Likert scale (*rp* from 1, *not at all like me*, to 5, *very much like me*); ratings normalize into a multi-profile weight vector *wp* = (*rp* − 1) / sum(*rk* − 1) across personas *k* = 1 to 8, defaulting to uniform 1/8 weights if all items are rated 1 and permitting direct manual slider override at any point. Second, heritage curators assign each archaeological point of interest (POI) or interpretive narrative normalized ACUX affinity tags *cjp* in [0, 1] alongside situational metadata covering estimated duration, walking distance, shelter, crowding, and offline availability; hard filters exclude candidates violating immediate constraints such as remaining time, accessibility requirements, weather exposure, crowd thresholds, or connectivity limits. Third, surviving candidates are ranked by weighted affinity *S*(*j*) = sum(*wp* × *cjp*) across all eight personas, subject to a diversity floor reserving at least one top-three slot for a secondary persona or serendipitous zone—such as excavated artisan workshops or epigraphic displays beside a monumental route—to counter filter-bubble lock-in. Fourth, post-visit and +24-hour UX feedback triggers optional, user-confirmed weight updates capped at ±0.10 per cycle: low UEQ-S pragmatic scores simplify routing and interface scaffolding without altering cultural affinities, whereas hedonic scores, coded micro-diary themes, and optional GEW appraisals refine narrative depth and persona weights. Supplementary File S1 provides the complete instrument, tagging schema, and worked numerical trace.

### `[P097]` MODIFIED
```diff
@@ -1 +1 @@
-9.1 Deployment Contexts and Archaeological Operational Fit
+10.1 Deployment Contexts and Archaeological Operational Fit
```

### `[P098]` MODIFIED
```diff
@@ -1 +1 @@
-9.2 Ethical Governance, Privacy, and Fairness
+10.2 Ethical Governance, Privacy, and Fairness
```

### `[P099]` MODIFIED
```diff
@@ -1 +1 @@
-Equitable adaptation equally demands safeguards against stereotyping, homogenization, and access barriers. ACUX personas function strictly as fluid, user-correctable hypotheses rather than fixed demographic labels, allowing visitors to inspect, edit, or reset normalized weights at any stage. Pairing cold-start uniform fallback weights with the top-three diversity floor (Section 8) counters filter-bubble lock-in and reduces disadvantage for first-time or underrepresented audiences whose preferences depart from curator defaults. Because appraisal-based emotion categories may reflect uneven cultural norms, optional GEW deployments should be reviewed locally with heritage partners before interpretation. Finally, mobile and kiosk interfaces should target Web Content Accessibility Guidelines (WCAG) 2.2 Level AA conformance (W3C 2024) alongside offline-capable workflows so sensory, motor, or connectivity disparities do not exclude visitors.
+Responsible heritage personalization requires explicit safeguards regarding stereotyping, profile narrowing, and unequal access. Within CCIM, ACUX personas are specified as provisional profiles that visitors can inspect, edit, or reset at any stage rather than fixed demographic categories. Pairing the uniform 1/8 cold-start fallback with the top-three diversity floor (Section 9) is intended to prevent single-persona lock-in on initial routes, though whether these rules measurably mitigate filter-bubble exposure or representational bias for underrepresented audiences remains an empirical question for future audits. Optional GEW terms require local partner review before cross-cultural use, and interfaces should target Web Content Accessibility Guidelines (WCAG) 2.2 Level AA (W3C 2024) with offline support.
```

### `[P100]` MODIFIED
```diff
@@ -1 +1 @@
-9.3 Limitations, Future Evaluation, and Conclusion
+10.3 Limitations, Future Evaluation, and Conclusion
```

### `[P101]` MODIFIED
```diff
@@ -1 +1 @@
-To test Research Propositions P1 and P2 rigorously, future multi-site studies should adopt controlled or crossover designs comparing context-filtered CCIM recommendations against a non-persona, static-route comparator across diverse archaeological and museum cohorts. Post-visit and +24-hour UEQ-S pragmatic and hedonic scores targeting the recommendation interface should serve as primary quantitative outcomes, analyzed via mixed-effects modeling alongside systematically coded micro-diary themes, with target sample sizes established through pilot-informed power planning based on observed variance and +24-hour retention rather than assumed effect percentages. Secondary arms can evaluate whether the optional standard GEW deepens affective insight without elevating dropout, while grounding iterative refinement in collaboration among archaeologists, museum curators, and HCI researchers.
+Future multi-site trials should test Research Propositions P1 and P2 via controlled or crossover designs comparing context-filtered CCIM routes against a non-persona static-route baseline. Primary outcomes are post-visit and +24-hour UEQ-S pragmatic and hedonic interface scores, analyzed via mixed-effects models alongside coded micro-diary themes. Sample sizes will be set via pilot-informed power planning from observed UEQ-S variance and +24-hour retention rather than assumed percentage gains. Secondary arms can test whether the optional 20-family GEW adds affective detail without lowering completion rates in collaboration with archaeologists, curators, and HCI researchers.
```

### `[P102]` MODIFIED
```diff
@@ -1 +1 @@
-Data Accessibility Statement
+Data, scripts, code, and supplementary information availability
```

### `[P103]` MODIFIED
```diff
@@ -1 +1 @@
-No empirical datasets were generated or analyzed in this conceptual study. All conceptual protocol materials—including the eight-item ACUX Likert self-identification sheet, tagging schema, worked numerical trace, micro-diary prompts, and instrument administration notes—are provided in Supplementary File S1 accompanying this submission.
+No empirical datasets were generated or analyzed in this conceptual study. Supplementary File S1 (containing the eight-item ACUX Likert sheet, curatorial tagging schema, deterministic rules, hypothetical six-POI trace, micro-diary prompts, and administration notes) is archived on Zenodo at https://doi.org/10.5281/zenodo.17099756 (Pastrakis, Konstantakis and Caridakis 2026).
```

### `[P105]` MODIFIED
```diff
@@ -1 +1 @@
-During the preparation and revision of this manuscript, the authors used ChatGPT, Claude, DeepSeek, and Google Antigravity/Gemini strictly as author-directed assistive tools for language refinement, structural organization, and revision-audit checks. No generative AI tool was used to generate, fabricate, or alter empirical data or research findings, and no AI system is listed as an author. All conceptual claims, citations, technical specifications, and final wording were verified and approved by the authors, who take full responsibility for the published work.
+Consistent with Section 3 (Materials and Methods), the authors used DeepSeek, Google Gemini, Claude (Anthropic), and Perplexity strictly for author-directed language editing, structural organization, and consistency checks. No generative AI tool was used to generate, fabricate, or alter empirical data, research findings, or any figures or illustrations (Figures 1–2 were manually designed by the authors), and no AI system is an author. The authors verified all claims, citations, equations, and final wording and take full responsibility for the article.
```

### `[P108]` ADDED
- **Revised:** 3. Materials and Methods

### `[P109]` ADDED
- **Revised:** This pre-empirical study reports no human-subject trials or software implementation; future sample sizes are deferred to pilot-informed power planning from observed UEQ-S variance and +24-hour retention. Framework design synthesized peer-reviewed work on CUX, tourism typologies, heritage recommenders, museum fatigue, appraisal theory, and mobile experience sampling (McKercher and du Cros 2003; Bitgood 2009; Ardissono, Kuflik and Petrelli 2012; Pavlidis 2019; Konstantakis and Caridakis 2020; Casillo et al. 2023). Instrument selection extended ACUX and ACUX-R (Konstantakis et al. 2022a, 2022b; Konstantakis 2023) by pairing UEQ-S (Schrepp, Hinderks and Thomaschewski 2017) with pre-visit, post-visit, and +24-hour micro-diaries (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). To limit pre-visit burden, the 20-family GEW was restricted to optional post-visit and +24-hour use (Scherer 2005; Scherer et al. 2013).

### `[P110]` ADDED
- **Revised:** Deterministic consistency across Likert normalization, uniform fallback, tiered filtering, diversity substitution, greedy route budgeting, and ±0.10 updates was verified on a hypothetical six-POI trace. Replicable instruments, tagging schemas, prompts, and calculations are archived in Supplementary File S1 on Zenodo (Pastrakis, Konstantakis and Caridakis 2026). All rules, equations, and diagrams (Figures 1–2) were manually designed and verified by the authors without AI figure or data generation. Assistive AI tools supported author-supervised language editing and consistency checks only (see Declaration of Generative AI Use).

### `[P111]` ADDED
- **Revised:** Ardissono, L, Kuflik, T and Petrelli, D (2012) Personalization in cultural heritage: The road travelled and the one ahead. *User Modeling and User-Adapted Interaction*, 22(1–2): 73–99. https://doi.org/10.1007/s11257-011-9104-x

### `[P112]` ADDED
- **Revised:** Bitgood, S (2009) Museum fatigue: A critical review. *Visitor Studies*, 12(2): 93–111. https://doi.org/10.1080/10645570903203406

### `[P113]` ADDED
- **Revised:** Konstantakis, M and Caridakis, G (2020) Adding culture to UX: UX research methodologies and applications in cultural heritage. *ACM Journal on Computing and Cultural Heritage*, 13(1): 1–17. https://doi.org/10.1145/3354002

### `[P114]` ADDED
- **Revised:** Pastrakis, F, Konstantakis, M and Caridakis, G (2026) Supplementary File S1: CCIM conceptual matching and three-stage longitudinal UX protocol. *Zenodo*. https://doi.org/10.5281/zenodo.17099756

### `[P115]` ADDED
- **Revised:** Pavlidis, G (2019) Recommender systems, cultural heritage applications, and the way forward. *Journal of Cultural Heritage*, 35: 183–196. https://doi.org/10.1016/j.culher.2018.06.003

### `[P116]` ADDED
- **Revised:** Prior heritage recommenders reflect distinct trade-offs across semantic, multimedia, social-graph, and persona-based designs (Ruotsalo et al. 2013; Bartolini et al. 2016; Sansonetti et al. 2019; Konstantakis et al. 2022b). SMARTMUSEUM (Ruotsalo et al. 2013), multimedia path planners (Bartolini et al. 2016), and Linked Open Data social-graph systems such as Cicero (Sansonetti et al. 2019) adapt to spatial, environmental, or trajectory context without cultural persona typologies or cross-persona diversity floors. Conversely, ACUX-R models multi-profile cultural personas with slider adjustments, yet omits crowding, weather, and cumulative route-time filters and relies on single-stage evaluation (Konstantakis et al. 2022b). Table 1 compares these four empirical systems against CCIM's pre-empirical specification.

### `[P117]` ADDED
- **Revised:** Bartolini, I, Moscato, V, Pensa, RG, Penta, A, Picariello, A, Sansone, C and Sapino, ML (2016) Recommending multimedia visiting paths in cultural heritage applications. *Multimedia Tools and Applications*, 75(7): 3813–3842. https://doi.org/10.1007/s11042-014-2062-7

### `[P118]` ADDED
- **Revised:** Ruotsalo, T, Haav, K, Stoyanov, A, Roche, S, Fani, E, Deliai, R, Mäkelä, E, Kauppinen, T and Hyvönen, E (2013) SMARTMUSEUM: A mobile recommender system for the Web of Data. *Web Semantics: Science, Services and Agents on the World Wide Web*, 20: 50–67. https://doi.org/10.1016/j.websem.2013.03.001

### `[P119]` ADDED
- **Revised:** Sansonetti, G, Gasparetti, F, Micarelli, A, Cena, F and Gena, C (2019) Enhancing cultural recommendations through social and linked open data. *User Modeling and User-Adapted Interaction*, 29(1): 121–159. https://doi.org/10.1007/s11257-019-09225-8

### `[P120]` ADDED
- **Revised:** Note: *ACUX-R is entered as Partial under Persona Refinement because its Adjustment Stage supports manual slider adjustments with immediate POI recalculation (Konstantakis et al. 2022b), whereas CCIM adds closed-loop post-visit and +24-hour UX feedback proposals alongside manual slider override.

### `[P121]` ADDED
- **Revised:** 9.1 Formal Deterministic Matching and Refinement Rules

### `[P122]` ADDED
- **Revised:** For pre-visit Likert ratings *r_k* ∈ {1, ..., 5} across personas *k* ∈ {1, ..., 8}, **Initialization Eq. (1)** sets *w_k*^(0)^ = (*r_k* − 1) / ∑_(m=1..8) (*r_m* − 1), and assigns 1/8 = 0.125 if all *r_m* = 1. **Rule 1 (Feedback-to-Weight Mapping, Eq. 2)** gates updates on mean UEQ-S Pragmatic Quality *PQ* ∈ [−3, +3]: when *PQ* < 0.0, CCIM simplifies routing or interface layout only and sets automatic *Δw_k*^prop^ = 0. When *PQ* ≥ 0.0, coded diary polarity *d_k* ∈ {−1, 0, +1} combines with optional GEW signed intensity *g_k* = (1 / |*M_k*|) ∑_(m ∈ *M_k*) *v_m* (*I_m* / 5) ∈ [−1, +1] (valence *v_m* ∈ {−1, +1}; ring *I_m* ∈ {1, ..., 5}; 'None' or unmapped 'Other' = 0). The merged signal is *u_k* = (*d_k* + *g_k*) / 2 if GEW is completed for *k* and *d_k* otherwise, and Eq. (2) sets *Δw_k*^prop^ = clip(0.10 × *u_k*, −0.10, +0.10). Every update requires user confirmation, and *α* = 0.10 plus equal weighting are conceptual defaults awaiting empirical calibration.

### `[P123]` ADDED
- **Revised:** **Rule 2 (Clamping and Re-Normalization, Eqs. 3–4)** maintains normalized weights at cycle *t*. Eq. (3) clamps *w̃_k* = min(1, max[0, *w_k*^(t)^ + *Δw_k*]) and sums *Z* = ∑_(m=1..8) *w̃_m*; Eq. (4) sets *w_k*^(t+1)^ = *w̃_k* / *Z* if *Z* > 10^−6^ and 1/8 otherwise. From any normalized vector (sum = 1.0) under *Δw_k* ∈ [−0.10, +0.10], stability holds because *Z* ≥ 1.0 − 8(0.10) = 0.20 > 0. The 1/8 fallback protects against manual all-zero slider overrides.

### `[P124]` ADDED
- **Revised:** **Rule 3 (Tiered Hard-Filter Fallback and Top-3 Diversity Floor, Eq. 5)** treats Tier-0 constraints (accessibility, *T_max* feasibility, and offline availability when offline) as inviolable. Tier-1 filters relax strictly in order: (1) Crowding → (2) Weather/Shelter → (3) Leg walking distance, and stop at the first level with |*F*| ≥ 1 with an explicit UI notice. If |*F_0*| = 0, routing halts and displays an accessible site overview; if 1 ≤ |*F_0*| < 3, all feasible stops return without padding. Surviving POIs rank by Eq. (5), *S*(*j*) = ∑_(k=1..8) *w_k* × *c_jk* (tie-break: shorter walk, then POI ID). When |*F*| ≥ 3 and the top three share dominant tag *d*(*j*) = `p*` without `serendipitous = True`, CCIM promotes the highest-scoring feasible non-`p*` or serendipitous POI to Slot 3 and shifts rank-3 to Slot 4; otherwise *S*(*j*) order stands and `diversity_slot_unfilled = True` is logged.

### `[P125]` ADDED
- **Revised:** **Rule 4 (Cumulative Multi-Stop Route Time Budget, Eqs. 6–7)** bounds closed-loop routes *R* = (*E*, *j_1*, ..., *j_m*, *E*) from Entrance *E* (*u_0* = *E*) with walk times *τ* and durations *δ*. Eq. (6) enforces *T*(*R*) = ∑_(i=1..m) [*τ*(*u_(i−1)*, *j_i*) + *δ*(*j_i*)] + *τ*(*j_m*, *E*) ≤ *T_max*. Scanning the post-diversity list sequentially from anchor *u* with elapsed *T_used* (initially *u* = *E*, *T_used* = 0), Eq. (7) accepts candidate *c* iff *T_used* + *τ*(*u*, *c*) + *δ*(*c*) + *τ*(*c*, *E*) ≤ *T_max*. Accepted stops update *T_used* ← *T_used* + *τ*(*u*, *c*) + *δ*(*c*) and *u* ← *c*, whereas rejected candidates are skipped so shorter remaining stops are tested.

### `[P126]` ADDED
- **Revised:** 9.2 Hypothetical Six-POI Archaeological Park Worked Example

### `[P127]` ADDED
- **Revised:** This trace is **strictly hypothetical and illustrative** (zero empirical data). Constraints specify a closed loop (*T_max* = 90 min from Entrance *E*) with Tier-0 step-free and offline requirements plus Tier-1 `Moderate` maximum crowding and shade or shelter. In **Step (i)**, ratings `TR = 5, AR = 4, AS = 3, NA = 2, RS = GO = VS = LS = 1` yield Eq. (1) weights *w*^(0)^: `TR = 0.40, AR = 0.30, AS = 0.20, NA = 0.10`, others `0.00` (sum = 1.00). In **Steps (ii)–(iv)**, feasible `P1` Shaded Artisan Workshop (`TR 0.90, AR 0.70, AS 0.30, NA 0.10`; dom `TR`; 25 min; Pass) and `P2` Conservation and Masonry Terrace (`TR 0.85, AR 0.75, AS 0.25, NA 0.20`; dom `TR`; 20 min; Pass) score *S* = 0.640 (Slot 1) and *S* = 0.635 (Slot 2). Feasible `P3` Site Museum Introduction (`TR 0.80, AR 0.45, AS 0.50, NA 0.10`; dom `TR`; 25 min; Pass) scores *S* = 0.565 (Rank 3), and feasible `P4` Epigraphic Gallery (`TR 0.50, AR 0.90, AS 0.40, NA 0.00`; dom `AR`; 20 min; Pass) scores *S* = 0.550 (Rank 4). `P5` Monumental Agora (`TR 0.30, AR 0.60, AS 0.80, NA 0.10, VS 0.90`; 20 min; 0.470) fails Tier-1 (`High` crowd, unsheltered), and `P6` Panoramic Acropolis Path (`TR 0.20, AR 0.40, AS 0.30, NA 0.90`; 30 min; 0.350) fails Tier-0 (non-step-free) and Tier-1. Rule 3 promotes `P4` (`AR`) to Slot 3 and shifts `P3` to Slot 4 (`[P1, P2, P4, P3]`).

### `[P128]` ADDED
- **Revised:** In **Step (v)**, walk times are `E–P1 = 6`, `P1–P2 = 7`, `P2–E = 8`, `P2–P4 = 6`, `P4–E = 5`, `P4–P3 = 3`, and `P3–E = 4` min. Eq. (7) accepts `P1` (`0 + 6 + 25 + 6 = 37 ≤ 90`; *T_used* = 31), `P2` (`31 + 7 + 20 + 8 = 66 ≤ 90`; *T_used* = 58), and `P4` (`58 + 6 + 20 + 5 = 89 ≤ 90`; *T_used* = 84), then skips `P3` (`84 + 3 + 25 + 4 = 116 > 90`) for final route `E → P1 → P2 → P4 → E` (89 min ≤ 90 min). In **Step (vi)**, post-visit *PQ* = +1.75 (≥ 0.0) and *HQ* = +1.50 pair `AR` diary *d* = +1 and GEW `Interest` ring 5/5 (*g* = +1.00 → *Δw_AR* = +0.10) with `TR` diary *d* = −1 and GEW `Disappointment` ring 1/5 (*g* = −0.20 → *Δw_TR* = −0.06). Confirmed clamped *w̃* `[AR = 0.40, TR = 0.34, AS = 0.20, NA = 0.10]` (*Z* = 1.04) re-normalizes to *w*^(1)^ `[AR = 0.3846, TR = 0.3269, AS = 0.1923, NA = 0.0962]` (sum = 1.0000). Next-cycle `P4` affinity rises from 0.5500 to 0.5865 above `P3` at 0.5404.

### `[P129]` ADDED
- **Revised:** Acknowledgements

### `[P130]` ADDED
- **Revised:** The authors thank Amalia G. Sabiescu, the anonymous reviewer, and the Peer Community In (PCI) Archaeology handling recommender for constructive critiques that improved the methodological specification, comparative positioning, and epistemic framing of this manuscript.
