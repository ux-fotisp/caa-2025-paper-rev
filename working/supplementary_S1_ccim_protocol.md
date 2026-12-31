# Supplementary File S1 — CCIM Conceptual Matching Rules, Three-Stage Longitudinal UX Protocol, and Hypothetical Six-POI Worked Trace

**Companion file to:** *Culturally Contextualized Intelligent Matching (CCIM): An ACUX-Based Framework for Adaptive Heritage Recommendations and User Experience Evaluation*  
**Authors:** Fotios Pastrakis, Markos Konstantakis, George Caridakis (Department of Cultural Technology and Communication, University of the Aegean, 81100 Mytilene, Greece)  
**Archive & License:** Zenodo (`https://doi.org/10.5281/zenodo.17099756`), licensed under Creative Commons Attribution 4.0 International (`CC-BY 4.0`).  
**Methodological Status:** Strictly conceptual, pre-empirical design-and-evaluation specification. **Zero human-subject empirical data were collected or analyzed.** All numerical examples (`S1.3`, `ccim_poi_tags_hypothetical.csv`, `ccim_worked_trace_hypothetical.json`) are strictly hypothetical and illustrative to verify deterministic mathematical consistency.

---

## S1.1 Pre-Visit Eight-Item ACUX Five-Point Likert Self-Identification Instrument & Initialization Eq. (1)

Grounded in the eight UNESCO-aligned cultural visitor personas harmonized by Konstantakis et al. (2022a) (`https://doi.org/10.3390/digital2030020`), consenting visitors complete one five-point self-identification item per persona immediately prior to site entry (**Stage 1**). Zero pre-visit UEQ-S or Geneva Emotion Wheel (GEW) items are administered.

**Instruction displayed to visitor:** *"Please rate how closely each statement reflects what you hope to experience during today's visit (1 = Not at all like me; 2 = A little like me; 3 = Moderately like me; 4 = Much like me; 5 = Very much like me). You may inspect, adjust, or reset these preferences at any time via sliders, or skip profiling altogether to browse the complete non-personalized site guide."*

| Item ID | Code | ACUX Persona | Five-Point Likert Statement (1–5) | Governance & Privacy Note |
|---|---|---|---|---|
| ACUX-1 | `AR` | Archaeologist | I want detailed historical context, excavation evidence, epigraphic detail, and architectural background behind sites and artifacts. | Standard cultural preference item |
| ACUX-2 | `RS` | Religious Seeker | I am interested in sacred spaces, spiritual traditions, rituals, and the religious significance of heritage sites. | **GDPR Art. 9 flag:** may disclose religious/philosophical beliefs; requires separate granular opt-in consent and may be skipped without penalty |
| ACUX-3 | `AS` | Art Seeker | I am drawn to aesthetic qualities, artistic styles, visual craftsmanship, and expressive works. | Standard cultural preference item |
| ACUX-4 | `NA` | Naturalist | I enjoy connecting cultural sites with surrounding landscapes, flora, geology, and open-air settings. | Standard cultural preference item |
| ACUX-5 | `GO` | Gourmand | I value local culinary traditions, historic foodways, and gastronomic heritage linked to the region. | Standard cultural preference item |
| ACUX-6 | `TR` | Traditionalist | I seek local customs, vernacular craft history, masonry conservation stories, and quieter spaces away from crowded primary corridors. | Standard cultural preference item |
| ACUX-7 | `VS` | Viral Seeker | I look for iconic monumental viewpoints, distinctive visual highlights, and memorable stops worth sharing. | Standard cultural preference item |
| ACUX-8 | `LS` | Leisure Seeker | I prefer a relaxed, comfortable pace with accessible highlights, shaded rest spots, and straightforward orientation. | Standard cultural preference item |

### Initialization Eq. (1) and Cold-Start / Override Rules
Let raw pre-visit Likert ratings be *r_k* ∈ {1, 2, 3, 4, 5} across personas *k* ∈ {1, ..., 8} (`TR, AR, AS, NA, RS, GO, VS, LS`):

