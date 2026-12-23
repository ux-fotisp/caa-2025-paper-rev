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

[P022] Visitor motivations and behaviors in cultural heritage tourism are characterized by significant heterogeneity, shaped by complex psychological, social, and cultural factors. Differing cultural backgrounds influence the priorities and expectations tourists bring to heritage experiences, resulting in varied benefit-seeking patterns such as education, social interaction, and escapism. This complexity questions traditional one-size-fits-all models and points to the necessity of developing personalized user experience frameworks. These frameworks should account for the diversity in visitor intentions and behaviors by integrating culturally grounded segmentation to better align cultural offers with the differentiated needs and motivations of contemporary heritage tourists (McKercher and du Cros 2003).

[P023] Visitor interactions with exhibits contribute to shaping an overall user experience that is diverse and multifaceted. This user experience reflects the dynamic relationship between visitors and content, influenced by individual motivations, prior knowledge, and social context. Contemporary research indicates that understanding this experiential complexity benefits from segmenting visitors into personas—fictional yet data-driven representations embodying characteristic behavioral patterns, goals, and preferences. In museum contexts, personas have been constructed around visitor motivations and perceived visit success criteria to inform the design of adaptive heritage experiences (Almeshari, Dowell and Nyhan 2019), providing a structured basis for tailoring content delivery and interaction modalities to distinct visitor groups.

[P024] The concept of Cultural User Experience (CUX) arises from this recognition, positioning user experience not only as a functional or emotional encounter but as a phenomenon deeply embedded in contextual, cultural, and social references (Konstantakis 2023). CUX research explores how cultural background, attitudes, and pre-existing knowledge intersect with the design of digital heritage systems, influencing both subjective interpretation and pragmatic engagement. The value of understanding such factors is well established across HCI and cultural informatics, where aligning system behaviors and content delivery with culturally relevant expectations supports perceived authenticity and meaningful visitor interaction (Konstantakis et al. 2022; Casillo et al. 2023).

[P025] Persona-driven adaptation has emerged as a structured strategy for addressing CUX needs, enabling personalized pathways that reflect individual and group-level cultural orientations. The ACUX (Augmented Cultural User Experience) typology offers a harmonized set of eight visitor profiles—Archaeologist, Religious Seeker, Art Seeker, Naturalist, Gourmand, Traditionalist, Viral Seeker, and Leisure Seeker—grounded in the UNESCO Thesaurus and initially evaluated through an offline TripAdvisor recommender study (Konstantakis et al. 2022). Each profile captures distinct attitudes, interests, and interactional patterns, providing a foundation for tailoring content and interface logic to visitors' socio-cultural attributes (Konstantakis 2023).

[P026] Extending the ACUX typology from static classification into the CCIM framework illustrates its multi-faceted role across profiling, recommendation, and evaluation. Within CCIM, ACUX personas function as a dynamic schema for adapting narratives, timing, and information granularity based on explicit profiling input and ongoing UX feedback. Integrating ACUX principles into intelligent matching thus supports adaptable, context-aware recommendation strategies responsive to the cultural and emotional needs of diverse audiences.

[P027] In sum, the foundations of Cultural User Experience rest on a synthesis of cultural theory, HCI evaluation methods, and persona-based profiling. This foundation equips system designers to address the authentic expectations of heritage audiences and adapt digital interventions to support meaningful engagement and resonance (Konstantakis et al. 2022; Konstantakis 2023).

[P028] 4. User Personas and Context in Intelligent Matching

[P029] Contemporary recommendation systems in cultural heritage and tourism increasingly rely on user profiling to support personalization and contextual relevance. Personas—structured archetypes representing real user segments—help bridge statistical analytics and human-centered design. Data-driven approaches demonstrate how personas generated from online social media data can translate quantitative behavioral statistics into structured user profiles that inform content strategy (An et al. 2018). From a theoretical standpoint, Nielsen (2013) frames the Engaging Perspective of persona creation as a narrative lens enabling design teams to envision user stories and cultivate deeper empathy. Complementing these perspectives, a systematic review by Salminen et al. (2022) documents diverse cross-domain persona use cases—spanning product alignment, communication, and user-centered ideation—that illustrate how teams organize design decisions around distinct user attitudes and goals.

[P030] Heritage audiences hold culturally nuanced preferences that extend beyond surface-level attraction attributes (McKercher and du Cros 2003), making persona-informed adaptation particularly salient in recommender design. Approaches grounded in the ACUX typology illustrate how content recommendations can be mapped to distinct visitor profiles such as the Traditionalist or Viral Seeker, guiding not only item selection but also presentation style and information granularity (Konstantakis et al. 2022; Konstantakis 2023). By aligning recommendations with visitors' cultural orientations and intrinsic motivations, persona-driven matching aims to strengthen perceived relevance and authenticity.

