# Supplementary File S1 — CCIM Conceptual Matching & Three-Stage Longitudinal UX Protocol

**Companion file to:** *Culturally Contextualized Intelligent Matching: User Profiling Analysis and Model Development based on ACUX typology for Matching Personas and Evaluation of User Experience*  
**Authors:** Fotios Pastrakis, Markos Konstantakis, George Caridakis (Department of Cultural Technology and Communication, University of the Aegean, Mytilene, Greece)  
**Status:** Pre-empirical conceptual design-and-evaluation protocol (no human-subject data collected). Hosted separately outside the 5,000-word JCAA main manuscript limit.

---

## S1.1 Pre-Visit 8-Item ACUX 5-Point Likert Self-Identification Instrument

Grounded in the eight UNESCO-aligned cultural visitor personas established in `Konstantakis et al. (2022a)` (`https://doi.org/10.3390/digital2030020`), visitors complete one self-identification item per persona immediately prior to entry. No pre-visit UEQ-S or Geneva Emotion Wheel (GEW) items are administered.

**Instruction shown to visitor:** *"Please rate how closely each statement reflects what you hope to experience during today's visit (1 = Not at all like me; 2 = A little like me; 3 = Moderately like me; 4 = Much like me; 5 = Very much like me). You may revise or reset these preferences at any time, or skip profiling to browse our standard non-personalized site guide."*

| Item ID | ACUX Persona | Draft Self-Identification Statement (5-point Likert, 1–5) | Operational Sensitivity Note |
|---|---|---|---|
| ACUX-1 | Archaeologist | I want detailed historical context, excavation evidence, and architectural background behind sites and artifacts. | Standard preference item |
| ACUX-2 | Religious Seeker | I am interested in sacred spaces, spiritual traditions, rituals, and the religious significance of heritage sites. | **GDPR Art. 9 flag:** may reveal religious/philosophical beliefs; requires explicit, separate opt-in consent and may be skipped without penalty |
| ACUX-3 | Art Seeker | I am drawn to aesthetic qualities, artistic movements, craftsmanship, and expressive visual works. | Standard preference item |
| ACUX-4 | Naturalist | I enjoy connecting cultural sites with surrounding landscapes, ecology, flora, geology, and outdoor settings. | Standard preference item |
| ACUX-5 | Gourmand | I value local culinary traditions, historic foodways, and gastronomic experiences linked to the area. | Standard preference item |
| ACUX-6 | Traditionalist | I seek authentic local customs, vernacular stories, preservation practices, and quieter routes away from crowded tourist paths. | Standard preference item |
| ACUX-7 | Viral Seeker | I look for iconic viewpoints, distinctive visual stories, and memorable highlights worth sharing with friends or online. | Standard preference item |
| ACUX-8 | Leisure Seeker | I prefer a relaxed, comfortable pace with accessible highlights, shaded rest spots, and easy orientation. | Standard preference item |

### Weight Normalization & Fallback Rules
Let raw visitor ratings be `r_p ∈ {1, 2, 3, 4, 5}` for personas `p = 1..8`.

1. **Shifted normalization:** `w_p = (r_p - 1) / sum_{k=1..8}(r_k - 1)`, ensuring `sum(w_p) = 1.0` and allowing a rating of `1` (*not at all like me*) to contribute zero weight rather than inflating inactive personas.
2. **Cold-start / zero-variance fallback:** If all eight items are rated `1` (denominator = `0`), or if a visitor declines profiling while opting to use filters, assign uniform weights `w_p = 1/8 = 0.125`. If a visitor declines personalization altogether, bypass persona ranking and serve the standard curatorial non-personalized site guide.
3. **Manual user override:** Visitors can inspect a plain-language summary of active persona weights and override any weight manually using sliders at any point (re-normalized automatically to sum to `1.0`).

### Delta vs. ACUX-R Baseline (`Konstantakis et al. 2022b`)
ACUX-R (`https://doi.org/10.3390/bdcc6040144`) derives profile percentages from selecting at least 5 of 40 visiting-preference icons (`SCORE_i = s_i / s × 100`), supports manual slider adjustment, and allocates POIs via static proportional rounding (`DISP_i = ROUNDUP(SCORE_i / 100 × p_i, 0)`). CCIM preserves multi-profile transparency and manual override while adding: (a) brief 8-item Likert self-identification, (b) explicit hard situational context filters, (c) a top-3 diversity floor, and (d) a bounded post-visit / `+24h` UX feedback update loop.

