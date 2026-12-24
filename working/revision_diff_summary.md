# Revision Diff Summary (JCAA Resubmission Review)

- **Baseline:** `working/manuscript_mirror.md`
- **Revised:** `working/manuscript_revised.md`
- **Paragraphs modified:** 65 | **Added:** 15 | **Removed:** 14
- **Raw Markdown word delta:** 4,807 -> 5,025 (+218)

## Paragraph-Level Changes

### `[P002]` MODIFIED
```diff
@@ -1 +1 @@
-Pastrakis Fotios1,*, Konstantakis Markos1, Caridakis George1
+Fotios Pastrakis^1,*^, Markos Konstantakis^1^, George Caridakis^1^
```

### `[P003]` MODIFIED
```diff
@@ -1 +1 @@
-1 Department of Cultural Technology and Communication, Aegean University, 81100 Mytilene, Greece, cti24008@ct.aegean.gr , mkonstadakis@aegean.gr, gcari@aegean.gr
+^1^ Department of Cultural Technology and Communication, University of the Aegean, 81100 Mytilene, Greece, cti24008@ct.aegean.gr, mkonstadakis@aegean.gr, gcari@aegean.gr
```

### `[P007]` MODIFIED
```diff
@@ -1 +1 @@
-Cultural heritage environments present unique challenges due to diverse visitor profiles and contextual complexities, necessitating advanced adaptive systems for enhanced engagement. This paper introduces the Culturally Contextualized Intelligent Matching (CCIM) model, which leverages the ACUX typology—a harmonized classification of visitor personas (e.g., Traditionalist, Art Seeker)—to drive AI-powered recommendations grounded in socio-cultural attributes. By integrating psychological theories of emotion and motivation, CCIM addresses limitations in traditional personalization approaches, enabling dynamic content matching that prioritizes authenticity, relevance, and emotional resonance in tourism and museum settings. To evaluate user experience without overburdening participants' declining attention spans, the paper proposes a mixed-method framework combining the User Experience Questionnaire–Short (UEQ-S) for concise quantitative assessments of pragmatic and hedonic quality with micro-diary studies for temporally situated qualitative insights. This low-burden approach, applied across pre-, post-, and delayed visit phases, captures cognitive-affective dynamics and supports iterative refinements. Theoretically, CCIM fills gaps in static segmentation by operationalizing personas for real-time adaptation, while methodologically, it advances ecological validity in heritage UX research. Future prospects include machine learning integration for inclusive tourism and empirical trials to validate engagement improvements. This work provides a conceptual blueprint for culturally attuned intelligent systems, fostering deeper visitor connections in heritage domains.
+Cultural heritage environments present diverse visitor profiles and contextual complexities, motivating adaptive systems that support meaningful engagement. This paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework for future empirical application in museums, archaeological parks, and heritage tourism settings. Extending the ACUX typology and ACUX-R recommender—a harmonized multi-profile classification of visitor personas (e.g., Traditionalist, Art Seeker)—CCIM specifies dynamic socio-cultural matching grounded in visitor motivations and appraisal-based perspectives on emotion to prioritize authenticity, relevance, and emotional resonance. To evaluate user experience without overburdening visitors' finite attentional resources, the protocol pairs pre-visit ACUX Likert self-identification and micro-diaries with post-visit and 24-hour delayed administration of the User Experience Questionnaire–Short (UEQ-S), reflective micro-diaries, and an optional Geneva Emotion Wheel (GEW) add-on. This three-stage design captures pragmatic–hedonic evaluations alongside temporally situated reflections with reduced retrospection bias to support iterative refinement. Conceptually, CCIM treats personas as adaptable variables updated through bounded, user-confirmed feedback while reserving empirical effectiveness and ecological validity for multi-site field validation across inclusive cultural heritage applications.
```

### `[P009]` MODIFIED
```diff
@@ -1 +1 @@
-Introduction
+1. Introduction
```

### `[P010]` MODIFIED
```diff
@@ -1 +1 @@
-Cultural heritage environments are characterized by diverse visitor profiles and rich contextual layers, presenting unique challenges for adaptive system design. Intelligent personalization in these settings has often emphasized efficiency over cultural and emotional depth. This study addresses that gap by introducing the Culturally Contextualized Intelligent Matching (CCIM) model, which uses the ACUX persona typology to align recommendations with socio-cultural attributes, aiming to enhance both relevance and experiential authenticity.
+Archaeological parks, site museums, and broader cultural heritage environments feature diverse visitor profiles and layered spatial contexts that complicate adaptive system design. Some operational heritage personalization tools emphasize functional efficiency over dynamic socio-cultural and affective alignment, leaving interpretive narratives unevenly matched to audience interests. Addressing this gap, this paper introduces Culturally Contextualized Intelligent Matching (CCIM), a conceptual design-and-evaluation framework for future empirical testing. Building on the ACUX visitor-persona typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023), CCIM connects multi-profile archaeological curation with situational filtering and iterative UX feedback to support relevance and experiential authenticity.
```

### `[P011]` MODIFIED
```diff
@@ -1 +1 @@
-To evaluate user experience, the study adopts a mixed-method approach that combines the User Experience Questionnaire–Short (UEQ-S) with micro-diary techniques, capturing both pragmatic and emotional responses while minimizing cognitive load. Additionally, the Geneva Emotion Wheel is introduced as an optional tool to further enrich emotional insight and cross-cultural applicability. Together, these methods support a more ecologically valid and user-centered evaluation framework for heritage and tourism contexts.
+To assess delivered guidance without imposing excessive cognitive load, the protocol pairs post-visit and +24-hour User Experience Questionnaire–Short (UEQ-S) ratings (Schrepp, Hinderks and Thomaschewski 2017) with brief reflective micro-diaries capturing temporally situated impressions (Bolger, Davis and Rafaeli 2003). The Geneva Emotion Wheel (GEW) serves as an optional, modular add-on at post-visit and follow-up stages to enrich affective granularity and cross-cultural interpretability (Scherer 2005; Scherer et al. 2013). Together, these instruments form a lightweight evaluation sequence aimed at curbing reliance on distant summative recall, while reserving empirical validity for live heritage field trials.
```

### `[P012]` MODIFIED
```diff
@@ -1 +1 @@
-The scope of the research is intentionally delimited to conceptual and methodological development, stopping short of full-scale technical implementation. This strategic choice facilitates focused analysis of theoretical and practical issues at the intersection of cultural informatics, HCI, and evaluation science, providing a foundation for subsequent empirical trials and iterative system refinement. The subsequent chapters outline foundational concepts (Chapters 3-4), emotion modeling (Chapter 5), persona profiling (Chapter 6), evaluation methods (Chapter 7), proposed framework (Chapter 8), integration in pipelines (Chapter 9), and applicability (Chapter 10).
+This study is intentionally delimited to conceptual synthesis, matching specification, and protocol design, stopping short of software implementation or human-subject trials. That boundary supports rigorous analysis across cultural informatics, archaeological computing, human–computer interaction (HCI), and heritage UX research prior to empirical deployment. Subsequent sections present research context (Section 2), CUX profiling and context-aware matching (Sections 3–4), optional GEW emotion modeling (Section 5), an archaeological Traditionalist walk-through (Section 6), UEQ-S and micro-diary integration (Section 7), the CCIM framework (Section 8), and discussion, governance, limitations, and conclusion (Section 9).
```

### `[P014]` MODIFIED
```diff
@@ -1 +1 @@
-Cultural heritage environments are notable for their heterogeneous visitor profiles and rich contextual complexity, which pose distinctive challenges for adaptive system design. In these environments, the integration of artificial intelligence-powered recommendation systems offers a promising avenue for enhancing engagement and supporting deepened user needs through personalization (Casillo et al., 2021). However, prevailing approaches often prioritize functional optimization without adequately addressing the underlying cultural and emotional dimensions that shape user experience. Consequently, the rationale for this work centers on the imperative to advance culturally contextualized intelligent matching frameworks within heritage contexts.
+Cultural heritage environments combine heterogeneous visitor profiles with dense interpretive and spatial contexts. Although Cultural User Experience (CUX) and context-aware recommender literature already address cultural, contextual, and affective dimensions of visitation (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), some deployed systems may still emphasize functional routing over dynamic socio-cultural alignment. This study therefore extends established CUX foundations into a unified matching-and-evaluation design tailored to heritage settings.
```

