# Approval Batch 017

Status: approved as recommended by Ajit on 2026-12-03 (00:08 Europe/Amsterdam, "approve batches 016 to 018 as recommended"). Applied: appetite review and low-DO factor approved for scenario use (still candidate models), no crowding term, UQ-021 and UQ-022 resolved, FISH_0013-0015 accepted, FISH_0016-0022 stay candidates, GRADE certainty approved for all 10. Fish growth in cool, low-oxygen and crowded water (open questions UQ-021 and UQ-022), 2026-12-02. Summary: [[Project/Fish Growth in Cool and Crowded Water|Fish Growth in Cool and Crowded Water]]. Report: `data/sources/research_reports/markdown/Tilapia growth in cool, low-oxygen and crowded water.md`.

Answer with one line, for example "approve batch 017 as recommended", or name the items you want changed.

## A. Model (scenario use, still a candidate model)

| # | Item | Recommendation |
|---|---|---|
| A1 | Keep the cool-water appetite cap and f_T as they are (22 °C = 0.674); add the evidence range as sensitivity cases (low: 0.53 at 22 °C, Qiang 2014; high: full appetite from 25 °C, Xie 2011) | **Approve.** Measured satiation at 28 °C is at or below the cap; the only conflicting farm fits once its feed is spread over the trial length the paper describes. |
| A2 | Low-DO appetite factor f_DO, on by default: 1 above 3 mg/L (fish up to 100 g) or 5.5 mg/L (from 200 g, straight line between); 0.6 at 1.5 mg/L; 0 at 0.8 mg/L | **Approve for scenario use.** Three controlled trials agree in direction (Tier 2, medium). The two thresholds come from one paper's abstract, and the 0.8 mg/L end is an assumption, so it stays a candidate. Shipped scenarios (5.5 mg/L) do not change. |
| A3 | No stocking-density (crowding) term | **Approve.** Crowding only shows in tanks at tens of kg/m3; small-unit losses go to UQ-023. |
| A4 | Mark UQ-021 and UQ-022 resolved; open UQ-023 (growth loss in small aquaponic units at 3-5 kg/m3: ammonia, nitrite, uneaten feed) | **Approve.** |

## B. Truths (10 candidates)

| # | Truth | Recommendation |
|---|---|---|
| B1 | FISH_0013 (incipient DO about 3 mg/L under 100 g, about 5.5 mg/L over 200 g), FISH_0014 (3.0 vs 5.6 mg/L: less intake and growth; big fish relatively less) | **Accept.** Tier 2, corroborated by each other and by Tsadik and Kutty. |
| B2 | FISH_0015 (Tsadik and Kutty 1987: -40% food eaten, FCR 1.45 to 6.75 at about 1.5 mg/L) | **Accept.** Full text read; old but corroborated in direction. |
| B3 | FISH_0017 (El-Cafsi 2013 density trial), FISH_0018 (Ani 2022 aquaponic density trial), FISH_0019 (Xie 2011: intake flat from 25 to 34 °C), FISH_0020 (Qiang 2014: 22 °C growth about half of 28 °C) | **Keep as candidates.** Corroborated but read from abstracts only. |
| B4 | FISH_0016 (night-only hypoxia: best growth), FISH_0021 (red tilapia hybrid maximum intake 2.59% at 28 °C), FISH_0022 (Likongwe: conversion worse at 24 °C on a fixed ration) | **Keep as candidates.** Single-source, indirect or conflicting. |
| B5 | GRADE certainty for the 10 as recorded | **Approve.** |

## C. Notes for Ajit

- Nothing here changes a price or a cost. It changes predicted fish growth only when a scenario's DO is below the threshold for its fish size.
- The biggest remaining fish gap is UQ-023: why small aquaponic systems lose fish growth at a few kg/m3. The next evidence needed is a tilapia growth response to ammonia and nitrite.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