---

## S1.2 Context-Filtered Affinity Ranking, Diversity Floor & Bounded Feedback Update

### Curatorial POI / Narrative Tagging Schema
Curators maintain structured metadata for each archaeological POI or interpretive narrative unit `j`:

| Field | Domain / Format | Description |
|---|---|---|
| `poi_id` | String | Unique site/exhibit/narrative identifier |
| `zone_type` | Enum (`monumental`, `workshop`, `epigraphy`, `museum_gallery`, `landscape`, `conservation`) | Interpretive zone classification |
| `acux_tags (c_{j,1..8})` | 8 floats in `[0.0, 1.0]` | Normalized curatorial relevance score per ACUX persona (`sum` not required to equal 1; each tag reflects intensity of persona fit) |
| `duration_min` | Integer | Estimated viewing/listening time in minutes |
| `walk_dist_m` | Integer | Distance from current anchor/previous stop (meters) |
| `shelter` | Enum (`indoor`, `shaded`, `open_air`) | Sun/rain exposure class |
| `step_free` | Boolean | Wheelchair / mobility-accessible path availability |
| `crowd_level` | Enum (`low`, `moderate`, `high`) | Estimated or live site congestion tier |
| `offline_pack` | Boolean | Audio/text/map assets cached locally for offline playback |
| `secondary_tag` | Boolean | Marks lesser-visited or serendipitous zones eligible for the diversity floor |

### Matching & Ranking Pipeline
1. **Hard situational filtering:** Exclude any candidate `j` failing visitor/site constraints (`duration_min > remaining_time_budget`, `step_free == false` when accessibility mode enabled, `shelter == open_air` under heat/rain advisory, `crowd_level == high` when visitor sets crowd avoidance, or `offline_pack == false` when offline).
2. **Weighted affinity scoring:** For every surviving candidate `j`, compute inner-product score:  
   `S(j) = sum_{p=1..8} (w_p × c_{j,p})`  
   Ties break by shorter `walk_dist_m`, then lower `crowd_level`, then curatorial completeness.
3. **Top-3 diversity floor:** Rank surviving candidates descending by `S(j)`. Inspect positions 1–3. If all three share the same dominant persona (`argmax_p c_{j,p}`) or `zone_type`, retain positions 1–2 and fill position 3 with the highest-scoring surviving candidate flagged for a different dominant persona or `secondary_tag = true` (e.g., an excavated artisan workshop or epigraphic display alongside a monumental corridor).

### Bounded Post-Visit / `+24h` UX Feedback Update Rule
All automated updates are **proposals requiring explicit visitor confirmation** and are capped at **`|Δw_p| ≤ 0.10` per evaluation cycle** (re-normalized after clipping to `[0, 1]`):

- **Pragmatic UEQ-S feedback (low score `< 0` on −3 to +3 scale):** Triggers **routing and interface scaffolding simplifications** (shorter walking links, simpler card text, offline-ready defaults, larger tap targets) **without distorting cultural persona weights**.
- **Hedonic UEQ-S feedback (low `< 0` or high `> +1`):** Flags narrative register and content depth for adjustment; paired with coded micro-diary themes (e.g., desire for deeper excavation context vs. lighter overview), proposes nudging relevant `w_p` up or down within `±0.10`.
- **Optional GEW appraisals:** High-intensity positive discrete selections (`Interest`, `Admiration`, `Pleasure`, `Contentment`) linked to a stop reinforce the stop's primary persona tags up to `+0.10` (proposed, user-confirmed); negative/low-control appraisals (`Disappointment`, `Boredom`, `Confusion` via `Other`) flag the corresponding narrative format or zone pacing for attenuation/revision.
- **Unchanged override rule:** Visitors can reject any proposed update and keep their previous weights or edit sliders directly.

---

## S1.3 Worked Numerical Trace (Illustrative Multi-Zone Archaeological Park & Site Museum)

**Scenario:** Hypothetical visitor arriving for **90 minutes** at midday (**heat/crowd advisory**: `avoid open_air`, `exclude crowd_level == high`, `offline mode == off`, `step_free == not required`).  
**Pre-visit Likert vector:** `r = [Archaeologist: 4, Religious Seeker: 1, Art Seeker: 3, Naturalist: 2, Gourmand: 1, Traditionalist: 5, Viral Seeker: 1, Leisure Seeker: 2]`.  
- Shifted values `(r_p - 1) = [3, 0, 2, 1, 0, 4, 0, 1]`; `sum = 11`.
- Normalized weights `w_p`:  
  `Arch = 0.273`, `Relig = 0.000`, `Art = 0.182`, `Nat = 0.091`, `Gourm = 0.000`, `Trad = 0.364`, `Viral = 0.000`, `Leis = 0.091` (sum = `1.001` due to rounding).

