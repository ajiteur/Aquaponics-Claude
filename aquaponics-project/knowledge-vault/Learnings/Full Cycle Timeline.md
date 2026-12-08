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

## 5. Lead-time options: what to buy and how to start

Ajit asked on 2026-12-08 how to cut the lead time, and to keep track of every option: for example fish bought at a larger size against fingerlings, and seeds against nursery-grown plants. The options are a choice in the timeline: `fish_supply` and `plant_supply` in `runs/cycle_timeline.json`, listed in `supply_options` of the model file. A new option is one entry there. Availability and prices depend on the market and the supplier, so they are inputs. Where they are not known they show as gaps, never as guesses.

Starter unit, basil, 28 °C. Days saved = 204 (base full-rhythm day) minus the option's full-rhythm day. Crops in year 1 = whole-bed plant crops in the first 365 days after the build.

| Option | Full rhythm (day) | Days saved | Crops in year 1 | Extra cost | Risk or limit |
|---|---:|---:|---:|---|---|
| Base: buy 50 g fingerlings, sow seeds, fishless start | 204 | 0 | 8.0 | base | |
| Buy 150 g stockers (CYT_0008) | 126 | 78 | 10.2 | stocker price: gap | fewer suppliers; availability is a market input |
| Seeded biofilter + 100 g stockers | 144 | 60 | 9.8 | as both | as both |
| Buy 100 g stockers (CYT_0008) | 160 | 44 | 9.2 | stocker price: gap | as above |
| Buy 79 g juveniles (UVI, FISH_0006) | 168 | 36 | 8.8 | price: gap | |
| Fish-in start, one tank on day 1 | 175 | 29 | 9.2 | none | nitrite peak about 7.5 mg N/L; test-and-act uses 12-21 m³ water |
| Seed the biofilter with media from a working unit | 188 | 16 | 8.8 | none | disease risk from borrowed media (CYT_0007); grow your own seed media instead |
| Plant the whole bed weekly, chelated iron 1-2 mg/L (CYT_0009) | 188 | 16 | 11.0 | iron price: gap | upper bound: plants get 8-25 g feed/m²/day for about 2 months, and the model does not slow their growth |
| Heat the water to 30 °C while cycling | 199 | 5 | 8.2 | heating: gap | |
| Fill and test in 2 days (FAO minimum) | 203 | 1 | 8.2 | none | |
| Buy plugs instead of seeds | 204 | 0 | 8.0 | plug price: gap | pests on bought plants (not sourced) |
| Buy 1 g fry, nurse them in a separate nursery | 204 | 0 | 8.0 | nursery tanks and work: gap | nursery deaths about 10 times grow-out; start it 52 days before the build is done |
| Buy 1 g fry, nurse them in a tank of the new unit | 288 | -84 | 5.0 | no extra system | the nursery waits for the biofilter |
| Bottled bacteria | not run | ? | ? | price: gap | sources conflict (BFS_0012-0014) |

- **The size of the fish you buy is the biggest lever.** The fish cycle sets the full-rhythm day, and every extra gram bought saves grow-out days: 156 days from 50 g, 119 from 100 g, 88 from 150 g. The hatchery then does that growth, so the fish cost more (gap).
- **Plugs against seeds:** in the base case they save 0 days, because the plants wait for the fish feed, not for the nursery. They save 15 days to the first harvest only when the plants could go in on day 3 (fish-in start, whole bed planted) and the nursery opens only when the build is done.
- **A fry nursery is free of lead time only when it is a separate system** started before the build is done. Inside the new unit, it waits for the biofilter and costs 84 days.
- **Steps that do not move the critical path do not save time:** plugs, an early nursery, a shorter fill.

### Where the lead-time data comes from

Every input value of the options, with its source for cross-referencing. The truth ids are the notes under [[Truths/Truths|Truths]] (search the id in Obsidian). Tier and confidence are as recorded in canon on 2026-12-08. The days saved and crops in year 1 in the table above are **model outputs**, not source values: they come from `src/cycle_timeline.py` with these inputs.

