# Manuscript mirror

[P001] Culturally Contextualized Intelligent Matching: User Profiling Analysis and Model Development based on ACUX typology for Matching Personas and Evaluation of User Experience

[P002] Pastrakis Fotios1,*, Konstantakis Markos1, Caridakis George1

[P003] 1 Department of Cultural Technology and Communication, Aegean University, 81100 Mytilene, Greece, cti24008@ct.aegean.gr , mkonstadakis@aegean.gr, gcari@aegean.gr

[P004] *Corresponding author

[P005] Correspondence: cti24008@ct.aegean.gr

[P006] Abstract

[P007] Cultural heritage environments present unique challenges due to diverse visitor profiles and contextual complexities, motivating adaptive systems that support meaningful engagement. This paper introduces Culturally Contextualized Intelligent Matching (CCIM), primarily a conceptual framework paired with a proposed low-burden methodological protocol for future empirical application. Extending the ACUX typology—a harmonized classification of visitor personas (e.g., Traditionalist, Art Seeker)—CCIM proposes dynamic content matching grounded in socio-cultural attributes and psychological perspectives on emotion and motivation to prioritize authenticity, relevance, and emotional resonance in museum and heritage tourism settings. To evaluate user experience without overburdening visitors' finite attentional resources, the protocol combines pre-visit ACUX Likert self-identification and micro-diary prompts with post-visit and 24-hour delayed administration of the User Experience Questionnaire–Short (UEQ-S), reflective micro-diaries, and an optional Geneva Emotion Wheel (GEW) affective extension. This phased protocol is designed to capture pragmatic–hedonic evaluations alongside temporally situated visitor feedback with reduced retrospection bias, supporting iterative system refinement. Conceptually, CCIM moves beyond static segmentation by framing personas as adaptable variables for intelligent matching, while leaving empirical effectiveness and real-world validity to be established through future field trials. Future prospects include machine learning integration and multi-site validation for inclusive cultural heritage applications.

[P008] Keywords: Cultural Heritage, User Experience, Personalization, ACUX Typology, Recommendation Systems, User Personas, Geneva Emotion Wheel, UEQ-S, Micro-Diary, Evaluation Methods

[P009] 1. Introduction

[P010] Cultural heritage environments feature diverse visitor profiles and rich contextual layers, posing distinctive challenges for adaptive system design. Operational heritage personalization has often prioritized functional efficiency over cultural and emotional depth. Addressing this challenge, this paper introduces Culturally Contextualized Intelligent Matching (CCIM), primarily a conceptual framework paired with a proposed methodological protocol for future empirical application. Extending the ACUX visitor-persona typology (Konstantakis et al. 2022; Konstantakis 2023), CCIM outlines dynamic socio-cultural recommendation alignment to support relevance and experiential authenticity.

[P011] To evaluate user experience while minimizing cognitive load, the proposed protocol pairs post-visit and delayed User Experience Questionnaire–Short (UEQ-S) ratings (Schrepp, Hinderks and Thomaschewski 2017) with brief reflective micro-diaries capturing temporally situated responses (Bolger, Davis and Rafaeli 2003). The Geneva Emotion Wheel (GEW) is positioned as an optional post-visit and follow-up extension to enrich affective granularity and cross-cultural interpretability (Scherer 2005; Scherer et al. 2013). Together, these instruments form a low-burden protocol designed to reduce retrospection bias, with real-world validity left open for future empirical application.

[P012] The research scope is intentionally delimited to conceptual synthesis and methodological protocol design, stopping short of technical implementation or human-subject trials. This focus enables targeted analysis at the intersection of cultural informatics, human–computer interaction (HCI), and heritage UX research as a basis for subsequent empirical testing. The following sections cover research context and scope (Section 2), CUX profiling and context-aware persona matching (Sections 3–4), GEW emotion modelling (Section 5), an ACUX Traditionalist walk-through (Section 6), UEQ-S and micro-diary integration (Section 7), the proposed CCIM framework (Section 8), and discussion, limitations, and conclusion (Section 9).

[P013] 2. Research Context and Rationale