### Candidate Pool, Filtering & Scoring

| POI | Zone | Dominant Persona | Context Flags (min / shelter / crowd) | Hard Filter Result | Affinity Score `S(j)` |
|---|---|---|---|---|---|
| P1: Monumental Agora Core | `monumental` | `Viral` / `Arch` | 35m / `open_air` / `high` | **EXCLUDED** (`open_air` + `high` crowd) | *(excluded)* |
| P2: Shaded Artisan Workshop Remains | `workshop` | `Trad` (`0.9`), `Arch` (`0.7`), `Art` (`0.4`) | 25m / `shaded` / `low` | PASS | `0.273(0.7)+0.182(0.4)+0.364(0.9)+0.091(0.2) =` **`0.610`** |
| P3: Masonry Restoration & Craft Notes | `conservation` | `Trad` (`0.9`), `Arch` (`0.6`), `Nat` (`0.3`) | 20m / `shaded` / `low` | PASS | `0.273(0.6)+0.091(0.3)+0.364(0.9)+0.091(0.3) =` **`0.546`** |
| P4: Epigraphic Gallery (Site Museum) | `epigraphy` | `Arch` (`0.9`), `Trad` (`0.5`), `Art` (`0.4`) | 25m / `indoor` / `low` | PASS | `0.273(0.9)+0.182(0.4)+0.364(0.5)+0.091(0.3) =` **`0.528`** |
| P5: Shaded Terrace Overview (secondary) | `monumental` | `Arch` (`0.6`), `Art` (`0.6`), `Nat` (`0.5`), `Leis` (`0.7`) | 15m / `shaded` / `moderate` | PASS (`secondary_tag=true`) | `0.273(0.6)+0.182(0.6)+0.091(0.5)+0.364(0.2)+0.091(0.7) =` **`0.455`** |

### Top-3 Selection & Diversity Check
- Raw top 3 by `S(j)`: `P2` (Trad, `0.610`), `P3` (Trad, `0.546`), `P4` (Arch, `0.528`).
- Diversity check: `P2` and `P3` share `Trad`; `P4` brings `Arch` (`epigraphy` zone), so top 3 already covers two distinct personas and three distinct zone types (`workshop`, `conservation`, `epigraphy`). Total estimated visit time = `25 + 20 + 25 = 70 min` (`≤ 90 min` budget, leaving 20 min buffer for walking/rest). If a site's top 3 had all been `Trad`, `P5` (`monumental` overview) would replace rank 3 via the diversity floor.

### Post-Visit / `+24h` Update Example (Illustrative Only)
- Suppose the visitor records **UEQ-S pragmatic = `−0.5`** (navigation felt confusing between museum and park), **hedonic = `+1.8`**, micro-diary: *"Loved the ancient mason tool marks in the workshop, wished for clearer signage back to the inscriptions"*, and optional **GEW = `Interest` (4/5) + `Admiration` (3/5)**.
- **Proposed action:** (1) Simplify wayfinding map markers and turn-by-turn cards (pragmatic fix; no persona distortion). (2) Propose `+0.05` shift toward `Archaeologist` (`0.273 → 0.323`, capped well under `±0.10`, re-normalized across active weights) for future visits, pending visitor confirmation.

---

## S1.4 Three-Stage Longitudinal UX Evaluation Protocol & Prompt Sheet

### Administration Schedule & Construct Targets

| Stage | Timing & Trigger | Instruments Administered | Mid-Visit Capture? | Construct / Purpose |
|---|---|---|---|---|
| **Stage 1: Pre-Visit** | Immediately before entry (walk-up QR / mobile link / kiosk) | Informed consent + GDPR Art. 9 opt-in; 8-item ACUX Likert sheet (S1.1); Pre-visit micro-diary (1 prompt) | No | Baseline multi-profile affinity & visit expectations (no UEQ-S, no GEW) |
| **Stage 2: Post-Visit** | At exit / end of guided route (single notification) | 8-item **UEQ-S** (original unmodified pairs); Post-visit micro-diary (1–2 prompts); **Optional** standard 20-family GEW | No | Immediate pragmatic–hedonic quality of **CCIM recommendation interface & delivered guidance**, plus situated reflections |
| **Stage 3: +24h Follow-Up** | 24 hours post-visit (single paced reminder; max 1 gentle follow-up) | 8-item **UEQ-S** (original unmodified pairs); +24h micro-diary (1 prompt); **Optional** standard 20-family GEW | No (explicitly **retrospective**) | Delayed retention/salience check & comparison with Stage 2 ratings |