1. **Shifted Normalization — Eq. (1):**  
   *w_k*^(0)^ = (*r_k* − 1) / ∑_(m=1..8) (*r_m* − 1) when ∑_(m=1..8) (*r_m* − 1) > 0, ensuring ∑_(k=1..8) *w_k*^(0)^ = 1.00 and assigning zero baseline weight to items rated `1` (*Not at all like me*).
2. **Uniform Cold-Start Fallback:**  
   If all eight items are rated `1` (denominator = 0), or if a visitor declines profiling while still using situational context filters, Eq. (1) assigns uniform weights *w_k*^(0)^ = 1/8 = 0.125 across all eight personas. Visitors declining personalization altogether receive the complete non-personalized curatorial site guide.
3. **Transparent Slider Override:**  
   Visitors can inspect active weights and adjust sliders manually at any stage; Rule 2 (`Eq. 4`) re-normalizes edited weights automatically and falls back to uniform `1/8 = 0.125` if all sliders are manually set to zero.

### Architectural Extension Over ACUX-R (`Konstantakis et al. 2022b`)
In ACUX-R (`https://doi.org/10.3390/bdcc6040144`), initial profile percentages derive from selecting at least five of 40 visual preference icons, its Adjustment Stage supports manual slider edits with immediate POI recalculation (`Partial*` persona refinement in Manuscript Table 1), and POI counts follow static proportional rounding (`DISP_i = ROUNDUP(SCORE_i / 100 × p_i, 0)`). CCIM preserves multi-profile transparency and manual slider override while adding: (a) eight-item five-point Likert initialization with `1/8` fallback (`Eq. 1`), (b) tiered situational hard filters and ordered relaxation (`Rule 3`), (c) a deterministic top-3 diversity floor (`Rule 3`), (d) closed-loop cumulative multi-stop route time budgeting (`Rule 4`, `Eqs. 6–7`), and (e) bounded `±0.10` post-visit and `+24h` UX feedback proposals gated by pragmatic usability (`Rules 1–2`, `Eqs. 2–4`).

---

## S1.2 Curatorial Tagging Schema, Deterministic Rules 1–4 (`Eqs. 2–7`), and Tiered Filter Fallback Table

### Curatorial POI Metadata & Tagging Schema
Heritage curators maintain auditable metadata for each archaeological point of interest (POI) or narrative unit *j*:

| Field | Type / Domain | Operational Definition |
|---|---|---|
| `poi_id` | String (`P1`, `P2`, ...) | Unique alphanumeric POI / narrative identifier (final tie-breaker in `Rule 3`) |
| `name` | String | Human-readable archaeological zone, gallery, or narrative title |
| `c_jk` (`TR..LS`) | 8 floats in `[0.00, 1.00]` | Curatorial ACUX affinity score per persona *k* ∈ {1..8} (independent intensity values; row sum not constrained to 1) |
| `dominant_tag` *d*(*j*) | Persona code (`TR..LS`) | Primary curatorial persona tag `argmax_k c_jk` evaluated by the top-3 diversity floor |
| `duration_min` *δ*(*j*) | Integer (minutes) | Estimated on-stop viewing/listening dwell time |
| `walk_times` *τ*(*u*, *v*) | Integer matrix (minutes) | Symmetric or directed walking times between site Entrance *E* and all candidate stops |
| `step_free` | Boolean | Step-free mobility-accessible path availability (**Tier-0** constraint when requested) |
| `offline_ready` | Boolean | Local audio/text/map bundle cached on device (**Tier-0** constraint when offline) |
| `crowd_level` | Enum (`Low`, `Moderate`, `High`) | Observed or scheduled congestion tier (**Tier-1 Priority 1** preference) |
| `shelter` | Enum (`indoor`, `shaded`, `unsheltered`) | Weather/sun protection level (**Tier-1 Priority 2** preference) |
| `max_leg_min` | Integer (minutes) | Walking leg duration threshold (**Tier-1 Priority 3** preference) |
| `serendipitous` | Boolean | Optional curatorial flag marking lesser-visited stops eligible to satisfy the Slot 3 diversity floor |

### Formal Deterministic Rules 1–4 (`Eqs. 2–7`)