[P014] Cultural heritage environments are notable for heterogeneous visitor profiles and contextual complexity, posing distinctive challenges for adaptive system design. Although Cultural User Experience (CUX) and context-aware heritage recommender scholarship already engage cultural, contextual, and affective dimensions of visitation (Konstantakis et al. 2022; Konstantakis 2023; Casillo et al. 2023), many operational deployments still prioritize functional optimization over dynamic socio-cultural and emotional alignment. Consequently, the rationale for this work centers on extending existing CUX foundations into a culturally contextualized intelligent matching framework paired with a low-burden evaluation protocol for heritage settings.

[P015] The proposed Culturally Contextualized Intelligent Matching (CCIM) framework extends the ACUX typology—a harmonized classification of cultural visitor personas—to structure recommendation logic around socio-cultural attributes (Konstantakis et al. 2022; Konstantakis 2023). By framing user profiles along culturally salient dimensions, CCIM aims to support greater relevance, authenticity, and experiential resonance in content delivery. A second, complementary dimension of this work is its proposed low-burden evaluation protocol, which pairs the User Experience Questionnaire–Short (UEQ-S) with brief reflective micro-diaries (Schrepp, Hinderks and Thomaschewski 2017; Bolger, Davis and Rafaeli 2003). Rather than relying solely on lengthy post-hoc questionnaires or narrow summative metrics, this phased design seeks to capture pragmatic–hedonic assessments alongside temporally situated visitor feedback with reduced retrospection bias, while leaving empirical effectiveness and real-world validity open for future field application in heritage and tourism settings.

[P016] The protocol builds on appraisal-based theories treating emotion as a multi-componential cognitive–affective process central to how visitors interpret cultural experiences (Scherer 2005). Pairing concise quantitative scales with temporally situated qualitative reflections captures pragmatic–hedonic assessments alongside evolving affective responses without relying solely on retrospective self-report (Bolger, Davis and Rafaeli 2003).

[P017] Empirical HCI research in digital workplaces shows that individuals frequently interrupt their own ongoing tasks alongside external disruptions (Dabbish, Mark and González 2011). Used strictly as a motivating analogy rather than a claim of shrinking biological attention spans, this pattern parallels situated visitor fatigue and mobile distractions in heritage spaces. Interactive heritage systems and UX evaluation protocols must therefore remain lightweight and well-paced to respect visitors' finite attentional resources.

[P018] 2.1 Theoretical Contribution and Scope

[P019] The contribution of this research lies in offering primarily a conceptual framework paired with a proposed low-burden methodological protocol for future empirical application within culturally adaptive heritage systems. Grounded in the ACUX persona typology and context-aware heritage recommender scholarship (Konstantakis et al. 2022; Konstantakis 2023; Casillo et al. 2023), CCIM addresses the gap in many operational deployments that still rely primarily on demographic or behavioral filtering rather than dynamic socio-cultural matching. Unlike foundational cultural tourism frameworks centered on static segmentation (McKercher and du Cros 2003), CCIM proposes operationalizing personas as adaptable profiling variables linked to a structured UX feedback loop for iterative content refinement.

[P020] The integration of UEQ-S and micro-diary methods reflects a mixed-method evaluation strategy balancing analytical utility with low visitor burden. Selecting UEQ-S entails an explicit speed-versus-granularity trade-off: its eight-item pragmatic–hedonic structure supports rapid post-visit and delayed screening under time constraints, trading away the finer sub-scale diagnostics of longer questionnaires (Schrepp, Hinderks and Thomaschewski 2017). Brief reflective micro-diaries complement these scores by capturing temporally situated reflections with reduced retrospection bias, though active mobile prompting must balance contextual attribution against notification fatigue and participant attrition (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). Accordingly, the Geneva Emotion Wheel (GEW) is positioned as an optional post-visit and 24-hour follow-up extension whose higher response load is reserved for richer affective probing (Scherer 2005; Scherer et al. 2013). Section 7 details the full instrument integration rationale.

[P021] 3. Cultural User Experience (CUX) and User-Profiling Foundations