### `[P015]` MODIFIED
```diff
@@ -1 +1 @@
-The proposed Culturally Contextualized Intelligent Matching (CCIM) model leverages the ACUX typology—a structured classification of visitor personas—to drive recommendation logic grounded in socio-cultural attributes (Konstantakis et al., 2023; Konstantakis, 2022; Konstantakis, 2018). By operationalizing user profiles along culturally salient lines, it improves both the relevance and experiential resonance of content delivery, thus contributing to the broader goals of authenticity and user satisfaction. A secondary, but equally important, dimension of this study is its approach to user experience evaluation. Rather than relying solely on extensive questionnaires or insufficient summative metrics, the present model integrates the User Experience Questionnaire–Short (UEQ-S) and micro-diary methodologies (Schrepp, Hinderks & Thomaschewski, 2017; Bolger et al., 2003). This combination captures both quantitative hedonic/pragmatic deltas and temporally situated qualitative insights, while minimizing attention burden. These methodological innovations enhance the ecological validity and explanatory scope of user experience research in heritage and tourism domains.
+Building on the ACUX typology and ACUX-R recommender (Konstantakis et al. 2022a, 2022b; Konstantakis 2023), CCIM structures recommendation logic around weighted cultural personas, situational constraints, and iterative UX feedback to support relevance, authenticity, and interpretive resonance. Complementing the matching layer, its low-burden evaluation protocol pairs UEQ-S screening with brief reflective micro-diaries across three stages (Schrepp, Hinderks and Thomaschewski 2017; Bolger, Davis and Rafaeli 2003). Moving beyond lengthy post-hoc surveys alone, this sequence aims to record pragmatic–hedonic quality alongside evolving reflections while leaving empirical performance open to future field trials.
```

### `[P016]` MODIFIED
```diff
@@ -1 +1 @@
-The methodological approach underpinning this study builds on psychological theories which identify emotion as a pivotal factor in user experience within interactive systems. Specifically, recent analyses have shown that a combination of concise quantitative metrics and qualitative feedback enables researchers to capture both the emotional and cognitive aspects of user interaction (Saariluoma & Jokinen, 2014).
+Emotionally, the framework draws on appraisal-based theories viewing affect as a multi-componential cognitive–affective process shaping how visitors interpret heritage material (Scherer 2005). Combining concise quantitative scales with brief post-experience narratives therefore records pragmatic–hedonic judgments alongside changing affective appraisals rather than relying purely on delayed recall (Bolger, Davis and Rafaeli 2003).
```

### `[P017]` MODIFIED
```diff
@@ -1 +1 @@
-Recent empirical research by psychologist Gloria Mark reveals a marked decline in average human attention span when interacting with digital content (Mark, 2023). Her findings underscore how prevalent self-interruption is compared to external disruptions, and emphasize the challenge digital environments pose to sustained attention. These insights highlight the critical importance of designing evaluation instruments and interactive cultural heritage systems that accommodate limited attentional resources without overburdening users.
+Workplace HCI research demonstrates that individuals routinely interrupt ongoing tasks alongside external distractions (Dabbish, Mark and González 2011). Used strictly as a motivating analogy, this pattern may resemble situated visitor fatigue and mobile interruptions in busy museums and archaeological sites. Heritage interfaces and evaluation instruments must consequently remain lightweight and paced to accommodate attentional limits during visitation.
```

### `[P019]` MODIFIED
```diff
@@ -1 +1 @@
-The contribution of this research lies primarily in its synthesis of conceptual modeling and methodological innovation within the context of culturally adaptive intelligent systems. By introducing the CCIM framework, grounded in the ACUX persona typology, the study responds to gaps in the current literature whereby personalization in cultural heritage is often restricted to demographic or behavioral filtering, neglecting the role of socio-cultural and experiential dimensions (McKercher & du Cros, 2003). Unlike prior works that focus on static segmentation (e.g., McKercher & du Cros, 2003), the framework operationalizes personas as actionable profiling variables with direct impact on algorithmic matching processes, offering a novel dynamic feedback loop for real-time adaptation.
+This work contributes a conceptual design-and-evaluation framework awaiting empirical testing within culturally adaptive heritage systems. Grounded in ACUX, ACUX-R, and context-aware recommender research (Konstantakis et al. 2022a, 2022b; Konstantakis 2023; Casillo et al. 2023), CCIM addresses settings where systems rely mainly on demographic or behavioral filtering rather than dynamic socio-cultural alignment. Unlike cultural tourism typologies designed for static market segmentation (McKercher and du Cros 2003), CCIM operationalizes personas as adjustable variables coupled to a structured feedback loop for iterative content refinement.
```

### `[P020]` MODIFIED
```diff
@@ -1 +1 @@
-The integration of UEQ-S and micro-diary methods reflects a turn toward mixed-method user experience evaluation, emphasizing both rigor and pragmatism. The approach is informed by empirical evidence suggesting that brief, targeted instruments outperform extensive questionnaires in real-world heritage contexts, where user engagement and cognitive resources are limited (Schrepp, Hinderks & Thomaschewski, 2017). Micro-diary studies complement quantitative assessment by enabling the capture of temporally situated reflections, emotional responses, and behavioral patterns that may elude standard survey methods (Bolger et al., 2003). The Geneva Emotion Wheel (GEW), although reserved for later phases due to its higher participant validation load, is acknowledged for its potential to extend affective granularity and cross-cultural applicability in future studies (Scherer, 2005).
+Integrating UEQ-S and micro-diaries balances analytical utility against respondent burden through an explicit speed-versus-granularity trade-off. The eight-item UEQ-S enables rapid post-visit and delayed screening across pragmatic and hedonic meta-dimensions while sacrificing the finer sub-scales of longer instruments (Schrepp, Hinderks and Thomaschewski 2017). Brief micro-diaries add contextualized qualitative nuance, though active mobile prompting must weigh timely recall against notification fatigue and attrition (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). The GEW therefore remains an optional, modular add-on for post-visit and +24-hour affective probing (Scherer 2005; Scherer et al. 2013), as detailed in Sections 5 and 7.
```

### `[P022]` MODIFIED
```diff
@@ -1 +1 @@
-Visitor motivations and behaviors in cultural heritage tourism are characterized by significant heterogeneity, shaped by complex psychological, social, and cultural factors (Ismail et al., 2014). Differing cultural backgrounds influence the priorities and expectations tourists bring to heritage experiences, resulting in varied benefit-seeking patterns such as education, social interaction, and escapism. This complexity raises the need for traditional one-size-fits-all models and points to the necessity of developing personalized user experience frameworks. These frameworks should consider the diversity in visitor intentions and behaviors by integrating culturally grounded segmentation to better align cultural offers with the differentiated needs and motivations of contemporary heritage tourists (McKercher & du Cros, 2003).
+Visitor motivations and behaviors in cultural heritage tourism exhibit marked heterogeneity shaped by cultural background, prior knowledge, and situational goals. Cultural tourism scholarship distinguishes visitors primarily along the centrality of culture in the decision to visit and the depth of experience sought, ranging from purposeful immersion to incidental encounters (McKercher and du Cros 2003). This variation undermines one-size-fits-all interpretation and motivates adaptive user experience frameworks tailored to differentiated visitor intentions. Integrating culturally grounded profiling therefore helps heritage sites align interpretive depth and routing with diverse audience expectations.
```

### `[P023]` MODIFIED
```diff
@@ -1 +1 @@
-Visitor interactions with exhibits contribute to shaping an overall user experience that is diverse and multifaceted. This user experience reflects the dynamic relationship between visitors and the content, influenced by individual motivations, prior knowledge, and social context. Contemporary research indicates that understanding this experiential complexity requires segmenting visitors into personas—fictional yet data-driven representations embodying typical behavioral patterns, goals, and preferences. Such personas allow museum systems to personalize content delivery and interaction modalities to fit the unique needs of different visitor groups, thereby enhancing engagement and satisfaction (Almeshari et al., 2019). These personas are typically founded on visitor motivations and perceived success criteria during museum visits, representing an essential tool for designing adaptive heritage experiences.
+Visitor interactions with exhibits contribute to shaping an overall user experience that is diverse and multifaceted. This user experience reflects the dynamic relationship between visitors and content, influenced by individual motivations, prior knowledge, and social context. Contemporary research indicates that understanding this experiential complexity benefits from segmenting visitors into personas—fictional yet data-driven representations embodying characteristic behavioral patterns, goals, and preferences. In museum contexts, personas have been constructed around visitor motivations and perceived visit success criteria to inform the design of adaptive heritage experiences (Almeshari, Dowell and Nyhan 2019), providing a structured basis for tailoring content delivery and interaction modalities to distinct visitor groups.
```