1. **Rule 1 — Feedback-to-Weight Mapping (`Eq. 2`):**
   - **Pragmatic-Cultural Separation Gate:** Compute mean post-visit (or `+24h`) UEQ-S Pragmatic Quality *PQ* ∈ `[−3, +3]` across items 1–4. If *PQ* < `0.0`, CCIM triggers routing or interface layout simplifications only and sets automatic *Δw_k*^prop^ = `0` for all *k* ∈ {1..8} so navigation or UI friction never distorts cultural persona weights.
   - **Active Cultural Feedback Branch (*PQ* ≥ `0.0`):** Combine coded micro-diary polarity *d_k* ∈ `{−1, 0, +1}` for persona *k* with optional GEW normalized signed intensity:  
     *g_k* = `(1 / |M_k|) ∑_(m ∈ M_k) v_m (I_m / 5)` ∈ `[−1, +1]`  
     across GEW emotion-family selections *M_k* linked to persona *k* (valence sign *v_m* ∈ `{−1, +1}`, radial intensity ring *I_m* ∈ `{1, 2, 3, 4, 5}`; `'None'` or unmapped `'Other'` = `0`). Set *u_k* = `(*d_k* + *g_k*) / 2` when GEW is completed for *k* and *u_k* = *d_k* otherwise. Proposed weight change is:  
     **Eq. (2):** *Δw_k*^prop^ = `clip(0.10 × u_k, −0.10, +0.10)`  
     Every non-zero proposal requires explicit visitor confirmation. Step bound *α* = `0.10` and equal diary–GEW weighting are conceptual defaults awaiting empirical calibration.

2. **Rule 2 — Clamping, Re-Normalization, and Stability Proof (`Eqs. 3–4`):**
   - **Eq. (3):** *w̃_k* = `min(1, max[0, w_k^(t) + Δw_k])` for *k* ∈ {1..8}, with normalizing sum *Z* = `∑_(m=1..8) w̃_m`.
   - **Eq. (4):** *w_k*^(t+1)^ = `*w̃_k* / Z` if *Z* > `10^−6`, else uniform `1/8 = 0.125`.
   - **Stability Proof:** Starting from any valid normalized vector (`∑_(k=1..8) w_k^(t) = 1.0`, *w_k*^(t)^ ≥ `0`) under bounded updates *Δw_k* ∈ `[−0.10, +0.10]`, each term satisfies `max(0, w_k^(t) + Δw_k) ≥ w_k^(t) − 0.10`, guaranteeing *Z* ≥ `1.0 − 8(0.10) = 0.20 > 10^−6 > 0` (attained at uniform *w_k*^(t)^ = `0.125` with all *Δw_k* = `−0.10`). The `1/8` fallback branch protects specifically against manual all-zero slider overrides.

3. **Rule 3 — Tiered Hard-Filter Fallback and Top-3 Diversity Floor (`Eq. 5`):**
   - **Tiered Filtering & Ordered Relaxation:** Enforce Tier-0 inviolable filters first to form *F_0*, then apply Tier-1 filters (see fallback table below).
   - **Weighted Affinity Ranking — Eq. (5):** Rank surviving feasible POIs *j* ∈ *F* descending by:  
     *S*(*j*) = `∑_(k=1..8) w_k × c_jk`  
     breaking ties deterministically by shorter walking time from the current anchor and then alphanumeric `poi_id`.
   - **Deterministic Top-3 Diversity Floor:** If `|F| ≥ 3` and the top three ranked stops all share the same dominant tag *d*(*j*) = `p*` without curator `serendipitous = True`, promote the highest-scoring feasible non-`p*` or serendipitous candidate in *F* into **Slot 3** and shift the former rank-3 candidate to **Slot 4** (preserving relative order of remaining candidates). If no non-`p*` or serendipitous candidate exists in *F*, retain *S*(*j*) order and log `diversity_slot_unfilled = True`.