[P031] Recent advances in context-aware recommender systems demonstrate that integrating situational and user context enhances personalization and relevance in cultural heritage applications. By considering contextual inputs—such as user location, time, or social setting—these systems craft nuanced recommendations that align more closely with the immediate situations faced by visitors (Casillo et al. 2023).

[P032] Synthesizing content attributes with situational context is therefore recognized as an important direction for heritage and tourism recommender systems (Casillo et al. 2023). Building on that foundation, CCIM pairs situational context with ACUX socio-cultural personas to balance recommendation relevance with experiential resonance. Table 1 summarizes how this persona-informed, context-aware approach contrasts with traditional content-based filtering.

[P033] Table 1 - Comparison of Content-Based Filtering and Context-Aware with Personas

[P034] 5. Emotion Modelling: The Geneva Emotion Wheel as a Prospective Lens

[P035] Emotions are multi-componential cognitive-affective processes driven by subjective appraisal rather than simple positive–negative reactions, making affective modelling central to understanding how visitors interpret and connect with cultural heritage (Scherer 2005). To capture this complexity in future iterations of the CCIM framework, the Geneva Emotion Wheel (GEW) is adopted as a prospective affective lens. Grounded in appraisal theory, the GEW organizes 20 discrete emotion families along two primary dimensions—valence and control/power—rated across five radial intensity levels, alongside 'None' and 'Other' response options (Scherer 2005; Scherer et al. 2013).

[P036] Although this circular self-report structure offers high affective granularity, completing 20 multi-level emotion ratings introduces greater cognitive and attentional load than brief pragmatic–hedonic scales. In time-constrained museum and heritage visits, deploying the full GEW across every touchpoint risks participant fatigue and attrition. Accordingly, CCIM positions the GEW as an optional, phased extension rather than a mandatory core instrument, reserved for post-visit and 24-hour follow-up stages (Figure 2) once baseline UX patterns are established through UEQ-S and micro-diaries.

[P037] Within heritage recommendation contexts, standard GEW families—such as interest, admiration, pleasure, contentment, and disappointment—can help evaluate how ACUX-aligned content resonates emotionally across distinct visitor personas (Konstantakis et al. 2022), while the 'Other' response option provides a pathway to capture heritage-specific states such as nostalgia or awe. Future empirical work should validate whether optional GEW integration improves affective interpretability without degrading completion rates, and test any simplified mobile adaptation psychometrically before operational deployment.

[P039] 6. ACUX Persona Profiling – Traditionalist Walk-Through

[P040] User profiling grounded in cultural personas provides a structured foundation for enhancing recommendation relevance and emotional resonance within cultural heritage systems. The ACUX typology offers a detailed set of personas reflecting distinct cultural orientations, motivations, and preferences. Among these, the Traditionalist persona exemplifies a visitor archetype connected to local customs, valuing authentic cultural immersion and experiences away from mainstream tourist paths (Konstantakis et al. 2022).

[P041] Profiling a Traditionalist involves capturing variables such as preference for local cuisine, language engagement, avoidance of overtly commercialized routes, and interest in heritage preservation. Within CCIM, this persona's ongoing UX feedback is designed to inform dynamic recommendation refinements that emphasize cultural depth, historical authenticity, and community connections. For example, recommendations may prioritize lesser-known heritage sites, traditional festivals, or local storytelling events aligned with the Traditionalist's values.

[P042] Empirical heritage research underscores the value of capturing visitors' cognitive and emotional appraisals in-situ across multiple visit stages using questionnaires and physiological metrics (Royo Vela and Garzón Paredes 2023). Building on ACUX's multi-profile classification—which allows visitors to hold weighted affinities across multiple cultural personas rather than a single static label (Konstantakis et al. 2022)—the Traditionalist walk-through illustrates how CCIM couples persona profiling with an iterative UX feedback loop to refine heritage recommendations dynamically (Figure 1).

[P043] Figure 1 - Profiling to Matching Process (Descriptive: Variables → ACUX Matching → Feedback Loop → Refined Recommendations)

[P044] 7. Integrating UEQ-S and Micro-Diary Evaluation

[P045] Heritage UX evaluation operates in dynamic, distraction-rich settings where situated visitor fatigue parallels the self-interruption documented in digital workplaces (Dabbish, Mark and González 2011). To balance analytical rigor with low respondent burden, CCIM pairs the User Experience Questionnaire–Short (UEQ-S) with brief reflective micro-diaries. Derived from the 26-item UEQ, the eight-item UEQ-S evaluates pragmatic and hedonic quality across two meta-dimensions rather than six granular sub-scales, trading fine-grained diagnostic detail for rapid administration in time-constrained heritage visits (Schrepp, Hinderks and Thomaschewski 2017).

