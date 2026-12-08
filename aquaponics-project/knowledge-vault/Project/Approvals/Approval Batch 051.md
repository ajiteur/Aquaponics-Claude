# Approval Batch 051

Status: approved as recommended by Ajit on 2026-12-08 (16:56 Europe/Amsterdam, "Approve as recommended"), with Batches 051-055 in one reply; see [[Project/Approvals/Approval Batches 051 to 055 (one reply)|Approval Batches 051 to 055 (one reply)]]. Opened 2026-12-07 in the thread "Model biofilter start-up weeks". Question 15 of the [[Project/Persona Question Review 2026-12-06|Persona Question Review 2026-12-06]]: what happens in the first weeks before the biofilter is ready, and how many fish can go in on day 1. Ajit approved plan B (research plus a start-up model) on 2026-12-07. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/biofilter_startup_facts.json`. Model: `data/knowledge/models/biofilter_startup_models.json`, `src/biofilter_startup.py`. Run: `runs/biofilter_startup.json`. Answer note: [[Learnings/Biofilter Start-up|Biofilter Start-up]].

## A. Truths (14 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | BFS_0001: FAO TP 589 via a grower guide: 3-5 weeks normal, up to 2 months cool; 25-40 days; AOB 5-7 days, nitrite after another 5-7 | Tier 3 (Tier 1 through a reproduction), medium, corroborated | **Keep as candidate** until read in the FAO PDF (Batch 048 rule) |
| A2 | BFS_0002: SRAC 4502: dose 3-5 mg/L; alkalinity 150 (200-250 for Nitrobacter); pH 6.8-7.2; seed with media | Tier 1, high, corroborated | **Accept** |
| A3 | BFS_0003: Tyson and Simonne 2014: 3-4 weeks; 3-5 ppm dose; add fish when ammonia and nitrite near zero | Tier 1, medium, corroborated | **Accept** |
| A4 | BFS_0004: Colorado Aquaponics: 10 + 10 days, 20-30 days; fish-in at 20 % density | Tier 3, low, corroborated | **Keep as candidate** |
| A5 | BFS_0005: Carmignani and Bennett 1977: seeded 10.7 days vs 22.2 days | Tier 1, medium, corroborated (abstract only) | **Accept** |
| A6 | BFS_0006: Oklahoma State: nitrate after 25 days; 2-6 weeks with fish; ammonia not above 4 ppm; test daily for 15 days | Tier 1, medium, corroborated | **Accept** |
| A7 | BFS_0007: Van Hulle et al. 2007: Arrhenius 0.085-0.1 per °C for ammonia oxidisers | Tier 1, medium, single source | **Keep as candidate** (single source, wastewater reactor) |
| A8 | BFS_0008: Petersen et al. 2002: ASM1 autotroph growth 0.3/d, decay 0.05/d at 10 °C | Tier 1, medium, single source | **Keep as candidate** |
| A9 | BFS_0009: Nowka et al. 2015: Nitrospira Km 9-27 µM; generation 13-43 h | Tier 1, high, single source | **Keep as candidate** (single source) |
| A10 | BFS_0010: FAO TP 589 via a grower guide: fish-in at most about 1 kg/m³, fed very lightly; water change above 1 mg/L | Tier 3 (Tier 1 through a reproduction), medium, corroborated | **Keep as candidate** until read in the FAO PDF |
| A11 | BFS_0011: Liu and Capdeville 1994: free ammonia above 0.1 mg N/L inhibits Nitrobacter in a biofilm | Tier 1, medium, corroborated | **Accept** |
| A12 | BFS_0012: Bischoff et al. 2015: marine RAS at 15 °C, 10 weeks; seeded media immediate; bottled product slow | Tier 2, medium, corroborated | **Accept** (context split: marine, cool) |
| A13 | BFS_0013: Kuhn and Drahos 2011: 4-8 weeks; product helps (maker co-author) | Tier 2, low, conflicting | **Keep as candidate** |
| A14 | BFS_0014: Scagnelli et al. 2023 via Wikipedia: quick-start products no better than none over 14 days | Tier 3, low, conflicting | **Keep as candidate** |

## B. Model and content (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Model `biofilter_startup_v0`: two bacteria groups grow on what they oxidise; nitrite pool; seven start methods; separate run, the daily engine is unchanged | **Approve for scenario use** |
| B2 | Four start-up problem cards (area `biofilter_startup`) and the sharper long fix on "Fish stocked before the biofilter is ready" | **Approve as game and guide content** |

## C. Model choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Growth rates | fitted to guide cycling times, fast 21 / mid 28 / slow 42 days at 28 °C / pure-culture rates | **Fitted, three cases.** Pure-culture rates give start-up in days, not weeks |
| C2 | TAN action level for test-and-act | 4 mg/L (FAO, OSU) / 1 mg/L (FAO via a grower guide) | **4 mg/L**, because the mature starter unit already runs near 1.5 mg/L TAN in this model |
| C3 | Free ammonia slow-down of the nitrite group | flag only / a guessed slow-down | **Flag only**; the size is not sourced |
| C4 | Plants as an N sink in the first weeks | none / count seedling uptake | **None** (TAN and nitrite on the high side) |
| C5 | Game start-up (nitrite and a start-method choice in the farm game) | later PR / not at all | **Later PR**, after this batch |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Biofilter Start-up|Biofilter Start-up]]