4. **Rule 4 — Cumulative Multi-Stop Route Time Budget (`Eqs. 6–7`):**
   - **Closed-Loop Budget Constraint — Eq. (6):** For an ordered route *R* = `(*E*, *j_1*, ..., *j_m*, *E*)` starting and ending at Entrance *E* (*u_0* = *E*):  
     *T*(*R*) = `∑_(i=1..m) [τ(u_(i−1), j_i) + δ(j_i)] + τ(j_m, E) ≤ T_max`
   - **Sequential Greedy Packing — Eq. (7):** Iterate through the post-diversity candidate list with current anchor *u* (initialized to *E*) and elapsed time *T_used* (initialized to `0`). Accept candidate *c* if and only if:  
     *T_used* + *τ*(*u*, *c*) + *δ*(*c*) + *τ*(*c*, *E*) ≤ *T_max*  
     On acceptance, update *T_used* ← *T_used* + *τ*(*u*, *c*) + *δ*(*c*) and *u* ← *c*. On rejection, **skip** *c* and continue testing remaining feasible candidates so shorter downstream stops can utilize remaining budget.

### Tier-0 and Tier-1 Filter Fallback Decision Table

| Tier / Priority | Constraint | Relaxation Policy | System Behavior & Visitor UI Notification |
|---|---|---|---|
| **Tier 0 (Inviolable)** | Step-free mobility access (when requested); single-stop closed-loop feasibility (`τ(E,j) + δ(j) + τ(j,E) ≤ T_max`); local offline pack (when offline) | **Never relaxed** | If `|F_0| = 0`: **halt route generation** and display an accessible non-routed site overview explaining which physical/time constraint excluded routes. If `1 ≤ |F_0| < 3`: return all feasible stops without artificial padding. |
| **Tier 1 — Level 0** | All active visitor preferences: Crowding ≤ threshold, Weather/Shelter required, Leg walk ≤ limit | No relaxation if `|F| ≥ 1` | Proceed directly to `Eq. (5)` ranking and top-3 diversity check. |
| **Tier 1 — Level 1** | **(1) Crowding threshold** | Relaxed **first** if Level 0 yields `|F| = 0` while `|F_0| ≥ 1` | Stop relaxation if `|F| ≥ 1`; display explicit UI notice (*"Crowding filter relaxed to return accessible stops within your time budget"*). |
| **Tier 1 — Level 2** | **(2) Weather / Shelter requirement** | Relaxed **second** (alongside Crowding) only if Level 1 still yields `|F| = 0` | Stop relaxation if `|F| ≥ 1`; display explicit UI notice (*"Crowding and shelter preferences relaxed; exposed stops flagged"*). |
| **Tier 1 — Level 3** | **(3) Leg walking distance limit** | Relaxed **third** only if Level 2 still yields `|F| = 0` | Returns `F = F_0` (`|F| ≥ 1` guaranteed); display explicit UI notice (*"Walking-leg preference relaxed while preserving step-free and total time limits"*). |

---

## S1.3 Hypothetical Six-POI Archaeological Park Worked Numerical Trace (Non-Empirical)

> **Non-Empirical Disclaimer:** The following trace is **strictly hypothetical and illustrative** (zero empirical human-subject data). Every equation and 4-decimal output is verified programmatically by `scripts/verify_ccim_math.py` and provided in machine-readable form in `ccim_poi_tags_hypothetical.csv` and `ccim_worked_trace_hypothetical.json`.

### Scenario Constraints & Step (i) Weight Initialization
- **Constraints:** Closed-loop visit budget *T_max* = `90 min` starting and ending at Entrance `E`; **Tier-0:** `step_free = True` and `offline_ready = True` required; **Tier-1:** maximum crowding = `Moderate`, `shade/indoor shelter` required.
- **Step (i) Pre-Visit 5-Point ACUX Likert Ratings:** `TR = 5, AR = 4, AS = 3, NA = 2, RS = 1, GO = 1, VS = 1, LS = 1`.
- **Shifted Numerators (*r_k* − 1):** `TR = 4, AR = 3, AS = 2, NA = 1, RS = 0, GO = 0, VS = 0, LS = 0` (`denominator = 10`).
- **Baseline Weights *w*^(0)^ (`Eq. 1`):** `TR = 0.40, AR = 0.30, AS = 0.20, NA = 0.10, RS = 0.00, GO = 0.00, VS = 0.00, LS = 0.00` (`sum = 1.00`).

### Steps (ii)–(iv) Six-POI Curatorial Pool, Tiered Filtering, `S(j)` Scoring & Diversity Promotion

