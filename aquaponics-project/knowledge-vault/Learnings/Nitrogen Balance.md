# Nitrogen Balance: Fish Feed Against Plant Uptake

Scenario estimate, not validated. Not fish safety. Built 2026-12-05 (approved for scenario use 2026-12-05, [[Project/Approvals/Approval Batch 041|Approval Batch 041]]).

## 1. Question

Ajit asked (2026-12-05): as the fish grow, they eat more and make more ammonia (TAN). Can the plants at their size use that nitrogen, or does ammonia build up? Is the new feeding plan better than the old 1 % default over a full year, with more fish and plant cycles?

## 2. Answer

- **The feeding plan is better.** Fish reach 500 g in 156 days, not 436 days. That is 2.3 fish cycles a year against 0.8. Feed per kg of fish gain falls from 1.85 to 1.63, because a fixed upkeep ration is spread over faster growth.
- **In the game's starter unit, the plants are short of nitrogen, not over-fed.** Its 2,000 L fish tank feeds 11.25 m² of raft at 11-34 g feed/m²/day on average. The UVI design band is 60-100. Nitrate stays below the crop's level all year, with both feeding rules.
- **Ammonia builds up only when the fish side is big enough for the plants and all fish are one batch.** Feed then swings from about 29 to 188 g/m²/day over one cycle. In the last weeks before harvest the load passes the raft's capacity (180 g/m²/day), and TAN rises to about 10 mg/L. At pH 7.5, free NH3 passes the fish profile's warning level (0.12 against 0.08 mg/L).
- **Staggering removes the peak.** Four tanks stocked a quarter cycle apart keep the feed at 62-100 g/m²/day, inside the UVI band. TAN stays at 2.5 mg/L or less, with the same fish and plant output.
- **Plant size matters little here.** The sourced "size-driven" uptake curve (small plants take little, big plants a lot) changes plant output and nitrate by about 1 %. The 6,000-9,000 L of water buffers the plant cycle of 26-28 days. The fish cycle of 156-436 days drives the swing.
- **Plants take 10-19 % of the TAN made.** This sits inside the published 9-17 % for tilapia aquaponics (NITR_0012). Most N leaves by denitrification and water exchange.

## 3. Results, basil (Karnataka prices)

Fish: tilapia 50 g to 500 g, 28 °C, pH 6.9, DO 5.5 mg/L. Tanks stocked to reach 20 kg/m³ at 500 g. Money counts only feed, fingerlings and sale value (Karnataka: basil ₹100-250/kg, bulk tilapia ₹60-154/kg). It leaves out fixed costs, power, labour, transport, land and packaging.

| Unit | Feeding | Layout | Fish kg/yr | Basil kg/yr | Feed g/m²/day | Max TAN mg/L | Feed + fingerlings ₹/kg fish | Sales minus feed and fingerlings ₹/yr |
|---|---|---|---:|---:|---|---:|---|---|
| Starter (2,000 L) | 1 % | one batch | 34 | 51 | 4-35 | 0.9 | 83-86 | 4,189-15,055 |
| Starter (2,000 L) | Plan | one batch | 94 | 122 | 12-80 | 2.0 | 74-77 | 10,612-38,093 |
| Starter (2,000 L) | Plan | staggered | 94 | 117 | 26-42 | 1.0 | 74-77 | 10,132-36,893 |
| Balanced (4,730 L) | 1 % | staggered | 79 | 90 | 24-42 | 1.0 | 83-86 | 6,977-28,206 |
| Balanced (4,730 L) | Plan | one batch | 223 | 230 | 29-188 | 9.8 | 74-77 | 19,170-75,243 |
| Balanced (4,730 L) | Plan | staggered | 222 | 222 | 62-100 | 2.5 | 74-77 | 18,402-73,173 |

"Balanced" resizes the fish tank so the plan's mean feed meets 80 g/m²/day (middle of the UVI band). Lettuce shows the same pattern: the plan with staggered tanks gives 224 kg fish and 592 kg lettuce a year in the balanced unit. Full output: `python scripts/nitrogen_balance_year.py runs/nitrogen_balance_year.json`.

## 4. Problems and countermeasures

| Problem | Short (today) | Medium (1-4 weeks) | Long (next build) |
|---|---|---|---|
| Too few fish for the plant area (nitrate short) | Feed the plan ration, not a fixed low % | Add tank volume or aeration, then stock more fish | Size plant area = mean daily feed / 60-100 g per m² |
| One batch: TAN peaks before harvest | Cut the ration on high-TAN days; test TAN daily near harvest | Harvest part of the batch early | Stagger 3-4 tanks, harvest in turn (UVI, FFP_0008) |
| Free NH3 above the warning level (pH 7.5 runs) | Half ration or skip a meal | Hold pH lower in the fish range | Stagger tanks or add biofilter surface |

Both new cards are in the game's problem guide (`data/game/problem_guide_v0.json`).

## 5. Model limits

- pH, DO and water temperature are held at the scenario values. The pH and oxygen budgets have their own models.
- The residual N loss is calibrated at UVI (520 L water per m²). In the balanced unit (776 L/m²), the water exchange removes more N, so nitrate stays at 27-34 mg/L, below the basil level of 42 mg/L.
- No fish mortality. Fish are restocked on the harvest day, with no purge or fallow days.
- The size-driven uptake shape is low confidence: basil k = 2 (NBAL_0001), lettuce k = 3 (NBAL_0002, NBAL_0003), both from hydroponic or field crops.
- No sourced TAN or nitrite limit for the peak days. The free-ammonia check uses the fish profile's NH3 warning level.

## Related Notes

- [[Learnings/Fish Feeding Schedule|Fish Feeding Schedule]]
- [[Learnings/Fish Life Stages|Fish Life Stages]]
- [[Learnings/Nitrification Model Findings|Nitrification Model Findings]]
- [[Concepts/Plant Nitrogen Uptake|Plant Nitrogen Uptake]]
