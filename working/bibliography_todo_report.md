# Bibliography Verification & Author-Confirmation TODO Report

Generated during Engineering Phase 2 using web/DOI lookup against publisher and
institutional repository records. No metadata was guessed; items below document
both resolved defects and exact fields still requiring author confirmation.

---

## 1. Resolved Defects (Verified Against Primary Sources)

| Ref / Source | Issue in Submitted Draft | Verified Correction |
|---|---|---|
| `[P071]` Garzón-Paredes and Royo-Vela 2023 | Missing volume, issue, and pages | *Journal of Heritage Tourism*, **18(4): 531–555**. DOI: `https://doi.org/10.1080/1743873X.2023.2178926` |
| `[P088]` Huang, Li and Tian 2025 | Out of alphabetical order; broken page range `1–1`; missing volume | *IEEE Access*, **13: 59405–59421**. DOI: `https://doi.org/10.1109/ACCESS.2025.3556938` (Note: still unused in text—decide to cite or remove) |
| `[P077]` Konstantakis 2023 | Missing proceedings/publisher; cited 9× as `Konstantakis et al., 2023` | Verified single-author ACM paper: *Proceedings of CHIGreece 2023*, Athens, 28–29 Sep 2023, pp. 1–5, ACM, DOI `https://doi.org/10.1145/3609987.3610017` |
| `[P075]` Konstantakis et al. 2018a (REPEAT) | APA formatting; incomplete venue (`MobileCH@ mobile HCI`) | *Proceedings of the 2nd Workshop on Mobile Access to Cultural Heritage (mobileCH 2018)*, CEUR Workshop Proceedings, **Vol. 2176** (`https://ceur-ws.org/Vol-2176/`) |
| `[P083]` Saariluoma and Jokinen 2014 | Wrong journal/volume (`International Journal of Human-Computer Studies, 72(12): 859–869`) conflicted with Taylor & Francis DOI | Verified journal & volume/issue: *International Journal of Human–Computer Interaction*, **30(4)**, DOI `https://doi.org/10.1080/10447318.2013.858460` (page range still to confirm) |
| `[P090]` Travis and Hodgson 2023 | Missing subtitle, edition, publisher | *Think like a UX researcher: How to observe users, influence design, and shape business strategy*, **2nd ed.**, CRC Press, DOI `https://doi.org/10.1201/9781003411116` |
| `[P067]` An et al. 2018 | Flagged 5th author surname `Admad` | Verified: `M. Admad` matches the official ACM/HBKU DOI record (`10.1145/3265986`) |

---

## 2. Open Items Requiring Author Confirmation (Do Not Guess)

### 2.1 Missing Reference: `Hinderks et al. 2019` (cited in `[P045]`, `[P053]`)
Two verified papers by Hinderks et al. match the UEQ/UEQ-S context. Please confirm which one was intended (or whether both should be cited):
- **Candidate A (2019, UX KPI):** Hinderks, A., Schrepp, M., Domínguez Mayo, F.J., Escalona, M.J. and Thomaschewski, J. 2019. Developing a UX KPI based on the User Experience Questionnaire. *Computer Standards & Interfaces*, 65: 38–44. DOI: `https://doi.org/10.1016/j.csi.2019.01.007`
- **Candidate B (2018, UEQ-S Benchmark):** Hinderks, A., Schrepp, M. and Thomaschewski, J. 2018. A Benchmark for the Short Version of the User Experience Questionnaire. In: *Proceedings of the 14th International Conference on Web Information Systems and Technologies (WEBIST 2018)*, pp. 373–377. SciTePress. DOI: `https://doi.org/10.5220/0007188303730377`

### 2.2 Missing Reference: `Serafin et al. 2023` (cited twice in `[P059]`)
- Cited for rural offline caching / accessibility and digital heritage equity.
- Web lookup did **not** locate a 2023 Serafin et al. paper on rural offline caching for cultural heritage (only a 2023/2024 ArtsIT VR Glass Harmonica museum paper and a VR hearing-impairment review).
- **Action needed:** Authors must supply the exact intended reference or replace the citation in Section 9.

### 2.3 Author Mismatch & ACUX-R Citation: `Konstantakis 2023` (`[P077]`)
- `[P077]` (`10.1145/3609987.3610017`, CHIGreece 2023) is single-authored (`Konstantakis, M. 2023`), yet the text cites `Konstantakis et al., 2023` 9 times.
- Meanwhile, the multi-author **ACUX-R** paper is `Konstantakis, M., Christodoulou, Y., Aliprantis, J. and Caridakis, G. 2022. ACUX Recommender: A Mobile Recommendation System for Multi-Profile Cultural Visitors Based on Visiting Preferences Classification. Big Data and Cognitive Computing, 6(4): 144.`
- **Action needed:** Confirm whether to (a) change in-text `Konstantakis et al., 2023` → `Konstantakis 2023` and/or (b) add the 2022 ACUX-R journal article (making `[P076]` `2022a` and ACUX-R `2022b`).

### 2.4 Year / `a`/`b` Disambiguations
- **Casillo et al. (`[P065]` vs. `[P070]`):** `[P070]` (*Journal of Ambient Intelligence and Humanized Computing*, 14(4): 3109–3127) was published online in August 2021 and assigned to a 2023 print issue. Confirm whether to keep `Casillo et al. 2021a` / `2021b` or update `[P070]` to `Casillo et al. 2023` (which resolves the `a`/`b` collision) and specify which paper each in-text citation (`[P014]`, `[P031]`, `[P032]`) refers to.
- **Konstantakis et al. 2018 (`[P074]` CURE vs. `[P075]` REPEAT):** Confirm which of `2018a`/`2018b` (or both) is cited in `[P015]` (currently `Konstantakis, 2018`), and supply exact page numbers/DOI for `[P074]` (BCS HCI 2018) and `[P075]` (CEUR Vol. 2176).
- **Schrepp, Hinderks and Thomaschewski 2017 (`[P072]` UEQ Benchmark vs. `[P087]` UEQ-S):** Disambiguate `2017a` vs. `2017b` across `[P015]`, `[P020]`, `[P045]`, `[P046]`, `[P053]`, `[P059]` (nearly all refer to UEQ-S `2017b`; confirm whether `[P072]` is still needed).

### 2.5 Minor Metadata Completions
- **`[P083]` Saariluoma and Jokinen 2014:** Confirm exact page range in *International Journal of Human–Computer Interaction*, 30(4).
- **`[P088]` Huang, Li and Tian 2025:** Unused in manuscript text—confirm whether to cite or remove.
- **`[P089]` Spillers 2023 & `[P091]` User Interviews 2024:** Add access dates (or replace grey-literature URLs with peer-reviewed diary-study citations).
- **`[P092]` Vosinakis 2025:** Confirm awarding university and access date.