### Micro-Diary Prompt Sheet (Max 1–2 Short Sentences / Voice-to-Text Optional)
- **Pre-Visit:** *"What influenced your choices or expectations for today's visit?"* (Optional prompt: *"What are you most curious to discover?"*)
- **Post-Visit:** *"What impressions from the site or guidance stayed with you?"* (Optional prompt: *"Describe one moment that felt especially relevant—or confusing."*)
- **+24h Follow-Up:** *"Looking back a day later, what stands out most from the visit now?"*

### Unmodified 8-Item UEQ-S Administration Note
Source: `Schrepp, Hinderks and Thomaschewski (2017)` (`https://doi.org/10.9781/ijimai.2017.09.001`). **All eight bipolar adjective pairs are administered unchanged** on the standard 7-point scale (coded `−3` to `+3`):
- Pragmatic quality (items 1–4): `Obstructive / Supportive`, `Complicated / Easy`, `Inefficient / Efficient`, `Confusing / Clear`.
- Hedonic quality (items 5–8): `Boring / Exciting`, `Not interesting / Interesting`, `Conventional / Inventive`, `Usual / Leading edge`.
- **Target instruction shown above UEQ-S:** *"Please rate the mobile recommendation guide and the interpretive content it delivered today—not the heritage site itself."*

### Optional Standard 20-Family Geneva Emotion Wheel (GEW) Instructions
Source: `Scherer et al. (2013)` (`https://doi.org/10.1093/acprof:oso/9780199592746.003.0019`) & official University of Geneva CISA GEW documentation (`https://www.unige.ch/cisa/gew`).
- **Administration rule:** Respondents do **not** rate all 20 families separately. They **select one emotion family—or a blend of several experienced families—out of the 20 circular categories**, marking radial intensity across 5 circles (from low to high), or select **`None`** or **`Other`** (with brief optional free-text label, e.g., *awe*, *nostalgia*, *reverence*).
- **Language / Translation Warning:** Official UNIGE documentation currently provides full validated GEW instruments (terms + instructions) in **English, French, and German** (with validated term lists alone for Chinese, Dutch, Estonian, Finnish, Italian, Japanese, and Polish). **No validated Greek instrument is currently listed.** Any deployment in Greek or other unlisted languages requires formal forward–backward translation, cultural adaptation review, and psychometric verification prior to empirical data collection. Any simplified mobile layout is an unvalidated modification requiring dedicated psychometric testing.

### Pseudonymous Linkage, GDPR Art. 9 & Retention Workflow
1. **Separate keys:** Assign each consenting participant a random pseudonymous `study_id` (e.g., `CCIM-7F4A9`) for linking Stage 1, Stage 2, and Stage 3 responses. Store any email/SMS handle solely in an isolated, encrypted dispatch table destroyed immediately after `+24h` reminder dispatch (or earlier upon withdrawal).
2. **Post-linkage anonymization:** Once Stage 3 closes (or after a participant's reminder window expires), unlink and delete the dispatch mapping so research data become anonymized where designs permit.
3. **GDPR Art. 9 safeguards:** Flag `ACUX-2` (*Religious Seeker*) and open-ended micro-diary prompts for potential special-category data. Display explicit granular opt-in consent, instruct participants not to enter identifying names or sensitive personal details, and perform human-reviewed de-identification prior to thematic coding.
4. **Minors (GDPR Art. 8):** Adult studies exclude minors unless institutional ethics approval establishes parental consent workflows and age-appropriate assent language meeting member-state age thresholds.
5. **Decline / fallback & accessibility:** Visitors who decline consent or longitudinal tracking still receive a complete, non-personalized site guide. Interfaces target **WCAG 2.2 Level AA** (`https://www.w3.org/TR/WCAG22/`) with offline-first local caching and deferred synchronization for low-connectivity archaeological parks.
6. **Pilot-informed evaluation metrics:** Track completion times per stage and Stage 1 → Stage 2 → Stage 3 attrition rates during pilot testing before fixing final power calculations for controlled/crossover trials testing Research Propositions P1 and P2.