| Input value | Used for | Source | Truth | Tier | Confidence | Cross-check |
|---|---|---|---|---|---|---|
| 50 g fingerlings, 6-8 months to 500 g at 25 °C | base fish size | FAO TP 589 (Somerville et al. 2014) | FST_0005 | 1 | medium | corroborated |
| 79 g stocking size (79 to 814 g in 24 weeks) | buy 79 g juveniles | UVI, Rakocy et al. 2004, ISTA 6 Table 1 | FISH_0006 | 2 | high | corroborated |
| Stocker size 100-150 g | buy 100 or 150 g fish | USDA-ARS, Green et al., WAS abstract | CYT_0008 | 2 | medium | corroborated (FAO size bands) |
| Fry nursery 1 to 50 g in 84 days | own fry nursery | UVI Aquaculture Nursery System web page | FST_0006 | 2 | medium | single source |
| Nursery deaths about 10 times grow-out (0.20-0.34 % a day) | fry nursery risk | Suryadi et al. 2019 (one small trial) | FMORT_0004 | 3 | low | see fish deaths model |
| Seeded filter ready in 10.7 days against 22.2 | seeded biofilter | Carmignani and Bennett 1977, Aquaculture 11 | BFS_0005 | 1 | medium | corroborated |
| 10 % media from another RAS; bottled product slow | seeded biofilter, bottled bacteria | Bischoff et al. 2015, Global Aquaculture Advocate | BFS_0012 | 2 | medium | corroborated |
| Borrowed media can carry pathogens; grow your own seed media | seeded biofilter risk | SRAC Biosecurity Part 2 (via The Fish Site, 2013) | CYT_0007 | 1 (reproduction) | medium | single source |
| Bottled bacteria help / do not help | bottled bacteria | Kuhn and Drahos 2011; Scagnelli et al. 2023 | BFS_0013, BFS_0014 | 2, 3 | low | conflicting |
| Bacteria work at 17-34 °C; cycling 3-6 weeks | warm cycling water, cycling time | FAO TP 589 via AquaponicsDIYer | BFS_0001 | 3 (Tier 1 via reproduction) | medium | corroborated |
| About 9 % faster per °C (Arrhenius 0.085-0.1) | warm cycling water | Van Hulle et al. 2007, J Chem Technol Biotechnol | BFS_0007 | 1 | medium | single source |
| Fish-in at about 1 kg/m³, fed lightly | fish-in start | FAO TP 589 via AquaponicsDIYer | BFS_0010 | 3 (Tier 1 via reproduction) | medium | corroborated |
| Fill and let chlorine go at least 2 days, start after 2-3 days | fill and test | FAO TP 589 | PRB_0004 | 1 | medium | corroborated |
| Plant when nitrate is detected; chelated iron 1-2 mg/L for 3 months | plant the whole bed | FAO TP 589 section 8 via FarmHub | CYT_0009 | 1 (reproduction) | medium | corroborated |
| Nursery for 50 % of transplants; transplant at 2 weeks | seeds, nursery | Alabama Extension ANR-2954 | NUR_0002 | 2 | medium | corroborated |
| 10-seed germination test per seed lot | seeds | University of Illinois Extension 2021 | NPRB_0004 | 2 | medium | corroborated |
| Sow-to-transplant days per crop | seeds | crop catalogue `data/catalog/species_sizing_v0.json` | see catalogue entry | per entry | per entry | per entry |
| Fish cycle and stagger days | all fish options | fish growth model and feeding plan (approved models) | model | | | |
| Cycling days per start method | all start options | biofilter start-up model (Batch 051) | model | | | |
| Prices, availability, purchase lead times | all options | none yet | gap | | | ask suppliers per market |

## 6. Countermeasures

| Problem | Short term (days) | Medium term (weeks) | Long term (months) |
|---|---|---|---|
| Long wait before the first harvest | Buy larger fish (79-150 g) if a supplier has them | Seed the biofilter with your own seed media | Start the fish nursery and the plant nursery during the build |
| Plants short of nitrogen in the first months | Plant only the groups the feed covers | Add the next group when the next tank is stocked | Size the first planting to one tank, not to the full unit |
| Cool water slows everything | Cover the tanks; insulate | Heat the water to the tilapia range | Start the unit in the warm season |

## 7. Gaps

- **Build time of a small unit:** no source. Commercial farms took 1-5 months, including the greenhouse (CYT_0001, CYT_0002).
- **Fish and plant purchase lead time, prices and availability per option:** no source. Ask the suppliers in each market.
- **Plants before the fish:** FAO allows "a little bit earlier", but gives no days (CYT_0006).
- No fish deaths in the timeline; carp has no daily growth model.
- FAO TP 589 section 5 was read through a reproduction. Check it in the FAO PDF.

## Farm-visit questions

1. How many days did it take to build your first unit, and with how many people?
2. How long before stocking do you order fingerlings? Which sizes can you buy (fry, 50 g, 100-150 g), and at what price?
3. Did you plant before the first fish, and how did the plants grow?
4. How many months from the first fish to a steady weekly harvest?

## Related Notes

- [[Learnings/Biofilter Start-up|Biofilter Start-up]]
- [[Learnings/Planting Schedule|Planting Schedule]]
- [[Learnings/Fish Life Stages|Fish Life Stages]]
