# Sensitivity Ranking: Which Values Move Cost and Fish Cycles Most

Scenario estimate, not validated. Not fish safety. Built 2026-12-05 (plan B approved by Ajit, 2026-12-05). Counted cost of production only: transport, own labour, land, packaging, logistics and financing are not included.

## 1. Question

Ajit approved (2026-12-05) step 1 of the next phase: run every open value through the year run and the cost view. Rank the values by how much they change cost per kg and fish cycles per year. Firm up only the values at the top.

## 2. Answer

- **Two farm choices move the result most, not unknown facts.** They are the fish density limit (10-20 kg/m³) and how much of the SRAC 282 size-table ration the farm feeds (low to high end of each band).
  - Density 10 instead of 20 kg/m³ halves the fish in the same tank. The plants get half the nitrogen, and cost per kg plant doubles (Karnataka basil ₹147 → ₹300). The base case already uses 20, so this swing is all downside.
  - Ration at the low end of the band instead of the high end: 1.5 instead of 3.2 fish cycles a year, and basil cost ₹216 instead of ₹113 per kg.
- **The largest open fact is lettuce yield.** Its sourced range is 23.6-71.2 kg/m²/yr (conflicting sources). It swings lettuce cost per kg by 134 %.
- **The feed design ratio (60-100 g/m²/day) still swings cost by 21-30 %.** The 2026-11-30 check found the same.
- **The open biology values move cost by less than 5 %.** These are tilapia upkeep feed, marginal FCR, plant dry matter and tissue N. They matter more for fish cycles (upkeep: 4 %).
- **Stocking size (50-79 g) is the second fish-cycle lever:** 2.3 to 2.7 cycles a year (15 %), and 5-6 % on cost.
- **Prices at the top:** NL fingerling price (9-10 %), fish feed price (5 %), Karnataka KOH price (5 %), electricity tariff (4 %), gas (4-5 %).
- **Hidden uncertainty:** market size 500 g has no range. 10 % larger fish cut cycles by 3-4 % and raise cost by 2.5-5.6 %.

## 3. Top 10 by swing in cost per kg plant (largest over the four cases)

Each value is moved across its own sourced range, one at a time. Swing = |cost at high - cost at low| / base cost.

| # | Value | Range | Swing | Set | Case | Reliability |
|---:|---|---|---:|---|---|---|
| 1 | Lettuce yield (kg/m²/yr) | 23.6-71.2 | 134 % | cost view | lettuce, Karnataka | Tier 1, low, conflicting |
| 2 | Tilapia density limit, small-scale aquaponics (kg/m³) | 10-20 | 102 % | year run | lettuce, Karnataka | Tier 1, medium |
| 3 | Plan ration within the SRAC 282 size band | low-high end | 74 % | year run | basil, Karnataka | Tier 1, high |
| 4 | Lettuce feed design ratio (g/m²/day) | 60-100 | 30 % | cost view | lettuce, Karnataka | design rule |
| 5 | Basil feed design ratio (g/m²/day) | 60-100 | 30 % | cost view | basil, Karnataka | design rule |
| 6 | Fingerling price each (EUR) | 0.5-1.5 | 10 % | cost view | lettuce, NL | single source |
| 7 | Basil yield (kg/m²/yr) | 23.4-25 | 7 % | cost view | basil, Karnataka | |
| 8 | Tilapia stocking size (g) | 50-79 | 6 % | year run | lettuce, NL | Tier 1, medium |
| 9 | Fish feed price (EUR/kg) | 2.92-3.67 | 6 % | cost view | lettuce, NL | single source |
| 10 | KOH price for pH base (₹/kg) | 70-99 | 5 % | cost view | lettuce, Karnataka | |

## 4. Top values by swing in fish cycles per year

Base: 2.34-2.35 tilapia cycles a year per tank (50 g to 500 g, 28 °C, feeding plan).

| # | Value | Range | Swing | Cycles at low .. high |
|---:|---|---|---:|---|
| 1 | Plan ration within the SRAC 282 size band | low-high end | 70 % | 1.51 .. 3.15 |
| 2 | Tilapia stocking size (g) | 50-79 | 15 % | 2.35 .. 2.70 |
| 3 | Tilapia upkeep feed (g/kg^0.8/day) | 1.1-1.7 | 4 % | 2.40 .. 2.31 |
| 4 | Tilapia marginal FCR | 1.49-1.50 | 2 % | 2.39 .. 2.35 |

Only four year-run values have a sourced range that moves fish cycles. Feed and fingerlings per kg fish move by 6 % or less (Karnataka ₹71-79/kg fish).

## 5. Base cases

| Case | Cost per kg plant | Fish cycles/yr | Feed + fingerlings per kg fish | Plants kg/m²/yr (year run) |
|---|---:|---:|---:|---:|
| Basil, Karnataka | ₹147 | 2.34 | ₹77 | 19.2 |
| Lettuce, Karnataka | ₹75 | 2.35 | ₹77 | 51.2 |
| Basil, Netherlands | €36.0 | 2.34 | €7.0 | 19.2 |
| Lettuce, Netherlands | €8.3 | 2.35 | €7.0 | 51.2 |

## 6. How it works

- Tool: `scripts/sensitivity_year.py`, run file `runs/sensitivity_year.json`. Run it with `run.bat sensitivity_year`. Output: `sensitivity_year.json` and `sensitivity_year_top.csv` in `data/simulation/results/local_runs/sensitivity_year/`.
- Cost-view values (prices, tariffs, design rules, sizing, part prices) are found automatically by `scripts/cost_sensitivity.py`.
- Year-run values are listed in the run file, each with a path to the value and to its sourced range in canon. The tool changes them in memory only. With no change, it gives the same result as the year run and the configurator (`tests/test_sensitivity_year.py`).
- A year-run value reaches cost per kg through two ratios: plant kg/m²/yr and feed per kg fish gain (changed / base). The tool applies them to the configurator's plant yield and fish FCR.
- The year-run unit is the Batch 041 balanced raft unit: feeding plan, 4 staggered tanks and beds, tank size held fixed.
- A value with no range gets a 10 % probe. It is listed apart, not ranked.

## 7. Limits

- One at a time: interactions are ignored. A swing is not a probability range.
- Water is held at 28 °C, with the scenario pH and DO, in both markets. Cool-water growth is not swept here.
- Fish deaths are in the year run since 2026-12-05 (mid case, [[Learnings/Fish Deaths|Fish Deaths]]; base cases above include them). Grow-out deaths (0.010-0.059 % a day) are second in feed + fingerlings per kg fish (5.6 %) and move cost per kg plant by less than 5 %.
- Plant growth follows the nitrate score in a straight line, so a nitrogen-short unit loses yield in proportion.
- Most year-run values have no recorded range: market size, water exchange, raft capacity, upkeep temperature scaling, TAN per g feed (a scenario placeholder).

## 8. What to firm up first

1. Lettuce yield in a raft, for the target climate (conflicting 23.6-71.2).
2. The density a farm runs and the ration it feeds: ask real farms (records checklist, [[Learnings/Fish Farm Practice|Fish Farm Practice]]).
3. Fingerling and feed prices in the Netherlands (quotes).
4. Tilapia market size and stocking size per sales channel.

Related: [[Learnings/Nitrogen Balance|Nitrogen Balance]], [[Learnings/Simulation Findings Log|Simulation Findings Log]], [[Project/Status and Roadmap|Status and Roadmap]].