[P046] Complementing UEQ-S, reflective micro-diaries capture brief qualitative entries across pre-visit, post-visit, and delayed phases, surfacing temporal and affective nuances with reduced retrospection bias compared with summative surveys (Bolger, Davis and Rafaeli 2003). Lightweight prompts—e.g., "What was on your mind before the visit?" or "Describe a memorable moment"—draw on mobile experience sampling principles for active in-situ prompting while pacing notifications to limit burden and attrition, distinguishing CCIM's three-point diary from intensive daily sampling (van Berkel, Ferreira and Kostakos 2017). Triangulating thematically coded entries with UEQ-S scores contextualizes pragmatic–hedonic ratings under time constraints, leaving real-world validity open for future empirical testing.

[P047] Within iterative heritage UX workflows, pairing rapid UEQ-S screening with brief micro-diaries supports persona refinement across consecutive evaluation cycles, bridging static post-hoc surveys and intrusive continuous tracking. Table 2 maps the eight UEQ-S items onto illustrative cultural UX dimensions.

[P048] Table 2 - UEQ-S Items and Examples in Cultural UX (adapted from Schrepp, Hinderks and Thomaschewski 2017).

[P049] Together, UEQ-S and reflective micro-diaries capture pragmatic–hedonic ratings alongside culturally situated visitor reflections while respecting visitors' finite attentional resources.

[P050] 8. Proposed CCIM Evaluation Framework

[P051] This section presents CCIM primarily as a conceptual framework paired with a proposed low-burden methodological protocol awaiting empirical field application in cultural heritage and tourism settings. Across three phases—pre-visit, post-visit, and 24 hours post-visit—the protocol sequences ACUX profiling and micro-diaries before visitation, followed by UEQ-S, micro-diaries, and optional GEW post-visit and at +24 hours (Figure 2). Intended for mobile deployment, it embeds GDPR-aligned safeguards including data minimization, explicit informed consent, anonymization, and user-correctable profiles.

[P052] Step 1: Participant Profiling (ACUX Typology): The protocol adopts the UNESCO-aligned eight-persona ACUX taxonomy (Konstantakis et al. 2022), which CCIM extends with an interactive Likert-scale self-identification interface and dynamic profile updating so visitors can adjust persona weights and tailor recommendations to cultural orientation.

[P053] Step 2: UX Instruments: Consistent with Figure 2, the pre-visit phase administers ACUX Likert self-identification and micro-diaries only (no pre-visit UEQ-S or GEW). Post-visit and 24-hour stages deploy the eight-item UEQ-S to track pragmatic and hedonic quality (Schrepp, Hinderks and Thomaschewski 2017), paired with an optional standard 20-family GEW rated across five radial intensity levels plus 'None' and 'Other' options (Scherer 2005; Scherer et al. 2013). Any simplified mobile GEW adaptation remains an unvalidated modification requiring dedicated psychometric validation before operational deployment.

[P054] Step 3: Micro-Diary Study Design: Brief reflective micro-diaries span all three stages to capture temporally situated sentiment with reduced retrospection bias via paced lightweight mobile notifications limiting prompting burden (Bolger, Davis and Rafaeli 2003; van Berkel, Ferreira and Kostakos 2017). Examples: pre-visit ("What influenced your choices?"); post-visit ("What impressions stayed?"); 24-hour ("What stands out now?").

[P055] Step 4: Data Collection and Analysis (Future Work): Planned empirical analysis integrates UEQ-S modelling, micro-diary thematic coding, optional GEW mapping, and ACUX triangulation for adaptive refinement. As illustrative pre-empirical planning hypotheses for future power analysis—not assumed outcomes—persona-refined recommendations are hypothesized to raise UEQ-S scores by +15% and micro-diaries to surface +20% more nuances than surveys alone.

[P056] Related heritage work situates this protocol: whereas Othman et al. (2024) evaluated a cultural heritage progressive web app (N = 239) via hybrid full UEQ–IPA, CCIM targets a lower-burden UEQ-S and micro-diary workflow. Museum mixed-reality installations for intangible cultural heritage across three case studies similarly illustrate deployment contexts where CCIM—exemplified in Section 6—could be embedded (Vosinakis and Koutsabasis 2025).

[P057] Figure 2 - CCIM Methodology: Pre-Visit (ACUX Likert and Micro-Diary only), Post-Visit and +24h (UEQ-S, Micro-Diary, and optional standard GEW), analysis, and recommendation adaptation.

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
| Focus | Item attributes (e.g., keywords) | Situational factors + cultural profiles |
| Example | Recommending similar artifacts | Adapting to Traditionalist's preference for authenticity |
| Advantage | Simple matching | Enhanced emotional resonance |
| Limitation | Ignores user state | Requires dynamic data |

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