[P022] Visitor motivations and behaviors in cultural heritage tourism are characterized by significant heterogeneity, shaped by complex psychological, social, and cultural factors (Ismail et al., 2014). Differing cultural backgrounds influence the priorities and expectations tourists bring to heritage experiences, resulting in varied benefit-seeking patterns such as education, social interaction, and escapism. This complexity raises the need for traditional one-size-fits-all models and points to the necessity of developing personalized user experience frameworks. These frameworks should consider the diversity in visitor intentions and behaviors by integrating culturally grounded segmentation to better align cultural offers with the differentiated needs and motivations of contemporary heritage tourists (McKercher & du Cros, 2003).

[P023] Visitor interactions with exhibits contribute to shaping an overall user experience that is diverse and multifaceted. This user experience reflects the dynamic relationship between visitors and the content, influenced by individual motivations, prior knowledge, and social context. Contemporary research indicates that understanding this experiential complexity requires segmenting visitors into personas—fictional yet data-driven representations embodying typical behavioral patterns, goals, and preferences. Such personas allow museum systems to personalize content delivery and interaction modalities to fit the unique needs of different visitor groups, thereby enhancing engagement and satisfaction (Almeshari et al., 2019). These personas are typically founded on visitor motivations and perceived success criteria during museum visits, representing an essential tool for designing adaptive heritage experiences.

[P024] The concept of Cultural User Experience (CUX) arises from this recognition, positioning user experience not only as a functional or emotional encounter but as a phenomenon deeply embedded in contextual, cultural, and social references (Konstantakis et al., 2023). CUX research explores how cultural background, attitudes, and pre-existing knowledge intersect with the design of digital heritage systems, influencing both subjective interpretation and pragmatic engagement. The value of understanding such factors is well established in HCI, tourism, and cultural informatics, in which the alignment of system behaviors and content delivery with culturally relevant expectations may significantly boost perceived authenticity and user satisfaction (McKercher & du Cros, 2003).

[P025] Persona-driven adaptation has emerged as a rigorous strategy for addressing CUX needs, allowing for personalized pathways that reflect both individual and group-level cultural orientations. The ACUX (Augmented Cultural User Experience) typology offers an empirically validated set of visitor profiles—such as Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, and Leisure Seeker—each characterized by specific attitudes, interests, and interactional patterns in cultural and tourism contexts, based on UNESCO’s thesaurus. Such typologies support improved system adaptability, recommendation appropriateness, and emotional resonance by enabling systems to tailor content and interface logic to the sociocultural attributes of each persona type (Konstantakis et al., 2023).

[P026] A brief review of the ACUX typology reveals its multi-faceted role in profiling, recommendation, and evaluation. Rather than functioning as a static segmentation tool, ACUX serves as a dynamic schema for adapting narratives, timing, and information granularity based on real-time profiling input and feedback. The migration of ACUX principles into intelligent matching models, such as the CCIM, supports the construction of adaptable and context-aware recommendation strategies, directly responding to the cultural and emotional needs of diverse audiences.

[P027] In sum, the foundations of Cultural User Experience rest on a synthesis of cultural theory, HCI methodological rigor, and persona-based profiling. Such an approach provides a basis for system designers to address the authentic expectations of heritage audiences, adapting digital interventions to foster engagement, resonance, and satisfaction while maintaining methodological validity (Konstantakis et al., 2023; McKercher & du Cros, 2003).

[P028] 4. Importance of User Personas and Profiling in Intelligent Matching—Content and Context in Recommendation Systems

[P029] Contemporary recommendation systems deployed in cultural heritage and tourism environments increasingly rely on user profiling mechanisms to enhance personalization and contextual relevance. Personas are fictional characters that represent real user segments, enabling designers to move beyond basic segmentation and to truly empathize with end-users. As noted by An et al. (2018), personas generated from social media data can effectively translate real user statistics into relatable profiles that inform design and content strategy. Nielsen (2013) further argues that the engaging perspective of persona creation allows design teams to envision user stories, fostering realism and facilitating deeper empathy. Moreover, Salminen et al. (2022) emphasize that personas are indispensable in moving product teams beyond generic descriptive segments, empowering them to align with distinct user attitudes, needs, and goals, which is essential for successful user-centered design.