### `[P024]` MODIFIED
```diff
@@ -1 +1 @@
-The concept of Cultural User Experience (CUX) arises from this recognition, positioning user experience not only as a functional or emotional encounter but as a phenomenon deeply embedded in contextual, cultural, and social references (Konstantakis et al., 2023). CUX research explores how cultural background, attitudes, and pre-existing knowledge intersect with the design of digital heritage systems, influencing both subjective interpretation and pragmatic engagement. The value of understanding such factors is well established in HCI, tourism, and cultural informatics, in which the alignment of system behaviors and content delivery with culturally relevant expectations may significantly boost perceived authenticity and user satisfaction (McKercher & du Cros, 2003).
+Cultural User Experience (CUX) frames interaction as deeply embedded in cultural, contextual, and social references rather than solely functional usability (Konstantakis 2023). CUX scholarship examines how cultural background, attitudes, and prior knowledge shape both subjective interpretation and pragmatic engagement with digital heritage systems. Across HCI and cultural informatics, aligning system behaviors and interpretive content with culturally salient expectations is recognized as vital to perceived authenticity and meaningful participation (Konstantakis et al. 2022a; Casillo et al. 2023).
```

### `[P025]` MODIFIED
```diff
@@ -1 +1 @@
-Persona-driven adaptation has emerged as a rigorous strategy for addressing CUX needs, allowing for personalized pathways that reflect both individual and group-level cultural orientations. The ACUX (Augmented Cultural User Experience) typology offers an empirically validated set of visitor profiles—such as Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, and Leisure Seeker—each characterized by specific attitudes, interests, and interactional patterns in cultural and tourism contexts, based on UNESCO’s thesaurus. Such typologies support improved system adaptability, recommendation appropriateness, and emotional resonance by enabling systems to tailor content and interface logic to the sociocultural attributes of each persona type (Konstantakis et al., 2023).
+Persona-driven adaptation operationalizes CUX principles through pathways reflecting visitors' cultural orientations. The ACUX (Augmented Cultural User Experience) typology harmonizes eight visitor profiles—Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, and Leisure Seeker—grounded in the UNESCO Thesaurus (Konstantakis et al. 2022a; Konstantakis 2023). Building on that typology, the mobile ACUX-R recommender infers multi-profile weights from selecting at least five of 40 visiting-preference icons, permits manual slider adjustment, and allocates points of interest proportionally via a static count rule (`DISP_i = ROUNDUP(SCORE_i/100 × p_i, 0)`) (Konstantakis et al. 2022b). Whereas ACUX-R stops at static preference-based allocation, CCIM introduces brief Likert self-identification, hard situational context filters, a top-three diversity floor, and a longitudinal post-visit and +24-hour UX feedback loop.
```

### `[P026]` MODIFIED
```diff
@@ -1 +1 @@
-A brief review of the ACUX typology reveals its multi-faceted role in profiling, recommendation, and evaluation. Rather than functioning as a static segmentation tool, ACUX serves as a dynamic schema for adapting narratives, timing, and information granularity based on real-time profiling input and feedback. The migration of ACUX principles into intelligent matching models, such as the CCIM, supports the construction of adaptable and context-aware recommendation strategies, directly responding to the cultural and emotional needs of diverse audiences.
+Extending ACUX and ACUX-R into CCIM turns personas from static classification outputs into adaptable runtime variables linking profiling, context-filtered matching, and staged evaluation. Narratives, pacing, and information granularity can then respond both to explicit visitor input and to structured post-visit feedback without abandoning human curatorial control.
```

### `[P027]` REMOVED
- **Original:** In sum, the foundations of Cultural User Experience rest on a synthesis of cultural theory, HCI methodological rigor, and persona-based profiling. Such an approach provides a basis for system designers to address the authentic expectations of heritage audiences, adapting digital interventions to foster engagement, resonance, and satisfaction while maintaining methodological validity (Konstantakis et al., 2023; McKercher & du Cros, 2003).

### `[P028]` MODIFIED
```diff
@@ -1 +1 @@
-4. Importance of User Personas and Profiling in Intelligent Matching—Content and Context in Recommendation Systems
+4. User Personas and Context in Intelligent Matching
```

### `[P029]` MODIFIED
```diff
@@ -1 +1 @@
-Contemporary recommendation systems deployed in cultural heritage and tourism environments increasingly rely on user profiling mechanisms to enhance personalization and contextual relevance. Personas are fictional characters that represent real user segments, enabling designers to move beyond basic segmentation and to truly empathize with end-users. As noted by An et al. (2018), personas generated from social media data can effectively translate real user statistics into relatable profiles that inform design and content strategy. Nielsen (2013) further argues that the engaging perspective of persona creation allows design teams to envision user stories, fostering realism and facilitating deeper empathy. Moreover, Salminen et al. (2022) emphasize that personas are indispensable in moving product teams beyond generic descriptive segments, empowering them to align with distinct user attitudes, needs, and goals, which is essential for successful user-centered design.
+Contemporary recommendation systems in cultural heritage and tourism increasingly rely on user profiling to support personalization and contextual relevance. Personas—structured archetypes representing real user segments—help bridge statistical analytics and human-centered design. Data-driven approaches demonstrate how personas generated from online social media data can translate quantitative behavioral statistics into structured user profiles that inform content strategy (An et al. 2018). From a theoretical standpoint, Nielsen (2013) frames the Engaging Perspective of persona creation as a narrative lens enabling design teams to envision user stories and cultivate deeper empathy. Complementing these perspectives, a systematic review by Salminen et al. (2022) documents diverse cross-domain persona use cases—spanning product alignment, communication, and user-centered ideation—that illustrate how teams organize design decisions around distinct user attitudes and goals.
```

### `[P030]` MODIFIED
```diff
@@ -1 +1 @@
-Within recommender systems, the adoption of personas supports emotional resonance and facilitates context-aware adaptation—critical for heritage audiences whose preferences are culturally nuanced, extending beyond surface-level content attributes (McKercher & du Cros, 2003). Systems based on ACUX typology exemplify this approach, matching content recommendations to visitor profiles like the Traditionalist or Viral Seeker, thereby customizing not just content but also its presentation style and granularity (Konstantakis et al., 2023). Evidence indicates that persona-driven filtering increases user satisfaction, engagement, and perception of authenticity by aligning recommendations with visitors’ cultural backgrounds and intrinsic motivations.
+Heritage audiences differ markedly in the centrality of culture to their visit and the depth of experience they pursue (McKercher and du Cros 2003), making persona-informed adaptation essential in recommender design. ACUX-based approaches map interpretive content to distinct multi-profile affinities such as Traditionalist or Viral Seeker, guiding item selection, narrative register, and information granularity (Konstantakis et al. 2022a, 2022b; Konstantakis 2023). Aligning delivery with cultural orientations and visitor motivations aims to strengthen perceived relevance and authenticity while acknowledging that preferences shift across visits and companions.
```

### `[P031]` MODIFIED
```diff
@@ -1 +1 @@
-Recent advances in context-aware recommender systems demonstrate that the integration of situational and user context significantly enhances the personalization and relevance of recommendations, particularly in cultural heritage applications. By considering diverse contextual inputs—such as user location, time, or social situation—these systems craft nuanced recommendations that more closely align with the real-world needs and scenarios faced by visitors (Casillo et al., 2021).
+Recent surveys of context-aware recommender systems likewise confirm that incorporating situational inputs—such as location, remaining time, crowding, and social setting—improves personalization responsiveness across heritage venues (Casillo et al. 2023). Synthesizing item attributes with real-time context nonetheless requires socio-cultural framing to remain interpretively coherent rather than merely efficient. Building on that foundation, CCIM pairs situational constraints with weighted ACUX personas and ongoing UX feedback to balance feasibility with experiential resonance. Table 1 contrasts this approach with traditional content-based filtering.
```

### `[P032]` REMOVED
- **Original:** Ultimately, persona-driven, context-sensitive matching systems serve a dual role: optimizing recommendation relevance and fostering deeper emotional engagement. This underscores the ongoing need for heritage and tourism recommender systems to employ advanced, culturally attuned user models that synthesize both content and context. Compared to traditional content-based filtering, this approach introduces cultural context as a core variable, representing a novel contribution over prior models limited to behavioral data (Casillo et al., 2021).

### `[P033]` MODIFIED
```diff
@@ -1 +1 @@
-Table 1 -  Comparison of Content-Based Filtering and Context-Aware with Personas
+Table 1 - Comparison of Content-Based Filtering and Context-Aware with Personas
```

