# Planting Schedule

How many plants to grow, on how much grow bed, and when to sow, transplant and harvest, so the plants match the fish. **Scenario estimate, not validated.** Candidate model `planting_schedule_v0` ([[Project/Approvals/Approval Batch 045|Approval Batch 045]]). Asked by Ajit on 2026-12-06: "If we know how many fishes we can grow and at what intervals, can we also figure out what should be the plantation cycles as well to match?" He added: keep nursery lead times in mind, and list common nursery problems with countermeasures.

Run it: `run.bat planting_schedule` (file `runs/planting_schedule.json`). Code: `src/planting_schedule.py`, `scripts/planting_schedule.py`. Rules: `data/knowledge/models/planting_schedule_models.json`. Crop values come from `data/catalog/species_sizing_v0.json`, so a new crop needs only its catalog entry.

## How the match works

1. **Fish side.** The game starter unit: feeding plan, 4,700 L fish tank in 4 staggered tanks of 47 tilapia ([[Learnings/Nitrogen Balance|Nitrogen Balance]], Batch 041). The year run gives the daily feed.
2. **Area (method A).** Grow-bed area = mean daily feed / the UVI feed ratio band (60-100 g feed per m² per day).
3. **Planting groups.** Plant every 7 days (UVI weekly staggered planting, LET_0006). Groups = crop cycle / 7, rounded up. One group is harvested each week.
4. **Nursery lead time.** Sow each group one nursery period before its planting day. Seedlings in the nursery at once give the tray area.
5. **Nitrogen check (method B).** The year-long nitrogen balance at each area. The raft is also the biofilter, so too small an area lets ammonia build up, and too large an area draws nitrate down. Method B gives the area window between those two limits.

Staggered fish keep the feed level: the feed swings 686-1,088 g a day, which stays inside 63-100 g/m²/day at the middle area. So a fixed grow-bed area with weekly planting matches the fish. Planting dates do not need to follow the fish harvest days.

## Result: starter unit, water held at 27-29 °C

Both test markets hold the water at the tilapia optimum, so Karnataka and the Netherlands give the same schedule. Location changes the cost and the climate control, not the fish and plant rhythm.

Fish: 4 tanks x 47 fish, one tank harvested and restocked every 39 days, about 212 kg a year, mean feed 867 g a day.

| Crop | Grow bed (m²) | Groups | Plants per group | Harvest | Sow | Nursery days before planting | Seedlings in nursery at once | Tray area (m²) |
|---|---|---|---|---|---|---|---|---|
| Basil | 8.7-14.5 (mid 10.8) | 4 | 22 | a group cut every 7 d | one group every 28 d (4 cuts per planting) | 14-21 | 22 | 0.02-0.09 |
| Lettuce | 8.7-14.5 (mid 10.8) | 3-5 (cycle 21-31 d) | 108-65 (sow 135-82 with 25 % spare) | a group every 7 d | every 7 d | 11-21 | 246-270 | 0.13-0.30 |
| Coriander | 8.7-14.5 (mid 10.8) | 3-4 (cycle 16-25 d) | 175-131 plug cells | a group every 7 d | every 7 d | 11-19 | 350-393 | 0.39-0.44 |

- The starter unit's 11.25 m² raft sits inside the method A range for all three crops.
- **Mixes** share the same area: basil and lettuce 50/50 is 5.4 m² each (44 basil, 164 lettuce); three crops equal is 3.6 m² each.
- **Nursery size:** with weekly sowing, lettuce and coriander hold 67-83 % of the bed plants in the nursery at once. Alabama Extension plans for 50 % (NUR_0002). The difference comes from a nursery period close to the crop cycle.
- **Cooler water (22 °C, sensitivity, not a market):** fish harvest every 43.5 days, feed 776 g a day, area 7.8-12.9 m².
- **Carp (catalog only, no daily carp model):** the same 4.7 m³ tank gives 0.80-1.20 kg feed a day, so 10.0-16.7 m² of grow bed.

## Finding: water exchange per volume holds nitrate down

| Water exchange rule | Method B window, basil (m²) | Nitrate score at 10.8 m² | Agrees with method A |
|---|---|---|---|
| 1.5 % of system volume a day (engine default) | 5.4-5.9 | 0.75 | no |
| UVI litres per m² of grow bed (7.8 L/m²/day) | 5.4-11.5 | 0.95 | yes |

The bigger fish tank (4,700 L) adds water: 800 L per m² of grow bed against 520 L at UVI. With exchange set as a share of the whole water volume, more nitrate leaves with the water. The plants then run at 75 % of the anchor nitrate and give about 22 % less (basil 19.5 against 24.6 kg/m²/yr). With exchange counted per m² of grow bed, the two methods agree. Lettuce shows the same pattern (0.74 against 0.91).

Countermeasures:

- **Short term:** top up only what evaporates and leaves with the solids; do not exchange a fixed share of a larger tank.
- **Medium term:** count make-up water per m² of grow bed or per kg of feed in the engine ([[Learnings/Water Use Compared|Water Use Compared]]).
- **Long term:** size the fish tank and the water volume together with the grow bed.

## New nursery and transplant problems

The [[Learnings/Setup and Operation Problems|problem guide]] had 10 nursery problems. Five gaps are added, with short, medium and long countermeasures (`data/game/problem_guide_v0.json`):

| Problem | Main countermeasure | Truths |
|---|---|---|
| Too few seedlings ready on planting day | Sow one lead time before each planting day; lettuce 25 % spare; nursery for a constant supply | NCD_0003, NUR_0002 |
| Old or badly stored seed | 10-seed germination test on each lot; store sealed, dry, below 15 °C | NPRB_0004, NPRB_0005 |
| Lettuce seed does not germinate in warm weather | Germinate below 20-22 °C; soak 16 h at 20 °C; primed seed | OPG_0005, OWQ_0054 |
| Roots turn brown after transplant (Pythium) | Discard sick plants; keep oxygen high; disinfect rafts; control root-zone temperature | NPRB_0001, NPRB_0002 |
| Aphids, thrips or whitefly on seedlings | Remove by hand or water jet, no chemical sprays; sticky cards; lacewings; insect screens | NPRB_0003, NCD_0006 |

The root-rot truths matter for coupled units: Pythium gets worse from about 23-27 °C (NPRB_0001), and lettuce grows best in water at 20-22 °C (NPRB_0002). Tilapia water is held at 27-29 °C.

## Gaps

- No sourced germination or uniformity share for basil or coriander: the seedling count is the net plant count. Run the 10-seed test (NPRB_0004) to set it.
- No plant growth response to temperature in the planting model: water temperature changes the fish rhythm only.
- Method B needs a crop-cycle profile: coriander and carp get method A only.
- The engine's water exchange rule (share of volume) causes the method B gap above.

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Learnings/Nitrogen Balance|Nitrogen Balance]]
- [[Learnings/Setup and Operation Problems|Setup and Operation Problems]]