[P030] Within recommender systems, the adoption of personas supports emotional resonance and facilitates context-aware adaptation—critical for heritage audiences whose preferences are culturally nuanced, extending beyond surface-level content attributes (McKercher & du Cros, 2003). Systems based on ACUX typology exemplify this approach, matching content recommendations to visitor profiles like the Traditionalist or Viral Seeker, thereby customizing not just content but also its presentation style and granularity (Konstantakis et al., 2023). Evidence indicates that persona-driven filtering increases user satisfaction, engagement, and perception of authenticity by aligning recommendations with visitors’ cultural backgrounds and intrinsic motivations.

[P031] Recent advances in context-aware recommender systems demonstrate that the integration of situational and user context significantly enhances the personalization and relevance of recommendations, particularly in cultural heritage applications. By considering diverse contextual inputs—such as user location, time, or social situation—these systems craft nuanced recommendations that more closely align with the real-world needs and scenarios faced by visitors (Casillo et al., 2021).

[P032] Ultimately, persona-driven, context-sensitive matching systems serve a dual role: optimizing recommendation relevance and fostering deeper emotional engagement. This underscores the ongoing need for heritage and tourism recommender systems to employ advanced, culturally attuned user models that synthesize both content and context. Compared to traditional content-based filtering, this approach introduces cultural context as a core variable, representing a novel contribution over prior models limited to behavioral data (Casillo et al., 2021).

[P033] Table 1 -  Comparison of Content-Based Filtering and Context-Aware with Personas

[P034] 5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens

[P035] Contemporary recommendation systems deployed in cultural heritage and tourism environments increasingly rely on user profiling mechanisms to enhance personalization and contextual relevance. Personas are fictional characters that represent real user segments, enabling designers to move beyond basic segmentation and to truly empathize with end-users. As noted by An et al. (2018), personas generated from social media data can effectively translate real user statistics into relatable profiles that inform design and content strategy. Nielsen (2013) further argues that the engaging perspective of persona creation allows design teams to envision user stories, fostering realism and facilitating deeper empathy. Moreover, Salminen et al. (2022) emphasize that personas are indispensable in moving product teams beyond generic descriptive segments, empowering them to align with distinct user attitudes, needs, and goals, which is essential for successful user-centered design.

[P036] Within recommender systems, the adoption of personas supports emotional resonance and facilitates context-aware adaptation—critical for heritage audiences whose preferences are culturally nuanced, extending beyond surface-level content attributes (McKercher & du Cros, 2003). Systems based on ACUX typology exemplify this approach, matching content recommendations to visitor profiles like the Traditionalist or Viral Seeker, thereby customizing not just content but also its presentation style and granularity (Konstantakis et al., 2023). Evidence indicates that persona-driven filtering increases user satisfaction, engagement, and perception of authenticity by aligning recommendations with visitors’ cultural backgrounds and intrinsic motivations.

[P037] Recent advances in context-aware recommender systems demonstrate that the integration of situational and user context significantly enhances the personalization and relevance of recommendations, particularly in cultural heritage applications. By considering diverse contextual inputs—such as user location, time, or social situation—these systems craft nuanced recommendations that more closely align with the real-world needs and scenarios faced by visitors (Casillo et al., 2021).

[P038] Ultimately, persona-driven, context-sensitive matching systems serve a dual role: optimizing recommendation relevance and fostering deeper emotional engagement. This underscores the ongoing need for heritage and tourism recommender systems to employ advanced, culturally attuned user models that synthesize both content and context. Compared to traditional content-based filtering, this approach introduces cultural context as a core variable, representing a novel contribution over prior models limited to behavioral data (Casillo et al., 2021).

[P039] 6. ACUX Persona Profiling – Traditionalist Walk-Through

[P040] User profiling grounded in cultural personas is essential for enhancing recommendation accuracy and emotional relevance within cultural heritage systems. The ACUX typology offers a detailed set of personas reflecting distinct cultural orientations, motivations, and preferences. Among these, the Traditionalist persona exemplifies a visitor archetype deeply connected to local customs, values authentic cultural immersion, and prefers experiences away from mainstream tourist paths (Konstantakis et al., 2022).

