# Seedling Nursery Guide

How long seedlings stay in the nursery, and how to check that they are ready to transplant. Values are candidates in [[Project/Approvals/Approval Batch 038|Approval Batch 038]]. The truths are in [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]].

## Time from sowing to transplant

| Crop | Days | Why this range |
|---|---|---|
| Basil | 14-21 | Doty 2020 tested 14, 21 and 28 days; 28 gave less yield. Johnny's: 2-3 weeks. |
| Lettuce | 11-21 | 11 days under full seedling light (Cornell); about 22 days at half light. Most guides say 14-21. |
| Coriander | 11-19 | Three hydroponic trials: 11, 14 and 19 days. |

Seedling light sets where you land in the range. Less light means more days.

## How to check that a seedling is ready

Do these checks on a sample of plugs before you transplant:

1. Count the days since sowing. The count must be inside the range above.
2. Count the true leaves (not the first seed leaves). Lettuce: 2-4. Basil: 2-5.
3. Look at the plug sides and bottom. White roots must show.
4. Lift one plug. It must come out of its cell with the root ball intact.

Limits:

- No source gives a transplant height for these crops. Do not use height as a check.
- Coriander has no sourced true-leaf count. Use the plug age and the roots only.
- Do not keep plugs past the range. Alabama Extension warns against overgrown seedlings in cubes, and Doty 2020 found lower basil yield from later transplant.

## Nursery size

- The nursery overlaps the bed cycle. Sow the next tray so it is ready on harvest day. The bed then loses no days, and yield per year does not change.
- Tray area (scenario estimate, not validated, aisles not counted): `src/nursery.py` gives it per build. For a 100 m² Karnataka raft unit, mid case: basil about 0.2 m² staggered or 1.1 m² if all beds are replanted at once; lettuce about 0.9 or 2.2 m²; coriander about 3.2 or 5.4 m².
- Cross-check: Alabama Extension says the nursery holds about 50 % of the transplants of the grow-out area. The lettuce model gives 42 % (16 of 26 days).

## Growing conditions (candidates, Batch 039)

Targets from hydroponic and greenhouse propagation guides and trials. They are not tested optimums for aquaponics. Model: `data/knowledge/models/nursery_condition_models.json`. The farm game nursery shows them and checks the site air against the germination range.

| Condition | Lettuce | Basil | Coriander |
|---|---|---|---|
| Germination temperature | 13-24 °C; about 20 °C stable is best (NUR_0006, NUR_0005, NCD_0002, NCD_0003) | 18-25 °C (NUR_0001, NUR_0006) | 18-21 °C (NCD_0006, NUR_0001) |
| Germination humidity | 88-95 % RH under a cover; remove the cover at germination, about day 2 (NUR_0005, NCD_0002, NCD_0003) | about 95 % RH (NCD_0002, general) | 60-80 % RH in a plant factory (NCD_0005) |
| Seedling air, day / night | 24 / 16-19 °C (NUR_0004, NCD_0001) | 23-24 / 16-18 °C (NCD_0004, NCD_0007, NCD_0001) | 20-25 / 22 °C (NCD_0005, NCD_0007) |
| Light | DLI 12-22, at least 14 h; at half of DLI 22 seedlings take about twice as long (NCD_0001, NUR_0004) | DLI 12-35, 16 h; more seedling light gave up to 80 % more yield (NCD_0001, NCD_0004) | DLI about 8.6-10; days of 12 h or less delay flowering (NCD_0005, NCD_0007) |
| Media | 1-inch rockwool, oasis, coco or peat plugs (NUR_0004, NUR_0005) | plug trays; bigger cells gave bigger plants (NUR_0007) | sponge cubes, or sow direct: the tap root transplants badly (NCD_0005, NCD_0006) |
| Watering and feed | plain water to emergence, then about half of the production feed (NCD_0001, NCD_0002) | same | nutrients from day 10, EC 0.6 (NCD_0005) |
| pH | 5.6-6.2 (NCD_0001, NCD_0003) | 5.8-6.2 (NCD_0001, NCD_0004) | 6.0 (NCD_0005) |

Limits:

- Seedling EC for lettuce and basil is a gap: the sources give only the production EC and "about half".
- Damping-off risk rises with wet media, misting, media below 20 °C before germination and above 25 °C after emergence (NCD_0008). Keep the media at 22-24 °C with bottom heat.
- Problems and countermeasures: [[Learnings/Setup and Operation Problems|Setup and Operation Problems]].

## Related Notes

- [[Project/Approvals/Approval Batch 038|Approval Batch 038]]
- [[Learnings/Simulation Findings Log|Simulation Findings Log]]
- [[Project/Approvals/Approval Batch 039|Approval Batch 039]]
