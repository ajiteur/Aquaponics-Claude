# Decoupled Loop Check

Does it pay to split the fish and the plants into two water loops? The same 100 m² basil raft unit, costed three ways: coupled aquaponics (one loop), decoupled aquaponics (two loops) and no fish (bought nutrients). Written by hand on 2026-12-03 from `run.bat decoupled_basil_karnataka` and `decoupled_basil_nl` (`scripts/decoupled_loop_check.py`). Ajit chose this step on 2026-12-03 (plan option 1). Every number here is a **scenario estimate, not validated**.

**Not counted** in any unit: **transport**, **labour** (all units use the same owner-operated regime; a decoupled unit needs more management and skill, GM_0005), **land**, **packaging**, marketing, permits, insurance and financing. Sale prices are used as given.

## The short answer

- **Karnataka: decoupling lowers the cost of basil from ₹158 to ₹139/kg** (mid case; ₹96-188 low to high case). The gain comes only from the higher plant yield in the plant loop. At equal yield, decoupling costs **₹10/kg more** than coupled.
- **The fish loop pays sooner in a decoupled unit.** Against the no-fish unit, tilapia must sell for **₹109/kg or more** (mid; ₹98-133), at any basil price. In the coupled unit the line is ₹124-167/kg. The decoupled unit grows as much basil as the no-fish unit, so the fish only have to pay for their own loop.
- **The no-fish unit is still cheapest per kg of basil** (₹73/kg mid). Decoupling does not change that; it only makes the fish loop cheaper to keep.
- **Netherlands:** €36.09 → €30.04/kg of basil (mid); +€0.26 at equal yield. Tilapia must sell for about **€9.4/kg** (mid) to beat the no-fish unit, against €10.2-10.5 coupled. Heating still dominates.

## How the decoupled unit is built

The build is the coupled build with `"system_type": "decoupled"`. The model is location-agnostic: it changes no market value.

| What | How | Evidence |
|---|---|---|
| Fish loop | Same fish, feed, tank, settling tank and blower as coupled | Kloas 2015 (GM_0004): tilapia productivity similar to a single RAS |
| Fish-loop biofilter | Always sized (MBBR loading on the feed), because the raft no longer nitrifies the fish water | Existing rule `mbbr_loading_kg_feed_per_m3_day`; design choice |
| Plant loop pump | A second pump at the same flow as the fish loop | Design choice, rule `decoupled_plant_loop_flow_share` = 1.0; likely an upper bound |
| Plant yield | Coupled yield × 1.21 (1.07-1.54), the hydroponic ratio | GM_0001 (accepted); [[Truths/System Basics/DEC_0001 In decoupled aquaponics (Nile tilapia RAS fed 37% crude protein feed,|DEC_0001]]: same yield as hydroponics |
| Top-up salts | No-fish salts × (1 − 0.628) | [[Truths/System Basics/DEC_0001 In decoupled aquaponics (Nile tilapia RAS fed 37% crude protein feed,|DEC_0001]] (Monsees 2019, Tier 1, one trial); rule `decoupled_fertiliser_saving_fraction`, candidate |
| pH | Fish loop: base per kg feed, as coupled. Plant loop: acid not priced | Monsees 2019 ran the fish loop near pH 7.2 and the plant loop at 5.8 |
| Upside not used | Complemented fish water grew lettuce 39% faster than hydroponics | [[Truths/System Basics/DEC_0002 In two lettuce (var. Sucrine) trials, a complemented aquaponic|DEC_0002]] (one small trial; Monsees found equal yield) |

## Karnataka, the three units

Low-cost / mid / high-cost case, ₹, prices as listed.

| Unit | Cost per kg basil | Basil kg/yr | Tilapia kg/yr | Salt N kg/yr |
|---|---|---|---|---|
| Coupled | 133.54 / 157.69 / 187.48 | 2,500 / 2,420 / 2,340 | 1,947 / 1,770 / 1,622 | none |
| Decoupled | 96.44 / 138.54 / 187.93 | 3,850 / 2,928 / 2,504 | 1,947 / 1,770 / 1,622 | 5.1 / 7.6 / 12.7 |
| No fish | 46.99 / 72.63 / 101.88 | 3,850 / 2,928 / 2,504 | none | 13.7 / 20.3 / 34.3 |

What decoupling adds per year (mid): plant-loop pump electricity ₹15,684, pump ₹2,680, top-up salts about ₹4,100, plumbing share ₹718, biofilter media ₹607, make-up water ₹290.

Sensitivity (mid, ₹/kg basil, decoupled minus coupled): equal yield +9.66; yield ratio 1.07 −1.20; yield ratio 1.54 −48.53; no fertiliser saving −16.78; rule saving −19.14.

## Leans and gaps

- **Not priced:** plant-loop sump, one-way valve, nutrient and acid dosing kit, micronutrients, plant-loop acid, India ammonium nitrate. These make decoupling dearer than shown.
- **Plant-loop pump at full fish-loop flow** is likely an upper bound. It makes decoupling look dearer than it may be.
- **Fish-loop pH base:** the plant loop's nitrate uptake no longer gives alkalinity back to the fish loop. The base need moves toward the high (nitrification-only) end of the UQ-019 range. The model keeps the same range; this lean makes decoupling dearer.
- **Fertiliser saving** is one lettuce trial at its own fish-to-plant ratio. Here the fish feed is about 80 g/m²/day, so fish water may supply more N than the plants need; P, K and iron are the usual shortfalls.
- **Water:** Monsees fed the plant loop only with fish water, and Kloas recovered transpired water. Neither saving is modelled.

## Daily check

The daily simulation runs the decoupled unit since 2026-12-03 (`run.bat decoupled_daily_basil`). It confirms the cost (₹137-140/kg with the daily fish-water N share) and closes the fish-loop alkalinity lean above. See the [[Learnings/Simulation Findings Log|Simulation Findings Log]] entry "Decoupled loop run day by day".

## Related Notes

- [[Learnings/Fish Loop Check|Fish Loop Check]]
- [[Learnings/Growing Methods Compared|Growing Methods Compared]]
- [[Project/Approvals/Approval Batch 023|Approval Batch 023]]