| POI ID & Name | Curatorial ACUX Tags (`unlisted = 0.00`) | Dom. Tag | Dur. *δ* | Context Metadata | Filter Status | Affinity *S*(*j*) (`w^(0)`) | Rank → Post-Diversity Slot |
|---|---|---|---|---|---|---|---|
| `P1` Shaded Artisan Workshop | `TR 0.90, AR 0.70, AS 0.30, NA 0.10` | `TR` | `25 min` | Step-free, Offline, `Low` crowd, Shaded | **PASS** (Tier 0 & Tier 1) | **`0.640`** | Rank 1 → **Slot 1** |
| `P2` Conservation and Masonry Terrace | `TR 0.85, AR 0.75, AS 0.25, NA 0.20` | `TR` | `20 min` | Step-free, Offline, `Moderate` crowd, Shaded | **PASS** (Tier 0 & Tier 1) | **`0.635`** | Rank 2 → **Slot 2** |
| `P3` Site Museum Introduction | `TR 0.80, AR 0.45, AS 0.50, NA 0.10` | `TR` | `25 min` | Step-free, Offline, `Moderate` crowd, Indoor | **PASS** (Tier 0 & Tier 1) | **`0.565`** | Rank 3 → **Displaced to Slot 4** |
| `P4` Epigraphic Gallery | `TR 0.50, AR 0.90, AS 0.40, NA 0.00` | `AR` | `20 min` | Step-free, Offline, `Low` crowd, Indoor | **PASS** (Tier 0 & Tier 1) | **`0.550`** | Rank 4 → **Promoted to Slot 3 (Diversity)** |
| `P5` Monumental Agora | `TR 0.30, AR 0.60, AS 0.80, NA 0.10, VS 0.90` | `VS` | `20 min` | Step-free, Offline, `High` crowd, Unsheltered | **EXCLUDED** (Tier-1 `High` crowd & unsheltered) | *(0.470)* | Excluded |
| `P6` Panoramic Acropolis Path | `TR 0.20, AR 0.40, AS 0.30, NA 0.90` | `NA` | `30 min` | **Non-step-free**, Offline, `High` crowd, Unsheltered | **EXCLUDED** (Tier-0 non-step-free + Tier-1) | *(0.350)* | Excluded |

- **Diversity Floor Verification:** Surviving feasible set *F* = `{P1, P2, P3, P4}` (`|F| = 4 ≥ 3`). Initial top 3 (`P1, P2, P3`) all share dominant tag `d(j) = TR` with `serendipitous = False`. Rule 3 promotes highest-scoring non-`TR` feasible candidate `P4` (`d(P4) = AR`, *S* = `0.550`) into **Slot 3** and shifts `P3` (*S* = `0.565`) to **Slot 4**, yielding post-diversity candidate sequence **`[P1, P2, P4, P3]`**.

### Step (v) Sequential Greedy Multi-Stop Route Packing (`Rule 4`, `Eqs. 6–7`)
- **Walking-Time Matrix Legs:** `E–P1 = 6 min` (`P1–E = 6`), `P1–P2 = 7 min`, `P2–E = 8 min`, `P2–P4 = 6 min`, `P4–E = 5 min`, `P4–P3 = 3 min`, `P3–E = 4 min`.

| Step | Candidate *c* | Current Anchor *u* | Elapsed *T_used* | Walk *τ*(*u*,*c*) | Dwell *δ*(*c*) | Return *τ*(*c*,*E*) | Projected Closed Loop (`Eq. 7`) | Decision & Updated *T_used* |
|---:|---|---|---:|---:|---:|---:|---|---|
| 1 | `P1` | `E` | `0 min` | `6 min` | `25 min` | `6 min` | `0 + 6 + 25 + 6 = 37 ≤ 90` | **ACCEPT** (*T_used* = `31 min`, *u* = `P1`) |
| 2 | `P2` | `P1` | `31 min` | `7 min` | `20 min` | `8 min` | `31 + 7 + 20 + 8 = 66 ≤ 90` | **ACCEPT** (*T_used* = `58 min`, *u* = `P2`) |
| 3 | `P4` | `P2` | `58 min` | `6 min` | `20 min` | `5 min` | `58 + 6 + 20 + 5 = 89 ≤ 90` | **ACCEPT** (*T_used* = `84 min`, *u* = `P4`) |
| 4 | `P3` | `P4` | `84 min` | `3 min` | `25 min` | `4 min` | `84 + 3 + 25 + 4 = 116 > 90` | **SKIP** (*T_used* remains `84 min`, *u* = `P4`) |