### `[P034]` MODIFIED
```diff
@@ -1 +1 @@
-5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens
+5. Emotion Modeling: The Geneva Emotion Wheel as an Optional Extension
```

### `[P035]` MODIFIED
```diff
@@ -1 +1 @@
-Contemporary recommendation systems deployed in cultural heritage and tourism environments increasingly rely on user profiling mechanisms to enhance personalization and contextual relevance. Personas are fictional characters that represent real user segments, enabling designers to move beyond basic segmentation and to truly empathize with end-users. As noted by An et al. (2018), personas generated from social media data can effectively translate real user statistics into relatable profiles that inform design and content strategy. Nielsen (2013) further argues that the engaging perspective of persona creation allows design teams to envision user stories, fostering realism and facilitating deeper empathy. Moreover, Salminen et al. (2022) emphasize that personas are indispensable in moving product teams beyond generic descriptive segments, empowering them to align with distinct user attitudes, needs, and goals, which is essential for successful user-centered design.
+Emotions are multi-componential cognitive–affective processes driven by subjective appraisal rather than simple valence ratings, making affective modeling valuable for examining how visitors interpret cultural heritage (Scherer 2005). Within the CCIM framework, the Geneva Emotion Wheel (GEW) serves as an optional, modular add-on rather than a mandatory core instrument. Grounded in appraisal theory, the standard GEW arranges 20 discrete emotion families along two axes—valence and control/power—with five radial intensity circles plus 'None' and 'Other' options (Scherer 2005; Scherer et al. 2013).
```

### `[P036]` MODIFIED
```diff
@@ -1 +1 @@
-Within recommender systems, the adoption of personas supports emotional resonance and facilitates context-aware adaptation—critical for heritage audiences whose preferences are culturally nuanced, extending beyond surface-level content attributes (McKercher & du Cros, 2003). Systems based on ACUX typology exemplify this approach, matching content recommendations to visitor profiles like the Traditionalist or Viral Seeker, thereby customizing not just content but also its presentation style and granularity (Konstantakis et al., 2023). Evidence indicates that persona-driven filtering increases user satisfaction, engagement, and perception of authenticity by aligning recommendations with visitors’ cultural backgrounds and intrinsic motivations.
+Rather than completing 20 separate ratings, GEW respondents selectively mark the intensity of one experienced emotion or a blend of several families, or select 'None' or 'Other' (Scherer et al. 2013). Even selective scanning of 20 circular labels imposes higher visual and cognitive effort on mobile screens than an eight-item semantic differential scale, risking fatigue if administered across every touchpoint. CCIM therefore reserves the optional GEW add-on strictly for post-visit and +24-hour stages (Figure 2), allowing evaluations to pair affective diagnostics with core UEQ-S and micro-diary data when study goals warrant deeper emotional probing.
```

### `[P037]` MODIFIED
```diff
@@ -1 +1 @@
-Recent advances in context-aware recommender systems demonstrate that the integration of situational and user context significantly enhances the personalization and relevance of recommendations, particularly in cultural heritage applications. By considering diverse contextual inputs—such as user location, time, or social situation—these systems craft nuanced recommendations that more closely align with the real-world needs and scenarios faced by visitors (Casillo et al., 2021).
+Standard GEW families—such as interest, admiration, pleasure, contentment, and disappointment—can help examine how ACUX-aligned heritage content resonates across weighted personas (Konstantakis et al. 2022a), while 'Other' accommodates domain-specific states such as awe or nostalgia. Empirical studies should assess whether adding the optional GEW enriches interpretive insight without depressing completion rates, and any simplified mobile layout remains an unvalidated adaptation requiring dedicated psychometric testing before operational use.
```

### `[P038]` REMOVED
- **Original:** Ultimately, persona-driven, context-sensitive matching systems serve a dual role: optimizing recommendation relevance and fostering deeper emotional engagement. This underscores the ongoing need for heritage and tourism recommender systems to employ advanced, culturally attuned user models that synthesize both content and context. Compared to traditional content-based filtering, this approach introduces cultural context as a core variable, representing a novel contribution over prior models limited to behavioral data (Casillo et al., 2021).

### `[P040]` MODIFIED
```diff
@@ -1 +1 @@
-User profiling grounded in cultural personas is essential for enhancing recommendation accuracy and emotional relevance within cultural heritage systems. The ACUX typology offers a detailed set of personas reflecting distinct cultural orientations, motivations, and preferences. Among these, the Traditionalist persona exemplifies a visitor archetype deeply connected to local customs, values authentic cultural immersion, and prefers experiences away from mainstream tourist paths (Konstantakis et al., 2022).
+Persona-grounded profiling structures recommendation relevance around visitors' cultural orientations, motivations, and interpretive expectations. Within the ACUX typology, the Traditionalist exemplifies a visitor drawn to local customs, vernacular history, and quieter experiences beyond headline tourist corridors (Konstantakis et al. 2022a). Consider an illustrative multi-zone open-air archaeological park and adjacent site museum combining a monumental main route with excavated artisan workshops, epigraphic displays, and local conservation and craft narratives.
```

### `[P041]` MODIFIED
```diff
@@ -1 +1 @@
-Profiling a Traditionalist involves capturing variables such as preference for local cuisine, language engagement, avoidance of overtly commercialized routes, and interest in heritage preservation. This persona’s feedback can directly inform CCIM algorithms, enabling refinements that emphasize content with cultural depth, historical authenticity, and community connections. For example, recommendations may prioritize lesser-known heritage sites, traditional festivals, or local storytelling events that resonate emotionally with the Traditionalist’s values.
+In this scenario, Traditionalist-leaning profiling captures affinities for community heritage, preservation practices, local language cues, and less congested zones. Applying CCIM's context filters (Section 8), when a visitor with elevated Traditionalist and Archaeologist weights arrives with 90 minutes available during peak midday crowding, the system down-ranks congested monumental stops and elevates shaded workshop remains, epigraphic case labels, and curator notes on traditional masonry restoration. A secondary diversity slot still surfaces one concise monumental overview so multi-zone spatial orientation and discovery remain intact.
```

### `[P042]` MODIFIED
```diff
@@ -1 +1 @@
-Empirical studies in heritage contexts corroborate the value of such persona-based profiling. Measuring visitors’ cognitive and emotional responses through questionnaires or physiological metrics validates how closely the Traditionalist’s experiential expectations align with system-generated recommendations (Garzón-Paredes & Royo-Vela, 2023). Thus, the Traditionalist walk-through demonstrates the practical synthesis of cultural profiling with intelligent matching to create personalized heritage experiences that are meaningful and memorable. This extends prior typologies by incorporating multi-profile harmonization, allowing visitors to match multiple personas dynamically (Konstantakis et al., 2022).
+Empirical heritage research demonstrates the value of tracking cognitive and emotional appraisals across visit stages using questionnaires alongside physiological indicators (Royo-Vela and Garzón-Paredes 2023). Consistent with ACUX's multi-profile model—allowing weighted affinities across personas rather than one fixed label (Konstantakis et al. 2022a)—this walk-through shows how profiling inputs, situational filtering, and post-visit UX feedback iterate toward adapted archaeological content delivery (Figure 1).
```

### `[P043]` MODIFIED
```diff
@@ -1 +1 @@
-Figure 1 - Profiling to Matching Process (Descriptive: Variables → ACUX Matching → Feedback Loop → Refined Recommendations)
+Figure 1 - Profiling to Matching Process (Variables → ACUX Matching → Feedback Loop → Refined Recommendations).
```

### `[P044]` MODIFIED
```diff
@@ -1 +1 @@
-7. Integrating UEQ-S and Micro-Diary Studies for Holistic, Low-Burden User Experience Evaluation
+7. Integrating UEQ-S and Micro-Diary Evaluation
```

### `[P045]` MODIFIED
```diff
@@ -1 +1 @@
-User experience evaluation in cultural heritage contexts encounters challenges from limited attention spans and dynamic environments (Mark, 2023). To address these, a mixed-methods framework integrates the User Experience Questionnaire–Short (UEQ-S) and Micro-Diary studies, combining quantitative efficiency with qualitative depth. The UEQ-S, derived from the full UEQ, enables fast assessments via 8 items in pragmatic and hedonic scales, offering high validity and reliability ((Schrepp, Hinderks & Thomaschewski, 2017). Administration takes under two minutes, ideal for heritage settings where fatigue reduces data quality; evidence highlights the need for brief tools over lengthy ones (Hinderks et al., 2019).
+Heritage UX evaluation operates in dynamic, distraction-rich settings where situated fatigue can erode survey completion (Section 2). To balance analytical rigor with low burden, CCIM pairs the User Experience Questionnaire–Short (UEQ-S) with brief reflective micro-diaries to evaluate the CCIM-supported mobile recommendation interface and its delivered interpretive guidance—not the underlying heritage site alone. Derived from the 26-item UEQ, the eight-item UEQ-S assesses pragmatic and hedonic quality across two meta-dimensions, trading six granular sub-scales for rapid administration during time-constrained visits (Schrepp, Hinderks and Thomaschewski 2017).
```

