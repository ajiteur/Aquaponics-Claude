# Growing Methods Compared

Is there a newer, more efficient way to grow than aquaponics? Written by hand (2026-12-02) from the research report `data/sources/research_reports/markdown/Growing methods compared to aquaponics.md`. The truths linked here are candidates pending Ajit's review; the full list is in [[Concepts/Growing Methods Compared|Growing Methods Compared (concept)]]. This is an evidence review for model design, not a claim of profit, viability or safety.

## Short answer

No method wins on every count. Each one is better on one axis and worse on another, so the right move is to keep aquaponics as the direction and add the strongest alternatives as configurations the model can compare.

| Method | Better than coupled aquaponics on | Worse on | Verdict for the model |
|---|---|---|---|
| Hydroponics (same unit, no fish) | Yield on average, simpler, no fish-side cost | No fish revenue; buys fertiliser | **Add as the baseline** beside every aquaponics run |
| Decoupled aquaponics | Each loop at its own pH and nutrients; plant yield near hydroponics | More capex, space, skill | **Add as a second configuration** |
| Aeroponics | Water and biomass for some crops (arugula) | No gain for lettuce or strawberry; fragile | Not now |
| Vertical farm / plant factory | Water, land, CO2 per kg | Highest purchased energy per kg; big failures 2023-25 | Not now; maybe as a game option |
| Substrate (drip) | Strawberry yield (+144% vs water culture) | Not tested for basil or lettuce here | Later, for fruiting crops |
| Soil polyhouse (India) | Cheapest way in | More water and land | Sanity benchmark only |
| pH swing in one loop (CO2 down for plants, stripper up for fish) | Each zone at its own pH, no net acid, no fertiliser bought | Needs about 90% CO2 removal; nitrification slows in the plant zone; CO2 and heat cost | **Research candidate**, screen report-only |
| BSF larvae as fish feed | Feed cost (50-75% swap without growth loss in small trials) | Needs a local supply and price | **Add as a candidate feed swap** |

## What the evidence says

- **Aquaponics yields a bit less than hydroponics unless topped up.** A meta-analysis of 22 studies found aquaponic crop yields lower on average (about 17% by back-transform, wide range); supplementing nutrients closes the gap, and lettuce does relatively well ([[Truths/System Basics/GM_0001 A meta-analysis of 22 studies (50 effect sizes) found aquaponic crop|GM_0001]]).
- **The fish side usually loses money; the plants carry the profit** ([[Truths/Costs and Economics/UE_0010 SRAC 5006 (Engle 2015) summarises that in published studies the fish|UE_0010]], already accepted). Extension economics say hydroponic vegetables may be more profitable than aquaponics, and labour is about 46% of operating cost in the one commercial study ([[Truths/Costs and Economics/GM_0002 SRAC 5006 states that, considering only profitability, hydroponic|GM_0002]]). Only 31% of surveyed sellers were profitable in the prior year ([[Truths/Costs and Economics/GM_0003 In the Love et al. 2015 international survey of aquaponics|GM_0003]]). This matches the project's own scenario estimates in [[Learnings/Location Factors|Location Factors]].
- **Decoupling removes the one-pH compromise** at the cost of more equipment and skill ([[Truths/System Basics/GM_0004 Decoupled (double-recirculation) aquaponics runs a fish RAS and a|GM_0004]], [[Truths/System Basics/GM_0005 Extension guidance on decoupled aquaponics states that holding|GM_0005]]). It speaks directly to the open pH give-back question (UQ-019) and to warm-water lettuce.
- **Vertical farms trade sunlight for electricity.** 247 kWh of purchased power per kg of dry lettuce against 70 in a Dutch greenhouse ([[Truths/Energy and Climate/GM_0006 A climate-model comparison estimated purchased energy to produce 1 kg|GM_0006]]). Bowery, Plenty, Infarm and AeroFarms failed or restructured in 2023-2025 ([[Truths/Costs and Economics/GM_0007 Several large, venture-funded vertical farming companies failed or|GM_0007]]).
- **Aeroponics is crop-specific.** Best for arugula, not for lettuce ([[Truths/Plants and Light/GM_0008 In a 28-day greenhouse comparison of DWC, NFT, vertical tower and|GM_0008]]) or strawberry, where substrate won by 144% ([[Truths/Plants and Light/GM_0009 In a 129-day strawberry trial, a substrate (perlite per peat, drip)|GM_0009]]).
- **The pH swing (Ajit's idea) is sound chemistry but untested as a whole.** Stripping CO2 raises pH without using up alkalinity ([[Truths/pH and Alkalinity/GM_0012 Removing CO2 by stripping raises pH without changing alkalinity (no|GM_0012]]), so the acid is only borrowed. The catch is size: dropping 7.5 to 6.5 at 100 mg/L alkalinity takes about 56 g CO2 per m³, and getting back to 7.5 needs about 90% removal, while one degasser removes 40-78% and costs about 26 kJ of heat per g removed ([[Truths/Oxygen and Water Quality/GM_0011 RAS CO2 degassers are designed and operated at about 40-78% CO2|GM_0011]]). One pass leaves about 21 mg/L CO2 at the fish, above the 20 ppm extension limit ([[Truths/pH and Alkalinity/GM_0013 Texas A&M extension guidance states that plants prefer pH below 6.5,|GM_0013]]). The plants may gain a little from root-zone carbon ([[Truths/Plants and Light/GM_0014 Root-zone inorganic carbon raised hydroponic lettuce growth modestly|GM_0014]]). Nitrification would have to move to the fish side, because it slows at pH 6-6.5. The CO2 and pH numbers come from the project's own carbonate model (arithmetic, not evidence).
- **Insect feed is a cost lever, not a growing method.** BSF meal replaced 50-75% of tilapia feed or fishmeal without measurable growth loss in two small trials ([[Truths/Fish Growth and Feed/GM_0010 In tilapia feeding trials, replacing 25-75% of fishmeal protein with|GM_0010]]).

## What it changes

1. No change of direction: aquaponics stays.
2. Proposed next model step: a **no-fish hydroponic baseline** for the same unit, so each market shows whether the fish loop pays for itself. Needs a fertiliser price per market (missing).
3. Then **decoupled aquaponics** as a configuration (needs prices for the extra sump, pump and dosing).
4. **pH swing:** keep as a research candidate behind decoupling; first screen it report-only with the existing carbonate model.
5. **BSF meal** goes on the feed-swap list once a local price is found.

## Gaps

Fertiliser price per market; decoupled-system extra equipment and labour; BSF meal price per market; bioponics yields; a basil-specific aquaponics vs hydroponics result; Monsees et al. 2017 could not be read; for the pH swing, no aquaponics trial, no CO2 price and no shell dissolution rate at pH 6.5.

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Learnings/Swap Trade-offs|Swap Trade-offs]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared (concept)]]
- [[Project/Decisions Log|Decisions Log]]