- **Final Closed-Loop Route:** **`E → P1 → P2 → P4 → E`** with total duration *T*(*R*) = `84 + 5 = 89 min ≤ 90 min` (`Eq. 6`).

### Step (vi) Post-Visit UX Feedback, Clamping, Re-Normalization & Next-Cycle Shift (`Rules 1–2`)
1. **Usability Gate Check (`Rule 1`):** Hypothetical post-visit UEQ-S records Pragmatic Quality *PQ* = **`+1.75`** (`≥ 0.0`, passing the pragmatic-cultural separation gate) and Hedonic Quality *HQ* = **`+1.50`**.
2. **Feedback-to-Weight Mapping (`Eq. 2`):**
   - **`AR` (`Archaeologist`):** Coded diary reflection praises epigraphic detail (*d_AR* = `+1`), paired with optional GEW `Interest` (*v* = `+1`) at radial ring `5/5` (*g_AR* = `+1.00`) → *u_AR* = `(+1 + 1.00) / 2 = +1.00` → *Δw_AR*^prop^ = `clip(0.10 × 1.00, −0.10, +0.10) =` **`+0.10`**.
   - **`TR` (`Traditionalist`):** Coded diary critique notes repetitive craft overview (*d_TR* = `−1`), paired with optional GEW `Disappointment` (*v* = `−1`) at radial ring `1/5` (*g_TR* = `−0.20`) → *u_TR* = `(−1 − 0.20) / 2 = −0.60` → *Δw_TR*^prop^ = `clip(0.10 × −0.60, −0.10, +0.10) =` **`−0.06`**.
   - Remaining six personas: *Δw_k*^prop^ = `0.00`.
3. **Visitor Confirmation, Clamping & Re-Normalization (`Eqs. 3–4`):**
   - Clamped intermediate weights *w̃*: `AR = 0.30 + 0.10 = 0.40`, `TR = 0.40 − 0.06 = 0.34`, `AS = 0.20`, `NA = 0.10`, others `0.00` → Normalizing sum *Z* = **`1.04`** (`> 10^−6`).
   - Re-normalized updated weights *w*^(1)^:  
     `AR = 0.40 / 1.04 =` **`0.3846`**, `TR = 0.34 / 1.04 =` **`0.3269`**, `AS = 0.20 / 1.04 =` **`0.1923`**, `NA = 0.10 / 1.04 =` **`0.0962`**, others `0.0000` (`sum = 1.0000`).
4. **Next-Cycle Score Verification:** Under *w*^(1)^, `P4` (*Epigraphic Gallery*) rises from `0.5500` to **`0.5865`**, organically surpassing `P3` (*Site Museum Introduction*) at **`0.5404`**.

---

## S1.4 Unified Four-Stage UX Evaluation Protocol, Administration Prompts & Ethical Governance

### Unified Four-Stage Administration Schedule (Mapped 1:1 to Manuscript Figure 2)