### `[P046]` MODIFIED
```diff
@@ -1 +1 @@
-Complementing UEQ-S, Micro-Diary studies capture brief qualitative responses post-experience, revealing temporal nuances like emotional fluctuations inaccessible to surveys (Bolger et al., 2003). Low-load prompts—e.g., “What was on your mind before the visit?” or “Describe a memorable moment”—elicit feedback without burden, with timed notifications boosting rates (Spillers, 2023; Travis & Hodgson, 2023).Triangulating Micro-Diary data with UEQ-S deepens insights; diaries explain scores, identifying pain points for better interpretability (User Interviews, 2024). Analysis uses thematic coding, aided by multimedia tools for richer data. This synergy combats fatigue, delivering robust, ecologically valid results in complex settings (Travis & Hodgson, 2023). UEQ-S's structure ensures minimal effort and outperforms longer scales in pressured contexts, scaling for mixed-method pipelines (Schrepp et al., 2017).
+Complementing UEQ-S, reflective micro-diaries gather short qualitative entries across pre-visit, post-visit, and +24-hour phases to surface evolving interpretive and affective nuances compared with single summative surveys (Bolger, Davis and Rafaeli 2003). Lightweight prompts—such as "What was on your mind before the visit?" or "Describe a memorable moment"—adapt mobile experience sampling principles for active mobile prompting while capping notifications to limit burden and attrition, separating CCIM's three-point sequence from intensive daily sampling (van Berkel, Ferreira and Kostakos 2017). Because no data are collected mid-visit and the +24-hour entry remains retrospective, these prompts attenuate rather than eliminate recall bias. Triangulating thematically coded diaries with UEQ-S scores contextualizes pragmatic–hedonic ratings, leaving ecological validity—how accurately the protocol reflects visitors' natural, unconstrained heritage behavior—untested prior to field trials.
```

### `[P047]` MODIFIED
```diff
@@ -1 +1 @@
-In agile approaches for evolving needs, UEQ-S fits sprints for frequent assessments, triangulated with diaries to refine personas (Bolger et al., 2003; Konstantakis et al., 2022). This enhances validity per HCI practices, enabling rapid decisions and inclusive designs (Travis & Hodgson, 2023; Garzón-Paredes & Royo-Vela, 2023). Novelty stems from feedback loops outperforming static methods.
+Pairing rapid UEQ-S screening with brief micro-diaries supports iterative persona refinement between single post-hoc surveys and intrusive continuous tracking. Table 2 maps the unchanged original eight UEQ-S items onto illustrative examples for evaluating CCIM's recommendation interface and interpretive delivery.
```

### `[P048]` MODIFIED
```diff
@@ -1 +1 @@
-Table 2 -  UEQ-S Items and Examples in Cultural UX
+Table 2 - Original UEQ-S Items and Illustrative Cultural UX Examples for the CCIM Recommendation Interface (adapted from Schrepp, Hinderks and Thomaschewski 2017; original eight item pairs unchanged).
```

### `[P049]` REMOVED
- **Original:** The UEQ-S and Micro-Diary toolkit tailors to heritage UX, capturing satisfaction alongside cultural resonance and engagement, innovating by better handling attention limits (Mark, 2023).

### `[P050]` MODIFIED
```diff
@@ -1 +1 @@
-8. Proposed Framework for User Experience Evaluation in Cultural Heritage and Tourism
+8. The CCIM Design-and-Evaluation Framework
```

### `[P051]` MODIFIED
```diff
@@ -1 +1 @@
-This chapter introduces a conceptual framework for evaluating user experience (UX) within cultural heritage and tourism environments. Designed to be exploratory and adaptable, the framework integrates typological profiling, concise standardized UX instruments, and qualitative micro-diary studies at three temporal stages: pre-visit, post-visit, and 24 hours after the visit. Rather than relying on existing datasets, this approach offers a methodological blueprint for future empirical investigation and data-driven system enhancements. Participants are recruited from diverse heritage samples, with data collection via mobile apps, algorithm outline focusing on CCIM matching, and ethics ensuring informed consent, anonymization, and GDPR compliance. No results are assumed; this is conceptual.
+This section specifies CCIM as a conceptual design-and-evaluation framework combining a transparent socio-cultural matching mechanism with a three-stage evaluation protocol awaiting empirical testing in heritage settings. Across pre-visit, post-visit, and +24-hour phases, the protocol sequences ACUX profiling and micro-diaries prior to entry, followed by UEQ-S, micro-diaries, and the optional GEW add-on afterward (Figure 2). Intended for mobile deployment, the workflow embeds GDPR-aligned safeguards including data minimization, explicit informed consent, pseudonymization during longitudinal linkage, and user-correctable profiles (Section 9.2).
```

### `[P052]` MODIFIED
```diff
@@ -1 +1 @@
-Step 1: Participant Profiling: ACUX Typology: The evaluation begins by classifying participants with the ACUX Typology, leveraging a Likert-scale interface for self-identification of preferences (Konstantakis et al., 2022). This supports personalized prompts tailored to cultural orientation.
+Step 1: Participant Profiling (ACUX Typology): Building on the UNESCO-aligned eight-persona ACUX typology and ACUX-R baseline (Konstantakis et al. 2022a, 2022b), CCIM replaces icon-only initialization with an eight-item, five-point Likert self-identification sheet (Supplementary File S1) whose normalized weights visitors can inspect and override directly.
```

### `[P053]` MODIFIED
```diff
@@ -1 +1 @@
-Step 2: UX Instruments: UEQ-S is deployed pre- visit,  post-visit and 24 hours later to quantify pragmatic and hedonic factors with validated reliability (Schrepp, Hinderks & Thomaschewski, 2017; Hinderks et al., 2019). Adapted GEW is deployed pre- visit,  post-visit and 24 hours later. Dual administration captures temporal changes. For emotional mapping, GEW is adapted into bipolar pairs (e.g., Hate–Love) rated 1–10 for quick assessment (Sacharin et al., 2012).
+Step 2: UX Instruments: Consistent with Figure 2, pre-visit administration includes only ACUX Likert self-identification and a micro-diary prompt. Post-visit and +24-hour stages apply the eight-item UEQ-S targeting the CCIM recommendation interface and delivered interpretive guidance (Schrepp, Hinderks and Thomaschewski 2017), paired optionally with the standard 20-family GEW allowing selective intensity marking plus 'None' and 'Other' (Scherer 2005; Scherer et al. 2013). Any simplified mobile GEW variant requires dedicated psychometric validation before deployment. Completion-time and attrition estimates should be established in future pilot testing.
```

### `[P054]` MODIFIED
```diff
@@ -1 +1 @@
-Step 3: Micro-Diary Study Design: Micro-diaries are integrated at all stages with brief questions on behavior and sentiment, delivered via notifications (User Interviews, 2024). Examples: Pre-visit - “What influenced your choices?”; Post-visit - “What impressions stayed?”; 24-hour - “What stands out now?”
+Step 3: Micro-Diary Study Design: Brief reflective entries span pre-visit ("What influenced your choices?"), post-visit ("What impressions stayed?"), and +24-hour ("What stands out now?") checkpoints via paced active mobile prompting designed to moderate notification burden (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017).
```

### `[P055]` MODIFIED
```diff
@@ -1 +1 @@
-Step 4: Data Collection and Analysis (Future Work): Future implementation involves thematic coding, emotion mapping, and triangulation with ACUX for adaptive design. Hypotheses: Persona-refined recommendations increase UEQ-S scores by 15%; diaries reveal 20% more nuances than surveys alone.
+Step 4: Data Collection and Analysis (Future Work): Planned empirical analysis integrates UEQ-S modeling, micro-diary thematic coding, optional GEW mapping, and ACUX triangulation. Rather than presuming numeric targets before pilot data exist, two directional Research Propositions guide future evaluation: (P1) context-filtered, CCIM-refined recommendations will yield higher post-visit and +24-hour UEQ-S pragmatic and hedonic scores than a non-persona static baseline; and (P2) triangulating three-stage micro-diaries with UEQ-S will identify interpretive and affective nuances not surfaced by UEQ-S ratings alone.
```

