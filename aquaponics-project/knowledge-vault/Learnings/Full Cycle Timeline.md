# Full Cycle Timeline

The whole aquaponics cycle in one view: from a built, empty unit to steady fish and plant harvests, with the order of the steps. **Scenario estimate, not validated. Not fish safety.** Candidate model `cycle_timeline_v0` and truths CYT_0001-0006 ([[Project/Approvals/Approval Batch 054|Approval Batch 054]]). Asked by Ajit on 2026-12-08: "Do we have a lifecycle of plants and fishes or how the entire aquaponics cycle goes?" and "make sure there is sequencing also done". Ajit approved plan B (timeline plus build-time research) on 2026-12-08.

Run it: `run.bat cycle_timeline` (file `runs/cycle_timeline.json`). Code: `src/cycle_timeline.py`, `scripts/cycle_timeline.py`. Rules: `data/knowledge/models/cycle_timeline_models.json`. Research report: `data/sources/research_reports/markdown/Full cycle timeline and build time.md`.

## 1. How it works

The timeline joins models that already exist. It adds no new biology.

| Step | Days from | Source |
|---|---|---|
| Fill, run the pumps, fix leaks, let chlorine go | 2-3 days (3 used) | FAO (PRB_0004), Oklahoma State (CYT_0003) |
| Biofilter cycling | [[Learnings/Biofilter Start-up\|Biofilter Start-up]] model | BFS truths |
| Fingerlings | bought (lead time is a gap) or own nursery 84 days (1 g to 50 g) | FST_0006 |
| Stock the tanks | one tank each stagger interval = fish cycle / 4 tanks | [[Learnings/Nitrogen Balance\|Nitrogen Balance]], FFP_0008 |
| Sow and transplant | nursery lead time and planting groups | [[Learnings/Planting Schedule\|Planting Schedule]] |
| Harvest and restock | fish at market size, plants at the end of the crop cycle | fish growth model, crop catalog |

**Sequencing.** Each step has the steps it waits for, with a lag in days. The critical path method gives the earliest start, the latest start and the slack of each step. The critical path is the chain of steps with zero slack: a delay there delays everything. Lead steps (sowing, fingerlings) start as late as possible, so they never hold up the unit. A negative day means "start before the build is done".

**Plant pace.** The grow bed is sized for the full unit (4 tanks). In the first months only 1 or 2 tanks have fish, so the feed is small. The default rule, "follow the feed", plants the next group only when the daily feed covers the planted area at 60 g feed per m² per day (the low end of the UVI band). Each group keeps its own weekly place in the rotation, so one group is harvested each week once all groups are in.

## 2. Result: starter unit at 28 °C, fishless start

Starter unit: 4,700 L fish tank in 4 staggered tanks of 47 tilapia, feeding plan, 10.9 m² basil raft in 4 groups. Day 0 = build done.

| Day | What happens |
|---|---|
| 0 | Build done. Fill the unit. |
| 3 | Start the fishless cycling. |
| 32 | Biofilter ready. Stock tank 1. |
| 53 | Sow plant group 1. |
| 71 | Stock tank 2. Transplant group 1. |
| 99 | First basil harvest (group 1). |
| 110, 149 | Stock tanks 3 and 4. |
| 113, 134, 176 | Transplant groups 2, 3 and 4 (when the feed covers them). |
| 164 | Daily feed reaches the full-unit mean (871 g/day). |
| 188 | First fish harvest. Restock tank 1. From now on, one tank every 39 days. |
| 204 | Full rhythm: one fish harvest every 39 days and one plant group every week. |

Critical path: fill → cycling → stock tank 1 → transplant groups 1 to 4 → grow group 4 → full rhythm.

## 3. Cases (days from build done, basil)

| Case | Fish 1 in | All tanks in | First plant harvest | All groups in | First fish harvest | Full rhythm |
|---|---:|---:|---:|---:|---:|---:|
| Base: fishless, 28 °C, buy fingerlings | 32 | 149 | 99 | 176 | 188 | 204 |
| Own fish nursery (start it day -52) | 32 | 149 | 99 | 176 | 188 | 204 |
| Plant all groups weekly | 32 | 149 | 60 | 53 | 188 | 188 |
| Seeded start | 16 | 133 | 83 | 160 | 172 | 188 |
| One tank of fish on day 1 (fish-in) | 3 | 120 | 70 | 147 | 159 | 175 |
| Slow bacteria | 46 | 163 | 113 | 190 | 202 | 218 |
| Water 22 °C | 58 | 190 | 130 | 200 | 232 | 232 |

Lettuce is 2 days ahead of basil for plant harvests; coriander has 3 groups and reaches full rhythm on the first fish harvest day.

## 4. What it shows

- **The base unit needs about 6.7 months (204 days) from build done to full rhythm at 28 °C.** The 28 °C cases range from 175 to 218 days (5.8-7.2 months). At 22 °C it needs 232 days (7.6 months). Two commercial farms report about 7 months to the first fish (CYT_0001, CYT_0002).
- **Fill and cycling are always on the critical path.** A seeded start saves 16 days; a fish-in start saves 29 days but gives a nitrite peak of about 7.5 mg N/L ([[Learnings/Biofilter Start-up|Biofilter Start-up]]).
- **Planting the whole bed at once starves the plants.** With all groups in by day 53, the feed is 8-25 g per m² a day for about 2 months, against 60-100 for the UVI band. With the follow-the-feed rule, it stays at 65 g/m²/day or more from each transplant on.
- **One fish tank feeds about one plant group.** The groups go in as the tanks fill.
- **An own fish nursery must start about 7.5 weeks before the build is done** (84-day nursery, stock on day 32). The nursery never delays the unit if it starts in time.
- **First plants are not on the fish's path.** Sow group 1 on day 53 at the latest, 18 days before the transplant.

## 5. Countermeasures

| Problem | Short term (days) | Medium term (weeks) | Long term (months) |
|---|---|---|---|
| Long wait before the first harvest | Sow the first group during cycling, so it is ready on the stocking day | Seed the biofilter with media from a working unit (saves about 2 weeks) | Start the fish nursery and the plant nursery during the build |
| Plants short of nitrogen in the first months | Plant only the groups the feed covers | Add the next group when the next tank is stocked | Size the first planting to one tank, not to the full unit |
| Cool water slows everything | Cover the tanks; insulate | Heat the water to the tilapia range | Start the unit in the warm season |

## 6. Gaps

- **Build time of a small unit:** no source. Commercial farms took 1-5 months, including the greenhouse (CYT_0001, CYT_0002).
- **Fingerling purchase lead time:** no source. Ask the hatchery.
- **Plants before the fish:** FAO allows "a little bit earlier", but gives no days (CYT_0006).
- No fish deaths in the timeline; carp has no daily growth model.
- FAO TP 589 section 5 was read through a reproduction. Check it in the FAO PDF.

## Farm-visit questions

1. How many days did it take to build your first unit, and with how many people?
2. How long before stocking do you order fingerlings?
3. Did you plant before the first fish, and how did the plants grow?
4. How many months from the first fish to a steady weekly harvest?

## Related Notes

- [[Learnings/Biofilter Start-up|Biofilter Start-up]]
- [[Learnings/Planting Schedule|Planting Schedule]]
- [[Learnings/Fish Life Stages|Fish Life Stages]]