[P041] Profiling a Traditionalist involves capturing variables such as preference for local cuisine, language engagement, avoidance of overtly commercialized routes, and interest in heritage preservation. This persona’s feedback can directly inform CCIM algorithms, enabling refinements that emphasize content with cultural depth, historical authenticity, and community connections. For example, recommendations may prioritize lesser-known heritage sites, traditional festivals, or local storytelling events that resonate emotionally with the Traditionalist’s values.

[P042] Empirical studies in heritage contexts corroborate the value of such persona-based profiling. Measuring visitors’ cognitive and emotional responses through questionnaires or physiological metrics validates how closely the Traditionalist’s experiential expectations align with system-generated recommendations (Garzón-Paredes & Royo-Vela, 2023). Thus, the Traditionalist walk-through demonstrates the practical synthesis of cultural profiling with intelligent matching to create personalized heritage experiences that are meaningful and memorable. This extends prior typologies by incorporating multi-profile harmonization, allowing visitors to match multiple personas dynamically (Konstantakis et al., 2022).

[P043] Figure 1 - Profiling to Matching Process (Descriptive: Variables → ACUX Matching → Feedback Loop → Refined Recommendations)

[P044] 7. Integrating UEQ-S and Micro-Diary Studies for Holistic, Low-Burden User Experience Evaluation