### `[P056]` MODIFIED
```diff
@@ -1 +1 @@
-Case studies illustrate: In museum mixed-reality exhibits, co-designed interactions enhanced ICH engagement (Vosinakis, 2025). A heritage PWA used UEQ-S and diaries for iterative refinements, improving satisfaction (Othman et al., 2024).
+Two recent heritage studies clarify CCIM's complementary positioning and design inputs. From the evaluation by Othman et al. (2024) of a cultural heritage progressive web app (N = 239) using a hybrid full UEQ and Importance–Performance Analysis (IPA), CCIM retains the value of pairing structured UX diagnostics with actionable prioritization while compressing the survey instrument to UEQ-S plus micro-diaries to lower mobile visit burden. Similarly, three museum mixed-reality case studies for intangible cultural heritage reported by Vosinakis and Koutsabasis (2025) inform how adaptive interpretive layers can operate alongside spatial exhibits and curatorial workflows, illustrating concrete environments—alongside the archaeological park scenario in Section 6—where CCIM's matching and evaluation cycle can later be embedded.
```

### `[P057]` MODIFIED
```diff
@@ -1 +1 @@
-Figure 2 - CCIM Methodology.
+Figure 2 - CCIM Methodology: Pre-Visit (ACUX Likert affinity ratings and Micro-Diary only), Post-Visit and +24h (UEQ-S, Micro-Diary, and optional standard GEW), analysis, and recommendation adaptation.
```

### `[P058]` MODIFIED
```diff
@@ -1 +1 @@
-9. Applicability to Cultural Heritage and Tourism Settings, Future Prospects, Discussion and Conclusion
+9. Discussion, Limitations, and Conclusion
```

### `[P059]` MODIFIED
```diff
@@ -1 +1 @@
-UX evaluation frameworks must account for real-world variability in contexts like mobile kiosks, AR tours, and rural sites (Raptis et al., 2019). Kiosks enable immediate feedback; AR blends immersion with adaptive prompting; rural solutions use offline caching for accessibility (Serafin et al., 2023). Claims are justified by literature, not overstated. Future directions include ML integration for real-time personalization, fostering inclusive tourism. Broader applications in smart tourism align with digital trends. This work's novelty—CCIM with low-burden mixed methods—fills gaps in prior studies (e.g., Konstantakis et al., 2023), hypothesizing improved engagement metrics in trials. This research advances a culturally contextualized intelligent matching (CCIM) model grounded in the ACUX persona typology, integrated with low-burden UX evaluation tools like UEQ-S and micro-diary studies. By synthesizing cultural user experience foundations, persona-driven profiling, emotion modeling via the Geneva Emotion Wheel, and mixed-method pipelines, the framework addresses gaps in personalization for heterogeneous heritage visitors. The novelty lies in its dynamic, context-aware approach that enhances recommendation relevance, emotional resonance, and ecological validity while mitigating attention fatigue. Overall, this conceptual work provides a robust foundation for adaptive systems in cultural informatics and HCI, demonstrating potential to boost authenticity, engagement, and satisfaction in tourism domains (Konstantakis et al., 2023; Schrepp et al., 2017; Bolger et al., 2003). Several implications and open questions emerge from this framework. How can persona profiling ethically avoid cultural stereotypes while promoting inclusivity for diverse groups? The balance between advanced technologies like AR and accessibility in rural settings invites debate, especially on data privacy in feedback loops. Scalability of mixed methods in agile pipelines raises issues of integration with heritage platforms and interdisciplinary collaboration among HCI specialists, curators, and users. These discussions highlight equitable digital evolution in heritage, potential biases in emotion modeling, and socio-economic effects on tourism (Raptis et al., 2019; Serafin et al., 2023). Future efforts should focus on empirical trials in varied contexts, testing hypotheses of 15-30% gains in metrics like UEQ-S scores and retention. Integrating machine learning for personalization could leverage multi-modal data to predict needs and enrich narratives. Expand to smart tourism sectors like hospitality and gastronomy for cross-industry insights, targeting underrepresented users and sustainable practices. Investigate phased GEW deployment for detailed affective insights, offline features for equity, and long-term UX studies. This path advances seamless, inclusive experiences, merging innovation with ethical considerations (Konstantakis et al., 2023).
+Operationalizing CCIM across heritage venues requires adapting both interface pacing and technical architecture to local infrastructure. Shared kiosks in high-throughput site museums favor rapid walk-up profiling and brief immediate ratings, whereas augmented and mixed-reality tours must coordinate adaptive narration with visitors' cognitive load. Empirical work on mixed-reality heritage games shows that individual differences in cognitive processing shape players' behavior and immersion, underscoring why adaptive delivery cannot rest on uniform interaction assumptions (Raptis, Fidas and Avouris 2018). Open-air archaeological parks and rural sites add further constraints—uneven signage, weather exposure, and intermittent cellular coverage—requiring local caching, pre-loaded curatorial packs, and offline-first diary capture with deferred synchronization so guidance degrades gracefully without continuous connectivity.
```

### `[P061]` MODIFIED
```diff
@@ -1 +1 @@
-The authors declare that they comply with the PCI rule of having no financial conflicts of interest in relation to the content of the article.
+The authors have no competing interests to declare.
```

### `[P065]` MODIFIED
```diff
@@ -1 +1 @@
-Casillo M, Massimo De Santo, Lombardi M, Mosca R, Santaniello D, Valentino C (2021) Recommender systems and digital storytelling to enhance tourism experience in cultural heritage sites. In Proceedings of IEEE International Smart Computing Conference (SMARTCOMP), 323–328. https://doi.org/10.1109/SMARTCOMP52413.2021.00067
+Almeshari, M, Dowell, J and Nyhan, J (2019) Using personas to model museum visitors. In: *Adjunct Publication of the 27th Conference on User Modeling, Adaptation and Personalization (UMAP '19 Adjunct)*, pp. 401–405. ACM. https://doi.org/10.1145/3314183.3323867
```

### `[P066]` MODIFIED
```diff
@@ -1 +1 @@
-Almeshari M, Dowell J, Nyhan J (2019) Using personas to model museum visitors. In Proceedings of the 27th ACM International Conference on User Modeling, Adaptation and Personalization Adjunct, 401–405. ACM. https://doi.org/10.1145/3314183.3323867
+An, J, Kwak, H, Jung, S, Salminen, J, Admad, M and Jansen, BJ (2018) Imaginary people representing real numbers: Generating personas from online social media data. *ACM Transactions on the Web*, 12(4): Article 27. https://doi.org/10.1145/3265986
```

### `[P067]` MODIFIED
```diff
@@ -1 +1 @@
-An J, Kwak H, Jung S, Salminen J, Admad M, Jansen BJ (2018) Imaginary people representing real numbers: Generating personas from online social media data. ACM Transactions on the Web, 12(4), 1–26. https://doi.org/10.1145/3265986
+Bolger, N, Davis, A and Rafaeli, E (2003) Diary methods: Capturing life as it is lived. *Annual Review of Psychology*, 54: 579–616. https://doi.org/10.1146/annurev.psych.54.101601.145030
```

### `[P068]` MODIFIED
```diff
@@ -1 +1 @@
-Bolger N, Davis A, Rafaeli E (2003) Diary methods: Capturing life as it is lived. Annual Review of Psychology, 54(1), 579–616. https://doi.org/10.1146/annurev.psych.54.101601.145030
+Casillo, M, Colace, F, Conte, D, Lombardi, M, Santaniello, D and Valentino, C (2023) Context-aware recommender systems and cultural heritage: A survey. *Journal of Ambient Intelligence and Humanized Computing*, 14(4): 3109–3127. https://doi.org/10.1007/s12652-021-03438-9
```

### `[P069]` MODIFIED
```diff
@@ -1 +1 @@
-Cao S (2024) Emotion and cognition: On the cognitive processing model of nostalgia. Frontiers in Psychology, 15, 1440536. https://doi.org/10.3389/fpsyg.2024.1440536
+Dabbish, L, Mark, G and González, VM (2011) Why do I keep interrupting myself? Environment, habit and self-interruption. In: *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '11)*, pp. 3127–3130. ACM. https://doi.org/10.1145/1978942.1979405
```