| Unified Stage | Timing & Trigger | Instruments / Rules Executed | Mid-Visit Prompts? | Target Construct & Epistemic Scope |
|---|---|---|---|---|
| **Stage 1: Pre-Visit Profiling & Baseline Capture** | Immediately prior to entry (QR / mobile web / walk-up kiosk) | GDPR consent + separate Art. 9 opt-in; 8-item ACUX Likert sheet (`Eq. 1`); 1 pre-visit micro-diary prompt | **No** | Baseline multi-profile weights (`1/8` fallback + slider override) and visit expectations (zero pre-visit UEQ-S or GEW) |
| **Stage 2: Context-Filtered Matching & Multi-Stop Routing** | On-entry / route generation | Tier-0/Tier-1 filtering, `Eq. (5)` *S*(*j*) ranking, top-3 diversity floor (`Rule 3`), greedy cumulative *T_max* packing (`Rule 4`, `Eqs. 6–7`) | **No** | Feasible closed-loop multi-stop itinerary respecting accessibility, offline caching, crowding, shelter, and total time |
| **Stage 3: Post-Visit & +24h Staged UX Evaluation** | Site exit (1 notification) and `+24h` follow-up (max 1 paced reminder) | Unmodified 8-item **UEQ-S**; post-visit and `+24h` micro-diaries; **optional** standard 20-family **GEW** | **No** (`+24h` is explicitly retrospective) | Pragmatic and hedonic quality of the **CCIM recommendation interface and delivered guidance** (not the physical site alone); recall-bias and ecological-validity properties remain open empirical questions |
| **Stage 4: Bounded Profile Refinement & Empirical Validation** | Post-evaluation / future controlled or crossover trials | Pragmatic-cultural usability gate (`Rule 1`, `Eq. 2`), clamping & re-normalization (`Rule 2`, `Eqs. 3–4`), explicit visitor confirmation; mixed-effects testing of `P1` and `P2` | **No** | Separates UI usability fixes (*PQ* < 0) from `±0.10` user-confirmed cultural weight updates; pilot-informed power planning |

### Reflective Micro-Diary Prompt Card (1–2 Short Sentences; Optional Voice-to-Text)
- **Pre-Visit (Stage 1):** *"What influenced your choices or expectations for today's visit?"*
- **Post-Visit (Stage 3 — Exit):** *"What impressions from the guidance or recommended stops stayed with you?"*
- **+24-Hour Follow-Up (Stage 3 — Delayed):** *"Looking back a day later, what stands out most from the visit now?"*

### Unmodified Eight-Item UEQ-S & Optional 20-Family GEW Administration Notes
1. **UEQ-S (`Schrepp, Hinderks and Thomaschewski 2017`, `https://doi.org/10.9781/ijimai.2017.09.001`):** Administer all eight original bipolar pairs unchanged on the seven-point scale (`−3` to `+3`): Pragmatic items 1–4 (`Obstructive/Supportive`, `Complicated/Easy`, `Inefficient/Efficient`, `Confusing/Clear`) and Hedonic items 5–8 (`Boring/Exciting`, `Not interesting/Interesting`, `Conventional/Inventive`, `Usual/Leading edge`), preceded by the explicit target instruction: *"Please rate the mobile recommendation guide and the interpretive content it delivered today, rather than the physical heritage site itself."*
2. **Optional Standard 20-Family GEW (`Scherer 2005; Scherer et al. 2013`):** Respondents selectively mark radial intensity (`1–5`) on one experienced emotion family or a blend of families, or select `'None'` or `'Other'` (e.g., *awe*, *nostalgia*). Official University of Geneva (UNIGE CISA) documentation currently lists full validated packages with instructions only in **English, French, and German** (with no validated Greek instrument yet listed); Greek or multilingual trials require forward–backward translation and psychometric verification beforehand, and no unvalidated simplified mobile GEW layout is permitted without dedicated psychometric testing.

### GDPR Governance, Epistemic Boundaries & Accessibility Checklist
- **Pseudonymous Linkage & Post-Linkage Anonymization:** Store random `study_id` keys separately from encrypted reminder contact tokens; purge contact mappings once `+24h` linkage closes to anonymize research records under explicit retention and withdrawal controls.
- **GDPR Art. 9 & Art. 8 Safeguards:** Require separate granular opt-in consent for `ACUX-2` (*Religious Seeker*) and human-reviewed de-identification of free-text micro-diaries before coding; require GDPR Art. 8 parental consent and age-appropriate assent whenever minors participate.
- **Design-Intent Epistemic Boundary:** Uniform `1/8` fallback weights, visitor-editable sliders, and the top-3 diversity floor are specified to prevent deterministic single-persona lock-in on initial routes; whether they measurably mitigate filter-bubble exposure or representational bias for underrepresented visitors must be audited empirically in live trials.
- **Accessibility & Offline Readiness:** Target **WCAG 2.2 Level AA** (`https://www.w3.org/TR/WCAG22/`) with pre-cached offline curatorial bundles and complete non-personalized site-guide access for visitors declining profiling.