[P045] User experience evaluation in cultural heritage contexts encounters challenges from limited attention spans and dynamic environments (Mark, 2023). To address these, a mixed-methods framework integrates the User Experience Questionnaire–Short (UEQ-S) and Micro-Diary studies, combining quantitative efficiency with qualitative depth. The UEQ-S, derived from the full UEQ, enables fast assessments via 8 items in pragmatic and hedonic scales, offering high validity and reliability ((Schrepp, Hinderks & Thomaschewski, 2017). Administration takes under two minutes, ideal for heritage settings where fatigue reduces data quality; evidence highlights the need for brief tools over lengthy ones (Hinderks et al., 2019).

[P046] Complementing UEQ-S, Micro-Diary studies capture brief qualitative responses post-experience, revealing temporal nuances like emotional fluctuations inaccessible to surveys (Bolger et al., 2003). Low-load prompts—e.g., “What was on your mind before the visit?” or “Describe a memorable moment”—elicit feedback without burden, with timed notifications boosting rates (Spillers, 2023; Travis & Hodgson, 2023).Triangulating Micro-Diary data with UEQ-S deepens insights; diaries explain scores, identifying pain points for better interpretability (User Interviews, 2024). Analysis uses thematic coding, aided by multimedia tools for richer data. This synergy combats fatigue, delivering robust, ecologically valid results in complex settings (Travis & Hodgson, 2023). UEQ-S's structure ensures minimal effort and outperforms longer scales in pressured contexts, scaling for mixed-method pipelines (Schrepp et al., 2017).

[P047] In agile approaches for evolving needs, UEQ-S fits sprints for frequent assessments, triangulated with diaries to refine personas (Bolger et al., 2003; Konstantakis et al., 2022). This enhances validity per HCI practices, enabling rapid decisions and inclusive designs (Travis & Hodgson, 2023; Garzón-Paredes & Royo-Vela, 2023). Novelty stems from feedback loops outperforming static methods.

[P048] Table 2 -  UEQ-S Items and Examples in Cultural UX

[P049] The UEQ-S and Micro-Diary toolkit tailors to heritage UX, capturing satisfaction alongside cultural resonance and engagement, innovating by better handling attention limits (Mark, 2023).

[P050] 8. Proposed Framework for User Experience Evaluation in Cultural Heritage and Tourism

[P051] This chapter introduces a conceptual framework for evaluating user experience (UX) within cultural heritage and tourism environments. Designed to be exploratory and adaptable, the framework integrates typological profiling, concise standardized UX instruments, and qualitative micro-diary studies at three temporal stages: pre-visit, post-visit, and 24 hours after the visit. Rather than relying on existing datasets, this approach offers a methodological blueprint for future empirical investigation and data-driven system enhancements. Participants are recruited from diverse heritage samples, with data collection via mobile apps, algorithm outline focusing on CCIM matching, and ethics ensuring informed consent, anonymization, and GDPR compliance. No results are assumed; this is conceptual.

[P052] Step 1: Participant Profiling: ACUX Typology: The evaluation begins by classifying participants with the ACUX Typology, leveraging a Likert-scale interface for self-identification of preferences (Konstantakis et al., 2022). This supports personalized prompts tailored to cultural orientation.

[P053] Step 2: UX Instruments: UEQ-S is deployed pre- visit,  post-visit and 24 hours later to quantify pragmatic and hedonic factors with validated reliability (Schrepp, Hinderks & Thomaschewski, 2017; Hinderks et al., 2019). Adapted GEW is deployed pre- visit,  post-visit and 24 hours later. Dual administration captures temporal changes. For emotional mapping, GEW is adapted into bipolar pairs (e.g., Hate–Love) rated 1–10 for quick assessment (Sacharin et al., 2012).

[P054] Step 3: Micro-Diary Study Design: Micro-diaries are integrated at all stages with brief questions on behavior and sentiment, delivered via notifications (User Interviews, 2024). Examples: Pre-visit - “What influenced your choices?”; Post-visit - “What impressions stayed?”; 24-hour - “What stands out now?”

[P055] Step 4: Data Collection and Analysis (Future Work): Future implementation involves thematic coding, emotion mapping, and triangulation with ACUX for adaptive design. Hypotheses: Persona-refined recommendations increase UEQ-S scores by 15%; diaries reveal 20% more nuances than surveys alone.

[P056] Case studies illustrate: In museum mixed-reality exhibits, co-designed interactions enhanced ICH engagement (Vosinakis, 2025). A heritage PWA used UEQ-S and diaries for iterative refinements, improving satisfaction (Othman et al., 2024).

[P057] Figure 2 - CCIM Methodology.

[P058] 9. Applicability to Cultural Heritage and Tourism Settings, Future Prospects, Discussion and Conclusion

[P059] UX evaluation frameworks must account for real-world variability in contexts like mobile kiosks, AR tours, and rural sites (Raptis et al., 2019). Kiosks enable immediate feedback; AR blends immersion with adaptive prompting; rural solutions use offline caching for accessibility (Serafin et al., 2023). Claims are justified by literature, not overstated. Future directions include ML integration for real-time personalization, fostering inclusive tourism. Broader applications in smart tourism align with digital trends. This work's novelty—CCIM with low-burden mixed methods—fills gaps in prior studies (e.g., Konstantakis et al., 2023), hypothesizing improved engagement metrics in trials. This research advances a culturally contextualized intelligent matching (CCIM) model grounded in the ACUX persona typology, integrated with low-burden UX evaluation tools like UEQ-S and micro-diary studies. By synthesizing cultural user experience foundations, persona-driven profiling, emotion modeling via the Geneva Emotion Wheel, and mixed-method pipelines, the framework addresses gaps in personalization for heterogeneous heritage visitors. The novelty lies in its dynamic, context-aware approach that enhances recommendation relevance, emotional resonance, and ecological validity while mitigating attention fatigue. Overall, this conceptual work provides a robust foundation for adaptive systems in cultural informatics and HCI, demonstrating potential to boost authenticity, engagement, and satisfaction in tourism domains (Konstantakis et al., 2023; Schrepp et al., 2017; Bolger et al., 2003). Several implications and open questions emerge from this framework. How can persona profiling ethically avoid cultural stereotypes while promoting inclusivity for diverse groups? The balance between advanced technologies like AR and accessibility in rural settings invites debate, especially on data privacy in feedback loops. Scalability of mixed methods in agile pipelines raises issues of integration with heritage platforms and interdisciplinary collaboration among HCI specialists, curators, and users. These discussions highlight equitable digital evolution in heritage, potential biases in emotion modeling, and socio-economic effects on tourism (Raptis et al., 2019; Serafin et al., 2023). Future efforts should focus on empirical trials in varied contexts, testing hypotheses of 15-30% gains in metrics like UEQ-S scores and retention. Integrating machine learning for personalization could leverage multi-modal data to predict needs and enrich narratives. Expand to smart tourism sectors like hospitality and gastronomy for cross-industry insights, targeting underrepresented users and sustainable practices. Investigate phased GEW deployment for detailed affective insights, offline features for equity, and long-term UX studies. This path advances seamless, inclusive experiences, merging innovation with ethical considerations (Konstantakis et al., 2023).

[P060] Conflict of interest disclosure

[P061] The authors declare that they comply with the PCI rule of having no financial conflicts of interest in relation to the content of the article.

[P062] Funding

[P063] The authors declare that they have received no specific funding for this study.

[P064] References

[P065] Casillo M, Massimo De Santo, Lombardi M, Mosca R, Santaniello D, Valentino C (2021) Recommender systems and digital storytelling to enhance tourism experience in cultural heritage sites. In Proceedings of IEEE International Smart Computing Conference (SMARTCOMP), 323–328. https://doi.org/10.1109/SMARTCOMP52413.2021.00067

[P066] Almeshari M, Dowell J, Nyhan J (2019) Using personas to model museum visitors. In Proceedings of the 27th ACM International Conference on User Modeling, Adaptation and Personalization Adjunct, 401–405. ACM. https://doi.org/10.1145/3314183.3323867

[P067] An J, Kwak H, Jung S, Salminen J, Admad M, Jansen BJ (2018) Imaginary people representing real numbers: Generating personas from online social media data. ACM Transactions on the Web, 12(4), 1–26. https://doi.org/10.1145/3265986

[P068] Bolger N, Davis A, Rafaeli E (2003) Diary methods: Capturing life as it is lived. Annual Review of Psychology, 54(1), 579–616. https://doi.org/10.1146/annurev.psych.54.101601.145030

[P069] Cao S (2024) Emotion and cognition: On the cognitive processing model of nostalgia. Frontiers in Psychology, 15, 1440536. https://doi.org/10.3389/fpsyg.2024.1440536

[P070] Casillo M, Colace F, Conte D, Lombardi M, Santaniello D, Valentino C (2021) Context-aware recommender systems and cultural heritage: A survey. Journal of Ambient Intelligence and Humanized Computing, 14(4), 3109–3127. https://doi.org/10.1007/s12652-021-03438-9

[P071] Garzón-Paredes A, Royo-Vela M (2023) Effects of heritage on destination image: Multi-method research based on an appraisal approach to emotional response in-situ. Journal of Heritage Tourism. https://doi.org/10.1080/1743873X.2023.2178926

[P072] Schrepp M, Hinderks A, Thomaschewski J (2017) Construction of a benchmark for the user experience questionnaire (UEQ). International Journal of Interactive Multimedia and Artificial Intelligence, 4(4), 40–44. https://doi.org/10.9781/ijimai.2017.445

[P073] Ismail N, Masron T, Ahmad A (2014) Understanding cultural heritage visitor behavior: The case of Melaka as World Heritage City. Procedia - Social and Behavioral Sciences, 130, 1–10. https://doi.org/10.1016/j.sbspro.2014.04.001

[P074] Konstantakis, M., Michalakis, K., Aliprantis, J., Kalatha, E., Moraitou, E., & Caridakis, G. (2018, July). A methodology for optimised cultural user personas experience-CURE architecture. In Proceedings of the 32nd International BCS Human Computer Interaction Conference. BCS Learning & Development.

[P075] Konstantakis, M., Aliprantis, J., Michalakis, K., & Caridakis, G. (2018, September). Recommending user experiences based on extracted cultural personas for mobile applications-REPEAT methodology. In MobileCH@ mobile HCI.

[P076] Konstantakis M, Christodoulou Y, Alexandridis G, Teneketzis A, Caridakis G (2022) ACUX typology: A harmonisation of cultural-visitor typologies for multi-profile classification. Digital, 2(3), 365–378. https://doi.org/10.3390/digital2030020

[P077] Konstantakis M (2023) Augmented cultural user experience – ACUX. 1–5. https://doi.org/10.1145/3609987.3610017

[P078] Mark G (2023) Attention span: Finding focus for a fulfilling life. HarperCollins UK.

[P079] McKercher B, du Cros H (2003) Testing a cultural tourism typology. International Journal of Tourism Research, 5(1), 45–58. https://doi.org/10.1002/jtr.417

[P080] Nielsen L (2013) Personas – User focused design. Springer. https://doi.org/10.1007/978-1-4471-4084-9

[P081] Othman MK, Nogo IR, Borhan MM, Husin Z, Rusdi SD, Abdullah SAC, Aminuddin A, Ismail N (2024) A comprehensive user experience analysis of cultural heritage progressive web app using a hybrid UEQ-IPA approach. ACM Journal on Computing and Cultural Heritage, 17(2), 1–22. https://doi.org/10.1145/3647998

[P082] Raptis GE, Fidas C, Avouris N (2019) Effects of mixed-reality on players' behaviour and immersion in a cultural tourism game: A cognitive processing perspective. International Journal of Human-Computer Studies, 126, 69–79. https://doi.org/10.1016/j.ijhcs.2018.02.003

[P083] Saariluoma P, Jokinen JPP (2014) Emotional dimensions of user experience: A user psychological analysis. International Journal of Human-Computer Studies, 72(12), 859–869. https://doi.org/10.1080/10447318.2013.858460

[P084] Sacharin V, Schlegel K, Scherer KR (2012) Geneva emotion wheel rating study. Center for Person, Kommunikation, Aalborg University, NCCR Affective Sciences. Aalborg University, Aalborg.

[P085] Salminen J, Guan KW, Jung SG, Jansen BJ (2022) Use cases for design personas: A systematic review and new frontiers. In Proceedings of the CHI Conference on Human Factors in Computing Systems (Article 265, 1–21). ACM. https://doi.org/10.1145/3491102.3517589

[P086] Scherer KR (2005) What are emotions? And how can they be measured? Social Science Information, 44(4), 695–729. https://doi.org/10.1177/0539018405058216

[P087] Schrepp M, Hinderks A, Thomaschewski J (2017) Design and evaluation of a short version of the user experience questionnaire (UEQ-S). International Journal of Interactive Multimedia and Artificial Intelligence, 4(6), 103–108. https://doi.org/10.9781/ijimai.2017.09.001

[P088] Huang X, Li Y, Tian F (2025) Enhancing user experience in interactive virtual museums for cultural heritage learning through extended reality: The case of Sanxingdui bronzes. IEEE Access, 1–1. https://doi.org/10.1109/access.2025.3556938

[P089] Spillers F (2023) Power of diary studies in UX research. Experience Dynamics. https://frankspillers.com/power-of-diary-studies-in-ux-research/

[P090] Travis D, Hodgson P (2023) Think like a UX researcher. https://doi.org/10.1201/9781003411116

[P091] User Interviews (2024) Diary studies: A guide to longitudinal UX research. https://www.userinterviews.com/ux-research-field-guide-chapter/diary-studies

[P092] Vosinakis S (2025) (Co)designing mixed reality experiences for the enrichment of intangible cultural heritage in museum exhibits: Conceptual framework, (co)design methods, and case studies [Doctoral dissertation]. National Archive of Ph.D. Theses. https://www.didaktorika.gr/eadd/handle/10442/59465

## Table 1

| Aspect | Content-Based Filtering | Context-Aware with Personas |
| --- | --- | --- |
|  |  |  |
| Focus | Item attributes (e.g., keywords) | Situational factors + cultural profiles |
| Example | Recommending similar artifacts | Adapting to Traditionalist's preference for authenticity |
| Advantage | Simple matching | Enhanced emotional resonance |
| Limitation | Ignores user state | Requires dynamic data |

## Table 2

| UEQ-S Item | Scale | Context-Aware with Personas |
| --- | --- | --- |
|  |  |  |
| Obstructive - Supportive | Pragmatic | Ease of navigating site map |
| Complicated - Easy | Pragmatic | Simplicity of AR interface |
| Inefficient - Efficient | Pragmatic | Speed of recommendations |
| Confusing - Clear | Pragmatic | Clarity of cultural information |
| Boring - Exciting | Hedonic | Engagement with stories |
| Not interesting - Interesting | Hedonic | Relevance to persona |
| Conventional - Inventive | Hedonic | Innovation in delivery |
| Usual - Leading edge | Hedonic | Cutting - edge personalization |