### `[P070]` MODIFIED
```diff
@@ -1 +1 @@
-Casillo M, Colace F, Conte D, Lombardi M, Santaniello D, Valentino C (2021) Context-aware recommender systems and cultural heritage: A survey. Journal of Ambient Intelligence and Humanized Computing, 14(4), 3109–3127. https://doi.org/10.1007/s12652-021-03438-9
+Konstantakis, M (2023) Augmented cultural user experience – ACUX. In: *CHIGREECE 2023: 2nd International Conference of the ACM Greek SIGCHI Chapter*, pp. 1–5. ACM. https://doi.org/10.1145/3609987.3610017
```

### `[P071]` MODIFIED
```diff
@@ -1 +1 @@
-Garzón-Paredes A, Royo-Vela M (2023) Effects of heritage on destination image: Multi-method research based on an appraisal approach to emotional response in-situ. Journal of Heritage Tourism. https://doi.org/10.1080/1743873X.2023.2178926
+Konstantakis, M, Christodoulou, Y, Alexandridis, G, Teneketzis, A and Caridakis, G (2022a) ACUX typology: A harmonisation of cultural-visitor typologies for multi-profile classification. *Digital*, 2(3): 365–378. https://doi.org/10.3390/digital2030020
```

### `[P072]` MODIFIED
```diff
@@ -1 +1 @@
-Schrepp M, Hinderks A, Thomaschewski J (2017) Construction of a benchmark for the user experience questionnaire (UEQ). International Journal of Interactive Multimedia and Artificial Intelligence, 4(4), 40–44. https://doi.org/10.9781/ijimai.2017.445
+McKercher, B and du Cros, H (2003) Testing a cultural tourism typology. *International Journal of Tourism Research*, 5(1): 45–58. https://doi.org/10.1002/jtr.417
```

### `[P073]` MODIFIED
```diff
@@ -1 +1 @@
-Ismail N, Masron T, Ahmad A (2014) Understanding cultural heritage visitor behavior: The case of Melaka as World Heritage City. Procedia - Social and Behavioral Sciences, 130, 1–10. https://doi.org/10.1016/j.sbspro.2014.04.001
+Nielsen, L (2013) *Personas – User focused design*. Springer. https://doi.org/10.1007/978-1-4471-4084-9
```

### `[P074]` MODIFIED
```diff
@@ -1 +1 @@
-Konstantakis, M., Michalakis, K., Aliprantis, J., Kalatha, E., Moraitou, E., & Caridakis, G. (2018, July). A methodology for optimised cultural user personas experience-CURE architecture. In Proceedings of the 32nd International BCS Human Computer Interaction Conference. BCS Learning & Development.
+Othman, MK, Norman Anuar, N, Barawi, MH, Yahya, ASA-H and Abdul Manaf, AA (2024) A comprehensive user experience analysis of cultural heritage progressive web app using a hybrid UEQ-IPA approach. *ACM Journal on Computing and Cultural Heritage*, 17(2): 1–19. https://doi.org/10.1145/3647998
```

### `[P075]` MODIFIED
```diff
@@ -1 +1 @@
-Konstantakis, M., Aliprantis, J., Michalakis, K., & Caridakis, G. (2018, September). Recommending user experiences based on extracted cultural personas for mobile applications-REPEAT methodology. In MobileCH@ mobile HCI.
+Raptis, GE, Fidas, C and Avouris, N (2018) Effects of mixed-reality on players' behaviour and immersion in a cultural tourism game: A cognitive processing perspective. *International Journal of Human-Computer Studies*, 114: 69–79. https://doi.org/10.1016/j.ijhcs.2018.02.003
```

### `[P076]` MODIFIED
```diff
@@ -1 +1 @@
-Konstantakis M, Christodoulou Y, Alexandridis G, Teneketzis A, Caridakis G (2022) ACUX typology: A harmonisation of cultural-visitor typologies for multi-profile classification. Digital, 2(3), 365–378. https://doi.org/10.3390/digital2030020
+Royo-Vela, M and Garzón-Paredes, A-R (2023) Effects of heritage on destination image: Multi-method research based on an appraisal approach to emotional response in-situ. *Journal of Heritage Tourism*, 18(4): 531–555. https://doi.org/10.1080/1743873X.2023.2178926
```

### `[P077]` MODIFIED
```diff
@@ -1 +1 @@
-Konstantakis M (2023) Augmented cultural user experience – ACUX. 1–5. https://doi.org/10.1145/3609987.3610017
+Salminen, J, Guan, KW, Jung, S-G and Jansen, BJ (2022) Use cases for design personas: A systematic review and new frontiers. In: *Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems (CHI '22)*, Article 543, pp. 1–21. ACM. https://doi.org/10.1145/3491102.3517589
```

### `[P078]` MODIFIED
```diff
@@ -1 +1 @@
-Mark G (2023) Attention span: Finding focus for a fulfilling life. HarperCollins UK.
+Scherer, KR (2005) What are emotions? And how can they be measured? *Social Science Information*, 44(4): 695–729. https://doi.org/10.1177/0539018405058216
```

### `[P079]` MODIFIED
```diff
@@ -1 +1 @@
-McKercher B, du Cros H (2003) Testing a cultural tourism typology. International Journal of Tourism Research, 5(1), 45–58. https://doi.org/10.1002/jtr.417
+Scherer, KR, Shuman, V, Fontaine, JJR and Soriano, C (2013) The GRID meets the Wheel: Assessing emotional feeling via self-report. In: Fontaine, JJR, Scherer, KR and Soriano, C (eds.), *Components of emotional meaning: A sourcebook*, pp. 281–298. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199592746.003.0019
```

### `[P080]` MODIFIED
```diff
@@ -1 +1 @@
-Nielsen L (2013) Personas – User focused design. Springer. https://doi.org/10.1007/978-1-4471-4084-9
+Schrepp, M, Hinderks, A and Thomaschewski, J (2017) Design and evaluation of a short version of the User Experience Questionnaire (UEQ-S). *International Journal of Interactive Multimedia and Artificial Intelligence*, 4(6): 103–108. https://doi.org/10.9781/ijimai.2017.09.001
```

### `[P081]` MODIFIED
```diff
@@ -1 +1 @@
-Othman MK, Nogo IR, Borhan MM, Husin Z, Rusdi SD, Abdullah SAC, Aminuddin A, Ismail N (2024) A comprehensive user experience analysis of cultural heritage progressive web app using a hybrid UEQ-IPA approach. ACM Journal on Computing and Cultural Heritage, 17(2), 1–22. https://doi.org/10.1145/3647998
+van Berkel, N, Ferreira, D and Kostakos, V (2017) The experience sampling method on mobile devices. *ACM Computing Surveys*, 50(6): Article 93, 1–40. https://doi.org/10.1145/3123988
```

### `[P082]` MODIFIED
```diff
@@ -1 +1 @@
-Raptis GE, Fidas C, Avouris N (2019) Effects of mixed-reality on players' behaviour and immersion in a cultural tourism game: A cognitive processing perspective. International Journal of Human-Computer Studies, 126, 69–79. https://doi.org/10.1016/j.ijhcs.2018.02.003
+Vosinakis, S and Koutsabasis, P (2025) Conveying intangible cultural heritage via mixed-reality installations in museums: Reflections from three case studies. In: Liarokapis, F, Shehade, M, Aristidou, A and Chrysanthou, Y (eds.), *Interactive media for cultural heritage*, pp. 3–26. Springer Nature Switzerland. https://doi.org/10.1007/978-3-031-61018-9_1
```

### `[P083]` REMOVED
- **Original:** Saariluoma P, Jokinen JPP (2014) Emotional dimensions of user experience: A user psychological analysis. International Journal of Human-Computer Studies, 72(12), 859–869. https://doi.org/10.1080/10447318.2013.858460

### `[P084]` REMOVED
- **Original:** Sacharin V, Schlegel K, Scherer KR (2012) Geneva emotion wheel rating study. Center for Person, Kommunikation, Aalborg University, NCCR Affective Sciences. Aalborg University, Aalborg.

### `[P085]` REMOVED
- **Original:** Salminen J, Guan KW, Jung SG, Jansen BJ (2022) Use cases for design personas: A systematic review and new frontiers. In Proceedings of the CHI Conference on Human Factors in Computing Systems (Article 265, 1–21). ACM. https://doi.org/10.1145/3491102.3517589

### `[P086]` REMOVED
- **Original:** Scherer KR (2005) What are emotions? And how can they be measured? Social Science Information, 44(4), 695–729. https://doi.org/10.1177/0539018405058216

### `[P087]` REMOVED
- **Original:** Schrepp M, Hinderks A, Thomaschewski J (2017) Design and evaluation of a short version of the user experience questionnaire (UEQ-S). International Journal of Interactive Multimedia and Artificial Intelligence, 4(6), 103–108. https://doi.org/10.9781/ijimai.2017.09.001

