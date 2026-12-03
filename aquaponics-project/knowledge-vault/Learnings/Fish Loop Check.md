# Fish Loop Check

Do the fish earn their keep? The same 100 m² basil raft unit, costed twice: once as aquaponics (tilapia feed the plants) and once with no fish, buying the plant's nutrients as fertiliser salts. Written by hand on 2026-12-03 from `run.bat fish_loop_basil_karnataka` and `fish_loop_basil_nl` (`scripts/fish_loop_check.py`). Ajit chose this step in [[Project/Approvals/Approval Batch 018|Approval Batch 018]] (B). Every number here is a **scenario estimate, not validated**.

**Not counted** in either unit: **transport**, **labour** (both units use the same owner-operated regime, about 831 h a year; fish feeding and husbandry hours are not split out), **land**, **packaging**, marketing, permits, insurance and financing. Sale prices are used as given. "Pays" means the aquaponic unit's margin at the farm gate is at least the no-fish unit's, for the same grow area and the same basil price.

## The short answer

- **Karnataka: the fish loop pays only if tilapia sells for about ₹124/kg or more** (mid case, basil at ₹100), or **₹167/kg** with basil at ₹250, because the no-fish unit grows more basil to sell. The candidate tilapia listings run ₹100-250/kg, so the answer sits inside the price range we know: the fish loop wins only in the upper half of it. With equal yields (no hydroponic yield bonus) the line is **₹97/kg**.
- **The no-fish unit covers its counted cost at ₹73/kg of basil** (mid; ₹47-102 low to high case), against ₹158 for the aquaponic unit before fish sales. Feed (₹56/kg basil), fingerlings, pH base and the fish blower share all go; nutrient salts add about ₹4/kg.
- **Netherlands: the fish loop needs tilapia at about €10.2-10.5/kg** (mid) to pay; €12.5 in the high-cost case. No Dutch farm-gate tilapia price is known (UQ-024). Heating dominates both units, so the no-fish unit still costs €19/kg of basil against a €7-9 price.

## How the no-fish unit is built

The build is the aquaponic build with `"system_type": "hydroponic_no_fish"`. It keeps the grow unit, structure, site (cooling, light), location prices and labour regime. It changes:

| What | How | Evidence |
|---|---|---|
| Fish, feed, fingerlings, fish tank, settling tank, biofilter | Dropped | Design choice (catalog rule `fish_only_categories`) |
| Basil yield | Aquaponic yield × 1.21 (range 1.07-1.54) | GM_0001 meta-analysis (accepted truth); ratio is our arithmetic, candidate, Batch 022 |
| Air | Raft air only (the aquaponic raft share) | Existing rule `raft_air_share_of_fish_air` (candidate) |
| Nutrients | Harvest × N in fresh basil (3.6-6.8 g/kg) ÷ N use efficiency (0.5-1.0) × 9.25 kg salts per kg N | Basil canon N model; [[Truths/Nitrogen Cycle/HYN_0001 In small recirculating deep-water-culture basil systems fed a|HYN_0001]]; [[Truths/Nitrogen Cycle/HYN_0002 Penn State Extension gives a Modified Sonneveld nutrient solution for|HYN_0002]]; [[Truths/Costs and Economics/HYN_0003 Penn State Extension's worked example for that herb solution uses|HYN_0003]] |
| Salt prices | India: calcium nitrate ₹30-58, potassium nitrate ₹50-105, MKP ₹65-174, magnesium sulphate ₹12-48 per kg. Netherlands: calcium nitrate €1.24/kg incl. BTW (€1.02 excl.) | Tier 3 listings, candidates, Batch 022 |
| pH base dosing, oxygen balance | Not run (they follow the fish feed) | |

## Break-even tilapia price

Above this price the fish loop pays. Low-cost / mid / high-cost case. The three tax views give the same Karnataka figures because none of the Karnataka prices records whether GST is in it (16-18 prices used as listed); in the Netherlands the without-VAT view is about €0.2-0.4 lower.

Karnataka, ₹/kg tilapia:

| Basil price | As listed | With GST | Without GST |
|---|---|---|---|
| ₹100 | 148 / 124 / 123 | same | same |
| ₹250 | 252 / 167 / 138 | same | same |
| At the no-fish cost per kg | 111 / 116 / 124 | same | same |

Netherlands, €/kg tilapia:

| Basil price | As listed | With VAT | Without VAT |
|---|---|---|---|
| €7 | 10.0 / 10.2 / 12.5 | 10.0 / 10.2 / 12.5 | 9.8 / 10.0 / 12.1 |
| €9 | 10.9 / 10.5 / 12.5 | 10.9 / 10.5 / 12.5 | 10.7 / 10.3 / 12.2 |

Yearly gap, aquaponic minus no fish (mid case; + means the fish loop pays):

| Tilapia ₹/kg | Basil ₹100 | Basil ₹250 |
|---|---|---|
| 0 | −₹2,19,755 | −₹2,95,985 |
| 100 | −₹42,785 | −₹1,19,015 |
| 150 | +₹45,700 | −₹30,530 |
| 200 | +₹1,34,185 | +₹57,955 |
| 250 | +₹2,22,670 | +₹1,46,440 |

| Tilapia €/kg | Basil €7 | Basil €9 |
|---|---|---|
| 0 | −€18,078 | −€18,604 |
| 8 | −€3,920 | −€4,446 |
| 10 | −€381 | −€907 |
| 12 | +€3,159 | +€2,633 |

## How much the yield ratio matters (mid case)

| Yield ratio | No-fish cost/kg basil | Break-even tilapia, Karnataka (basil ₹100 / ₹250) | Netherlands (basil €7 / €9) |
|---|---|---|---|
| 1.00 (same yield) | ₹87.09 / €23.12 | ₹97 / ₹97 | €9.2 / €9.2 |
| 1.07 (CI end) | ₹81.64 / €21.61 | ₹106 / ₹120 | €9.5 / €9.6 |
| 1.21 (meta-analysis point) | ₹72.63 / €19.11 | ₹124 / ₹167 | €10.2 / €10.5 |
| 1.54 (CI end) | ₹57.87 / €15.02 | ₹168 / ₹278 | €11.8 / €12.6 |

The ratio is the biggest unknown here. The meta-analysis mostly covers small coupled systems and lettuce, and supplementing the aquaponic water closes much of the gap; UVI's basil yield already comes from a well-run commercial unit.

## What leans which way

- **The India blower and pump stay the same size** in the no-fish unit: the catalog has one India blower (14,158 L/min, far above either unit's need) and no sourced hydroponic flow rate. A smaller blower or pump would make the no-fish unit cheaper, so the real break-even tilapia price is **higher** than shown. In the Netherlands the small air pumps scale with air flow.
- **Labour:** fish feeding, grading and harvest hours are not counted. Counting them would also push the break-even fish price **higher**.
- **Not priced in the no-fish unit:** micronutrients, acid to hold pH (bought-nutrient solutions drift up), ammonium nitrate (3% of the salts), and in the Netherlands potassium nitrate, MKP and magnesium sulphate (trade suppliers show prices only after login). These push the break-even **lower**, but only a little: in the Netherlands the missing salts are about 64 kg a year, so they would have to cost over €27/kg to move the break-even by €1/kg of fish.
- **Selling 1.6-1.9 t of tilapia a year needs a buyer.** No transport, grading or loss is counted, and the farm-gate price is UQ-024.

## Next

- A Karnataka (or any) farm-gate tilapia price settles the answer; it is the one number that decides it.
- A smaller India blower in the catalog, a hydroponic flow rule, and Dutch prices for the other three salts would tighten the no-fish side.
- Decoupled aquaponics (fish and plants on separate loops) is the next configuration Ajit chose (Batch 018 B).

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Learnings/Growing Methods Compared|Growing Methods Compared]]
- [[Learnings/Cost Levers|Cost Levers]]
- [[Learnings/Simulation Findings Log|Simulation Findings Log]]
- [[Project/Approvals/Approval Batch 022|Approval Batch 022]]
