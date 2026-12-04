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

## Related Notes

- [[Project/Approvals/Approval Batch 038|Approval Batch 038]]
- [[Learnings/Simulation Findings Log|Simulation Findings Log]]