### `[P088]` REMOVED
- **Original:** Huang X, Li Y, Tian F (2025) Enhancing user experience in interactive virtual museums for cultural heritage learning through extended reality: The case of Sanxingdui bronzes. IEEE Access, 1–1. https://doi.org/10.1109/access.2025.3556938

### `[P089]` REMOVED
- **Original:** Spillers F (2023) Power of diary studies in UX research. Experience Dynamics. https://frankspillers.com/power-of-diary-studies-in-ux-research/

### `[P090]` REMOVED
- **Original:** Travis D, Hodgson P (2023) Think like a UX researcher. https://doi.org/10.1201/9781003411116

### `[P091]` REMOVED
- **Original:** User Interviews (2024) Diary studies: A guide to longitudinal UX research. https://www.userinterviews.com/ux-research-field-guide-chapter/diary-studies

### `[P092]` REMOVED
- **Original:** Vosinakis S (2025) (Co)designing mixed reality experiences for the enrichment of intangible cultural heritage in museum exhibits: Conceptual framework, (co)design methods, and case studies [Doctoral dissertation]. National Archive of Ph.D. Theses. https://www.didaktorika.gr/eadd/handle/10442/59465

### `[P093]` ADDED
- **Revised:** Longitudinal profiling raises substantive privacy and data-governance obligations under the General Data Protection Regulation (GDPR). Because linking pre-visit, post-visit, and +24-hour entries requires a persistent identifier, CCIM specifies pseudonymous study IDs stored separately from contact tokens rather than claiming true anonymization during active data collection; datasets should be anonymized after linkage where research designs permit, with explicit retention limits and straightforward withdrawal or deletion controls. Because *Religious Seeker* affinities and open-ended micro-diary entries may reveal sensitive beliefs or personal circumstances potentially engaging GDPR Article 9 special-category protections, deployments require explicit, granular consent, minimal free-text guidance, and clear human-oversight procedures for de-identification prior to qualitative coding. Visitors who decline profiling or longitudinal follow-up must retain full access to a non-personalized site guide so participation remains genuinely voluntary.

### `[P094]` ADDED
- **Revised:** As a pre-empirical contribution, CCIM has not undergone human-subject field trials; its matching effectiveness, completion rates, attrition dynamics, and ecological validity remain untested pending live deployment. Cross-cultural translation and measurement equivalence pose immediate methodological risks because official University of Geneva GEW documentation currently lists full validated packages with instructions only in English, French, and German, with no validated Greek instrument yet available, requiring forward–backward translation and psychometric verification before Greek or multilingual trials. Voluntary mobile studies also face self-selection toward digitally confident visitors and selective +24-hour dropout, potentially biasing post-visit comparisons unless attrition is tracked transparently. Furthermore, involving minors requires dedicated parental-consent workflows aligned with GDPR Article 8 and age-appropriate assent language rather than adult self-report assumptions.

### `[P095]` ADDED
- **Revised:** In conclusion, this paper presents Culturally Contextualized Intelligent Matching (CCIM) as a conceptual design-and-evaluation framework extending the ACUX typology and ACUX-R recommender with explicit socio-cultural matching, situational filtering, and a low-burden three-stage evaluation protocol. Pairing eight-item UEQ-S screening with reflective micro-diaries and an optional GEW add-on provides a transparent, ethically governed blueprint for archaeological and museum adaptation. Realizing its value now depends on inclusive, preregistered field trials that examine both interpretive utility and visitor-centered safeguards in practice.

### `[P096]` ADDED
- **Revised:** Operationalizing CCIM's matching layer proceeds in four transparent, curator-auditable steps. First, visitors rate eight single-item ACUX persona statements on a five-point Likert scale (*rp* from 1, *not at all like me*, to 5, *very much like me*); ratings normalize into a multi-profile weight vector *wp* = (*rp* − 1) / sum(*rk* − 1) across personas *k* = 1 to 8, defaulting to uniform 1/8 weights if all items are rated 1 and permitting direct manual slider override at any point. Second, heritage curators assign each archaeological point of interest (POI) or interpretive narrative normalized ACUX affinity tags *cjp* in [0, 1] alongside situational metadata covering estimated duration, walking distance, shelter, crowding, and offline availability; hard filters exclude candidates violating immediate constraints such as remaining time, accessibility requirements, weather exposure, crowd thresholds, or connectivity limits. Third, surviving candidates are ranked by weighted affinity *S*(*j*) = sum(*wp* × *cjp*) across all eight personas, subject to a diversity floor reserving at least one top-three slot for a secondary persona or serendipitous zone—such as excavated artisan workshops or epigraphic displays beside a monumental route—to counter filter-bubble lock-in. Fourth, post-visit and +24-hour UX feedback triggers optional, user-confirmed weight updates capped at ±0.10 per cycle: low UEQ-S pragmatic scores simplify routing and interface scaffolding without altering cultural affinities, whereas hedonic scores, coded micro-diary themes, and optional GEW appraisals refine narrative depth and persona weights. Supplementary File S1 provides the complete instrument, tagging schema, and worked numerical trace.

### `[P097]` ADDED
- **Revised:** 9.1 Deployment Contexts and Archaeological Operational Fit

### `[P098]` ADDED
- **Revised:** 9.2 Ethical Governance, Privacy, and Fairness

### `[P099]` ADDED
- **Revised:** Equitable adaptation equally demands safeguards against stereotyping, homogenization, and access barriers. ACUX personas function strictly as fluid, user-correctable hypotheses rather than fixed demographic labels, allowing visitors to inspect, edit, or reset normalized weights at any stage. Pairing cold-start uniform fallback weights with the top-three diversity floor (Section 8) counters filter-bubble lock-in and reduces disadvantage for first-time or underrepresented audiences whose preferences depart from curator defaults. Because appraisal-based emotion categories may reflect uneven cultural norms, optional GEW deployments should be reviewed locally with heritage partners before interpretation. Finally, mobile and kiosk interfaces should target Web Content Accessibility Guidelines (WCAG) 2.2 Level AA conformance (W3C 2024) alongside offline-capable workflows so sensory, motor, or connectivity disparities do not exclude visitors.

### `[P100]` ADDED
- **Revised:** 9.3 Limitations, Future Evaluation, and Conclusion

### `[P101]` ADDED
- **Revised:** To test Research Propositions P1 and P2 rigorously, future multi-site studies should adopt controlled or crossover designs comparing context-filtered CCIM recommendations against a non-persona, static-route comparator across diverse archaeological and museum cohorts. Post-visit and +24-hour UEQ-S pragmatic and hedonic scores targeting the recommendation interface should serve as primary quantitative outcomes, analyzed via mixed-effects modeling alongside systematically coded micro-diary themes, with target sample sizes established through pilot-informed power planning based on observed variance and +24-hour retention rather than assumed effect percentages. Secondary arms can evaluate whether the optional standard GEW deepens affective insight without elevating dropout, while grounding iterative refinement in collaboration among archaeologists, museum curators, and HCI researchers.

### `[P102]` ADDED
- **Revised:** Data Accessibility Statement

### `[P103]` ADDED
- **Revised:** No empirical datasets were generated or analyzed in this conceptual study. All conceptual protocol materials—including the eight-item ACUX Likert self-identification sheet, tagging schema, worked numerical trace, micro-diary prompts, and instrument administration notes—are provided in Supplementary File S1 accompanying this submission.

### `[P104]` ADDED
- **Revised:** Declaration of Generative AI Use

### `[P105]` ADDED
- **Revised:** During the preparation and revision of this manuscript, the authors used ChatGPT, Claude, DeepSeek, and Google Antigravity/Gemini strictly as author-directed assistive tools for language refinement, structural organization, and revision-audit checks. No generative AI tool was used to generate, fabricate, or alter empirical data or research findings, and no AI system is listed as an author. All conceptual claims, citations, technical specifications, and final wording were verified and approved by the authors, who take full responsibility for the published work.

### `[P106]` ADDED
- **Revised:** Konstantakis, M, Christodoulou, Y, Aliprantis, J and Caridakis, G (2022b) ACUX Recommender: A mobile recommendation system for multi-profile cultural visitors based on visiting preferences classification. *Big Data and Cognitive Computing*, 6(4): 144. https://doi.org/10.3390/bdcc6040144

### `[P107]` ADDED
- **Revised:** World Wide Web Consortium (W3C) (2024) Web Content Accessibility Guidelines (WCAG) 2.2. W3C Recommendation, 12 December 2024. Available at: https://www.w3.org/TR/WCAG22/
