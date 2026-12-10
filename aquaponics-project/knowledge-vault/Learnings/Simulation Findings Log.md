# Simulation Findings Log

What the simulation shows, newest first. These are **scenario estimates, not validated**: they describe the model, not the real world, and they are never truths.

Each entry starts with a `Tags:` line saying what it contributes to (`#topic/...`, `#species/...`, `#market/...`, same vocabulary as the truths; see [[Reference/How to Read the Graph|How to Read the Graph]]). New entries must carry one.

## 2026-12-10: Solutions from adjacent fields, cost per kg per lever (scenario estimate, not validated)

Tags: #topic/costs-economics #topic/energy-climate #topic/components-design #topic/ph-alkalinity #species/tilapia #species/basil #market/india #market/netherlands

Run: `run.bat adjacent_fields` ([[Project/Approvals/Approval Batch 062|Approval Batch 062]]). Base unit: 100 m² tilapia + basil DWC raft, mid case, Karnataka INR 147.14 and Netherlands EUR 36.01 per kg of basil. Answer note: [[Learnings/Adjacent Field Solutions|Adjacent Field Solutions]].

- **Rooftop PV sized to the year's 19,675 kWh (11.8 kW):** INR 13.7-32.4 less per kg (9-22 %); INR 3.2-4.3 lakh more build cost. The high end needs net metering at the energy charge (rule not read).
- **Hydrated lime for half to all of the KOH:** INR 9.0-20.6 less per kg (6-14 %). K supply to basil is not modelled.
- **DO-controlled blower:** INR 4.2-9.1 less (3-6 %). **Variable-speed pump:** INR 0-7.8 less. **PV sized to the average load:** INR 2.6-6.2 less. **Sludge water return:** INR 0-4.1 less.
- **Netherlands double screen:** EUR 0-8.9 less per kg (0-25 %).
- PV and DO control cut the same kWh; do not add them.

## 2026-12-09: How often the game rules fire, and start-up nitrite days (scenario estimate, not validated)

Tags: #topic/nitrogen-cycle #topic/fish-growth-feed #topic/energy-climate #species/tilapia #species/basil #market/india #market/netherlands

Run: `run.bat problem_likelihood` ([[Project/Approvals/Approval Batch 061|Approval Batch 061]] E). Same starter unit as the harvest rhythm run. Answer note: [[Project/Problem Likelihood|Problem Likelihood]].

- **Free NH3 and density rules fire on 0 days** in all 8 year-run cases (mature biofilter, 4 staggered tanks).
- **Nitrate short (score under 1.0) on 97-100 % of days** with whole-tank restock; 0 % with sequential rearing. The basil bed sized by the UVI ratio stays mildly short of nitrate.
- **Unheated water** (water = monthly air mean): below the tilapia band on 87 % of days in Bengaluru and 100 % in De Bilt. De Bilt gives no fish harvest.
- **Start-up with fingerlings in all 4 tanks:** nitrite over the guide level on 19 days at 28 °C and 44 days at 20 °C. A staggered or light start: 15 days at 28 °C.

## 2026-12-09: Fish harvest rhythm: purge days, empty days, sequential rearing (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/nitrogen-cycle #species/tilapia #species/basil

Run: `run.bat harvest_rhythm` ([[Project/Approvals/Approval Batch 061|Approval Batch 061]]). Starter unit: 4,700 L in 4 tanks, feeding plan, 28 °C, basil bed 10.9 m², 4 weekly groups. Answer notes: [[Project/SOP Fish Harvest|SOP Fish Harvest]].

- **The unit never restarts.** One tank of four is harvested every 39 days and restocked the same day. The other three tanks keep the feed at 63-100 g/m²/day.
- **A 3-5 day purge costs little:** fish -2 to -3 % a year, basil -1 to -3 %, nitrate score 0.93-0.94.
- **7 empty days after each harvest (sensitivity, not sourced)** cost fish -7 % and basil -6 %.
- **Sequential rearing (4 tanks x 3 age groups)** gives 347 kg fish a year against 212 (+64 %), with a harvest every 13 days. The tank stays near its density limit all the time. The feed then needs a 17.8 m² bed, not 10.9. One big tank with 4 groups swings the feed to 181 g/m²/day and TAN to 7.1 mg/L.
- Not modelled: grading stress, stunted fish, weight loss in the purge.
- **Parts per pattern** ([[Project/Restock Patterns and Parts|Restock Patterns and Parts]]): sequential rearing needs 78-96 W of backup air against 52 W, for 70-90 kg of fish against 48 kg. Minutes to 3.5 mg/L in a power cut stay at 30-34 (rest). A 5th tank that takes the purge recovers about 6.6 kg fish and 7.2 kg basil a year.

## 2026-12-09: Any fish in the year run, site water temperature, coriander and iron (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/energy-climate #topic/plants-light #species/common_carp #species/tilapia #species/coriander #species/basil #market/india #market/netherlands

Run: `run.bat nitrogen_balance_year` after the four run-gap fixes ([[Project/Approvals/Approval Batch 057|Approval Batch 057]]). Plan: [[Project/Whole System Gap Audit|Whole System Gap Audit]].

- **Common carp now grows day by day.** At 28 °C, 30 g to 600 g takes about 93 days. The balanced basil + carp unit gives about 221 kg fish and 250 kg basil a year. The balanced tilapia unit takes 156 days and gives about 212 kg fish.
- **Carp model check (held out):** against a Hungarian RAS trial the model ends 6-42 % light and its FCR is 20-45 % high. Treat carp growth as conservative.
- **Bengaluru, unheated water (outside air, offset 0):** water 21.7-28.1 °C by month. Tilapia is fed all year but sits in its preferred band only 2 months; 159 days a cycle. Carp is in its band 9 months; 114 days a cycle.
- **De Bilt, unheated water:** tilapia is fed 2 months a year, carp 7.
- **Coriander now runs:** about 310-321 kg a year on 11.25 m², no nitrogen limit. The nitrate anchor is a gap, so the N score is held at 1.
- **Iron:** a coupled unit now shows a Fe-DTPA line (Karnataka basil about 4.5 kg a year, lower bound). Its price is a gap, so cost per kg does not change yet.
- The water offset for a polyhouse or glasshouse is not sourced. Run offsets as sensitivity cases.

## 2026-12-08: Legal filter on the break-even view (scenario estimate, not validated)

Tags: #topic/system-basics #species/tilapia #species/common_carp #species/basil #species/lettuce #species/coriander #market/india #market/netherlands

The break-even view and the configurator now read the species legal register ([[Project/Approvals/Approval Batch 056|Approval Batch 056]]). Answer note: [[Learnings/Species Legal Status|Species Legal Status]].

- **No pair ranked today is banned,** so no cost or margin changed.
- **Karnataka:** tilapia "allowed with conditions" (India 2020 guidelines); carp "allowed, no restriction found"; basil, lettuce and coriander "not checked".
- **Netherlands:** every fish "permit needed" (NVWA); the crops "allowed" (not on the EU invasive list).
- **African catfish with basil in Karnataka** is dropped before any build runs (test case).
- **Density check:** the starter unit's about 40 fish per m³ (our arithmetic) is under India's 150 fish per m³ cap for recirculating tilapia farms.

## 2026-12-08: Lead-time options and levers (scenario estimate, not validated)

Tags: #topic/system-basics #topic/fish-growth-feed #species/tilapia #species/basil

Lead-time options added to the cycle timeline ([[Project/Approvals/Approval Batch 054|Approval Batch 054]] B2). Answer note: [[Learnings/Full Cycle Timeline|Full Cycle Timeline]] section 5. Starter unit, basil, 28 °C; base full rhythm day 204, 8.0 bed crops in year 1.

| Option | Full rhythm (day) | Days saved | Crops in year 1 |
|---|---:|---:|---:|
| Buy 150 g stockers | 126 | 78 | 10.2 |
| Seeded biofilter + 100 g stockers | 144 | 60 | 9.8 |
| Buy 100 g stockers | 160 | 44 | 9.2 |
| Fish-in start | 175 | 29 | 9.2 |
| Seeded biofilter | 188 | 16 | 8.8 |
| Cycling at 30 °C | 199 | 5 | 8.2 |
| Plugs instead of seeds | 204 | 0 | 8.0 |
| Fry nursery inside the new unit | 288 | -84 | 5.0 |

- **The fish size bought is the biggest lever:** the fish cycle is 156 days from 50 g, 119 from 100 g and 88 from 150 g.
- **Plugs save time only when the nursery is on the critical path** (15 days to the first harvest in a fish-in start with the whole bed planted).
- **Off-path steps save nothing:** an early nursery, plugs, a 2-day fill.

**Model limits:** prices and availability per option are gaps; stockers keep the density fish count; the bed area still uses the 50 g mean feed; fish-in with stockers not run.

## 2026-12-08: Full cycle from build done to full rhythm (scenario estimate, not validated)

Tags: #topic/system-basics #topic/nitrogen-cycle #species/tilapia #species/basil #species/lettuce #species/coriander

New candidate model `src/cycle_timeline.py` ([[Project/Approvals/Approval Batch 054|Approval Batch 054]]). Answer note: [[Learnings/Full Cycle Timeline|Full Cycle Timeline]]. Starter unit (4,700 L in 4 staggered tanks of 47 tilapia, feeding plan, 10.9 m² raft in weekly groups). Day 0 = build done.

| Case (basil) | First fish in | First plant harvest | First fish harvest | Full rhythm |
|---|---:|---:|---:|---:|
| Fishless, 28 °C | 32 | 99 | 188 | 204 |
| Seeded, 28 °C | 16 | 83 | 172 | 188 |
| One tank on day 1, 28 °C | 3 | 70 | 159 | 175 |
| Slow bacteria, 28 °C | 46 | 113 | 202 | 218 |
| Fishless, 22 °C | 58 | 130 | 232 | 232 |

- **Fill and cycling are always on the critical path;** the plant groups that wait for feed set the full-rhythm day for basil and lettuce (16 days after the first fish harvest).
- **Planting the whole bed weekly from the first fish starves the plants:** 8-25 g feed per m² a day for about 2 months, against the 60-100 band. Following the feed keeps 65 or more.
- **One fish tank feeds about one plant group** in the starter unit.
- **An own 84-day fish nursery must start about 52 days before the build is done.**
- Two commercial farms report about 7 months to the first fish (CYT_0001, CYT_0002); the model gives 156 days from stocking at 28 °C.

**Model limits:** no fish deaths; plant growth does not respond to low nitrogen; build time and fingerling lead time are gaps; tilapia only.

## 2026-12-07: Biofilter start-up weeks in a new unit (scenario estimate, not validated)

Tags: #topic/nitrogen-cycle #species/tilapia

New candidate model `src/biofilter_startup.py` ([[Project/Approvals/Approval Batch 051|Approval Batch 051]]). Answer note: [[Learnings/Biofilter Start-up|Biofilter Start-up]]. Starter unit (4,700 L fish tank in 4 tanks, 8,700 L water, 11.25 m² basil raft), pH 6.9, mid growth case; plants not counted as an N sink.

| Start method | Ready, 28 °C (days) | Ready, 20 °C (days) | Peak nitrite with fish, 28 °C (mg N/L) |
|---|---:|---:|---:|
| Fishless, ammonia to 3 mg/L | 29 | 73 | 0.6 |
| Seeded fishless | 13 | 41 | 0.6 |
| 4 tanks of fingerlings on day 1 | 27 | over 84 | 27 |
| Same, with test-and-act | 35 | 84 | 1.8 |
| One tank on day 1 (staggered plan) | 28 | 74 | 7.5 |

- **Every fish-in start gives a nitrite peak.** The nitrite bacteria start 1-2 weeks after the ammonia bacteria, so even one tank of fingerlings peaks near 7.5 mg N/L.
- **At pH 6.9 nitrite, not ammonia, is the hazard.** Free ammonia stays under 0.068 mg N/L; at pH 7.6 fish-in starts pass it for 7-9 days.
- **Test-and-act holds nitrite near 2 mg/L** but uses 12,000-21,000 L of water and delays ready by about a week.
- **Water temperature sets the calendar:** about 2.1 times slower at 20 °C than at 28 °C.

**Model limits:** growth rates fitted to guide cycling times (fast 21 / slow 42 days); no plant uptake; free-ammonia inhibition is a flag only; exposure is not fish deaths.

## 2026-12-07: Work hours per task, starter unit (scenario estimate, not validated)

Tags: #topic/costs-economics #species/basil #species/lettuce #species/coriander #species/tilapia

New candidate model `src/labour_hours.py` ([[Project/Approvals/Approval Batch 052|Approval Batch 052]]). Answer note: [[Learnings/Labour Hours per Task|Labour Hours per Task]]. Starter unit: 11.25 m² raft, 4 staggered tilapia tanks, one tank restocked every 38.8 days. Hours only, not costed.

| Crop | h/week (low-high) | Mid min/day | h/m²/yr mid |
|---|---:|---:|---:|
| Basil | 3.2-6.6 | 42 | 22.8 |
| Lettuce | 4.1-8.9 | 56 | 30.1 |
| Coriander | 4.1-7.7 | 51 | 27.3 |

- **Fixed care is most of the work.** Daily, weekly and monthly care is about 4.1 h a week mid, whatever the crop: 84 % of the basil hours.
- **Small units cost more hours per m².** The starter unit needs 15-41 h/m²/yr against UVI 14.6 and Hawaii 2.0.
- **Configurator, 100 m² basil:** 547 h/yr (Karnataka) and 401 h/yr (Netherlands) mid with the task model; cost per kg does not change.

**Model limits:** raft wash, fish harvest and nursery care are gaps; routine care minutes come from one Tier 2 source; feeding is counted per unit, not per tank.

## 2026-12-06: Fish survival time in a power cut (scenario estimate, not validated)

Tags: #topic/oxygen-water-quality #topic/components-design #species/tilapia #market/netherlands #market/india

New candidate model `src/power_cut.py` ([[Project/Approvals/Approval Batch 050|Approval Batch 050]]). Answer note: [[Learnings/Fish Survival in a Power Cut|Fish Survival in a Power Cut]]. Tilapia, 500 g at 20 kg/m³, pump and aerator off.

| Water, start DO | To 3.5 mg/L, rest / after a meal (min) | To 0.8 mg/L, rest / after a meal (min) |
|---|---:|---:|
| 25 °C, saturation | 123 / 61 | 193 / 96 |
| 28 °C, saturation | 69 / 34 | 112 / 56 |
| 30 °C, saturation | 52 / 26 | 86 / 43 |
| 28 °C, DO control (5.0) | 24 / 12 | 67 / 33 |

- **The SRAC 452 worked example matches the after-meal case** (19 vs 16 min; 6 vs under 6 min). The rest case is about twice as long.
- **Density and warm water set the time.** Double the density, half the time.
- **DO control cuts the margin.** It saves power but starts the cut near 5.0 mg/L.
- **A small air pump is enough on backup.** About 91 W rated holds 3.5 mg/L for the harvest load. Netherlands: one 175 W pump on one LiFePO4 battery runs about 6.3 h (EUR 804-1,176). India: the 1.5 kW blower does not fit a 756 W inverter; a small pump would run up to about 20 h on one Luminous combo (upper bound; no small Indian pump in the catalog).
- **Game:** a 4 h cut with no backup takes the fullest tank to 0 mg/L and fires do_critical; a 1 h cut only warns.

## 2026-12-06: Raft beds, lift and handling weight (scenario estimate, not validated)

Tags: #topic/components-design #topic/plants-light #species/basil #species/lettuce #species/coriander

New candidate model `src/raft_bed.py` ([[Project/Approvals/Approval Batch 049|Approval Batch 049]]). Answer note: [[Learnings/Raft Beds|Raft Beds]]. Bed area 10.84 m² (planting schedule middle area for the starter unit), 1.22 m trough, 2 x 4 ft rafts.

| Item | Basil | Lettuce | Coriander |
|---|---:|---:|---:|
| Rafts (2 x 4 ft) | 15 | 15 | 15 |
| Holes per raft | 6 | 22 | 36 |
| Harvest load (kg/m²) | 1.8-1.9 | 4.5-5.1 | 1.2-2.4 |
| 40 mm EPS sinks (wet case, mm) | 5.1 | 8.3 | 5.6 |
| One raft at harvest (kg) | 3.8 | 6.2 | 4.2 |
| One 4 x 8 ft raft at harvest (kg) | 14.8 | 24.1 | 16.3 |

- **Lift is not the limit.** A 40 mm board lifts 40 kg/m²; even waterlogged home-cut EPS sinks only about a fifth of its thickness under lettuce.
- **Strength and handling are the limits.** A 2 x 4 ft lettuce raft at harvest (about 6 kg) is near the 5.9 kg at which home-cut EPS broke in the USDA-NIFA test (raft size not stated, so context only).
- **The cleaning route sets the spare rafts.** Rinse wet needs none; sanitise and dry 48 h needs one planting group (5 rafts for lettuce).

**Model limits:** pot, plug and root mass are not in the load; raft life in years and trough clean-out interval are gaps.

## 2026-12-06: Common carp ration, production against feed-efficient (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/nitrogen-cycle #species/common_carp

Carp feeding plan update ([[Project/Approvals/Approval Batch 047|Approval Batch 047]], UQ-025). Feed per day for 100 carp from `src/feeding_schedule.py`. Answer note: [[Learnings/Fish Feeding Schedule|Fish Feeding Schedule]].

| 100 carp | Production ration | Feed per day | Feed-efficient ration | Feed per day |
|---|---:|---:|---:|---:|
| 15 g, 23 °C | 10 % | 150 g | 3 % | 45 g |
| 30 g, 17 °C | 5 % | 150 g | 2 % | 60 g |

- **The production ration feeds 2.5-3.3 times more** than the feed-efficient ration for small carp. The fish make about that much more TAN, so the plant area per fish changes with the choice.
- **Cool water costs feed.** At 17 °C Huisman measured FCR 3.45 at 5 % against 2.12 at 3 % (FEED_0014).
- **Low DO now cuts carp feed:** 60 g carp at 24 °C and 2.5 mg/L get 1 % instead of 6 %; at 2 mg/L they get none.

**Model limits:** no carp growth model, so days to market and FCR over a cycle cannot be computed yet.

## 2026-12-06: Planting cycles matched to staggered fish tanks (scenario estimate, not validated)

Tags: #topic/plants-light #topic/nitrogen-cycle #topic/system-basics #species/tilapia #species/common_carp #species/basil #species/lettuce #species/coriander

New candidate model `src/planting_schedule.py` ([[Project/Approvals/Approval Batch 045|Approval Batch 045]]). Answer note: [[Learnings/Planting Schedule|Planting Schedule]]. Unit: starter unit, feeding plan, 4,700 L in 4 staggered tanks, water 27-29 °C.

| Item | Basil | Lettuce | Coriander |
|---|---|---|---|
| Grow bed by UVI feed ratio (m²) | 8.7-14.5 | 8.7-14.5 | 8.7-14.5 |
| Planting groups (weekly) | 4 (4 cuts each) | 3-5 | 3-4 |
| Sow before planting (days) | 14-21 | 11-21 | 11-19 |
| Nitrogen window, 1.5 % of volume exchange (m²) | 5.4-5.9 | 5.4-6.2 | no profile |
| Nitrogen window, UVI 7.8 L/m²/day exchange (m²) | 5.4-11.5 | 5.4-11.0 | no profile |

- **Staggered fish keep the feed level** (686-1,088 g a day): a fixed area with weekly planting matches them. Planting dates need not follow the 39-day fish harvests.
- **Water exchange rule decides the nitrogen match.** At 800 L per m² (UVI 520), 1.5 % of volume a day holds nitrate at 75 % of the anchor and basil yield about 22 % lower. Exchange per m² of grow bed makes the two methods agree.
- **Cooler water (22 °C):** fish harvests every 43.5 days, area 7.8-12.9 m².
- **Carp (catalog):** 10.0-16.7 m² for the same tank.

**Model limits:** plant cycle days do not change with temperature; coriander and carp get method A only; mixes are checked by area only.

## 2026-12-06: Fish oxygen by size in the pump and aerator model (scenario estimate, not validated)

Tags: #topic/oxygen-water-quality #topic/fish-growth-feed #species/tilapia

Fish oxygen now comes from the size-by-temperature table, and the aerator is sized for the harvest load ([[Project/Approvals/Approval Batch 046|Approval Batch 046]]). Answer note: [[Learnings/Fish Oxygen Use by Size and Meal|Fish Oxygen Use by Size and Meal]]. Run: basil raft scenario (100 tilapia, 80 g start, 2,000 L fish tank, 28 C, 1 % feed), 300 days, aerator energy only.

| Run | Before | After |
|---|---:|---:|
| Design O2 rate for sizing, kg/h | 0.0056 | 0.046 |
| NL aerators (175 W air pump) | 1 | 3 |
| NL aerator kWh/day, on 24 h | 4.2 | 12.6 |
| NL aerator kWh/day, DO control | 0.38 | 0.55 |
| India aerators (1.5 kW blower) | 1 | 1 |
| India aerator kWh/day, DO control | 1.81 | 2.16 |
| Lowest DO, DO control, mg/L | 4.79 | 4.77 |

- **Day 1 sizing was 8 times too small for the harvest load.** The first-day feed of 80 g fish set the aerator size.
- **At a 1 % ration the old feed rule halved fish oxygen.** Day 1: table 0.063 kg O2/day vs feed rule 0.03. Fish breathe even when fed little.
- **The new sizing is cautious.** It stacks the high demand end, the 1.5 peak factor, the low-efficiency transfer end and the band-midpoint feed (2.25 %). One NL air pump still held DO above 7 mg/L on 24 h at 1 % feed. With a 0.4 kg/day design feed, NL needs 2 air pumps, not 3.
- **One meal a day peaks at 2.0x the mean** (FST_0016), above the 1.5 sizing factor. Two or more meals stay at or below 1.5x. In this run the meal peak stayed within aerator capacity in both markets.
- **India's blower is oversized either way.** The cost lever is a smaller air pump (none in the catalog yet).

## 2026-12-05: Fish deaths in the daily engine and the year run (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/oxygen-water-quality #topic/nitrogen-cycle #species/tilapia #species/common_carp #species/basil

New candidate fish deaths model `src/fish_mortality.py` ([[Project/Approvals/Approval Batch 043|Approval Batch 043]]). Background deaths per phase from sourced cycle survival, plus event deaths past lethal limits. Answer note: [[Learnings/Fish Deaths|Fish Deaths]].

| Run (mid case unless named) | Without deaths | With deaths | Change |
|---|---:|---:|---:|
| UVI grow-out tank yield, 168 d, kg/m³ (published 61.5) | 62.7 | 59.2 | -3.8 % vs published |
| UVI basil run, 28 d, fish biomass kg | 105.7 | 104.8 | -0.9 % |
| Starter unit, plan, fish kg/yr | 94.4 | 89.7 | -5.0 % |
| Starter unit, 1 % feed, fish kg/yr | 33.5 | 28.9 | -13.7 % |
| Starter unit, plan, feed per kg fish | 1.63 | 1.68 | +3 % |

- **UVI stays within 5 %** at the mid case. The low case reproduces UVI's 98.3 % survival; the high case is -7.6 %.
- **Slow growth costs fish.** The 1 % feed's 436-day cycle loses 14 % of the fish; the plan's 156-day cycle loses 5 %. This adds to the case for the feeding plan (Batch 041 C1).
- **No lethal event** in the year run: pH, DO and temperature are held, and NH3-N stays far below the 0.86-2.88 mg/L LC50.

- **Sensitivity:** grow-out deaths across their range move feed + fingerlings per kg fish by 5.6 % (second after the ration); cost per kg plant by under 5 %.
- **Game:** pump and aerator off at night drop DO to 0; about 16 % of the fish die each night and the "Fish are dying" card opens.

**Model limits:** deaths are spread evenly; no stocking or handling losses; no disease; event share for oxygen and temperature is a convention (Batch 043 C1).

## 2026-12-05: Game starter unit with staggered tanks and the feeding plan (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/nitrogen-cycle #species/tilapia #species/basil #species/lettuce

[[Project/Approvals/Approval Batch 041|Approval Batch 041]] C1, C3 and C4 are now built. The daily engine can hold one fish cohort per tank (`fish_batch.cohorts`); each tank is fed and grown on its own, harvested at 500 g and restocked with 50 g fish. The game's starter units now feed by the plan and have a 4,700 L fish tank split into 4 staggered tanks of 47 fish.

| Start (200 days, 28 °C) | Fish harvests | kg per harvest | TAN at day 200 mg/L | Nitrate-N at day 200 mg/L |
|---|---:|---:|---:|---:|
| Basil, coupled | 5 (every 39 days) | 23.7 | 1.6 | 33 |
| Basil, decoupled | 5 | 23.7 | 1.6 | 54 (fish loop) |
| Lettuce, coupled | 5 | 23.8 | 1.7 | 36 |

- **The fullest tank reaches its density limit (20 kg/m³) on harvest day,** as the stocking rule intends. The snapshot now shows the fullest tank, not the average.
- **The starter unit still shows "plants short of nitrate"** in coupled basil and lettuce (33-36 mg/L against 42-47). The larger water volume per m² lets the 1.5 %/day exchange remove more N.
- **With the aerator off at night, DO needs one day longer to recover** after the aerator is switched back on, because the fish load is bigger.
- One tank in the single-batch path gives the same result as before (test).

## 2026-12-05: Which open values move cost per kg and fish cycles most (scenario estimate, not validated)

Tags: #topic/costs-economics #topic/fish-growth-feed #topic/nitrogen-cycle #species/tilapia #species/basil #species/lettuce #market/india #market/netherlands

New standing tool `scripts/sensitivity_year.py` (`run.bat sensitivity_year`). It moves each open value across its own sourced range, one at a time, through the year run (Batch 041 balanced unit, feeding plan, 4 staggered tanks) and the cost view. Year-run changes reach cost per kg through the plant yield and FCR ratios. Answer note: [[Learnings/Sensitivity Ranking|Sensitivity Ranking]].

| Value | Range | Swing in cost per kg | Swing in fish cycles |
|---|---|---:|---:|
| Lettuce yield (kg/m²/yr, conflicting) | 23.6-71.2 | 134 % | 0 |
| Tilapia density limit (kg/m³), tank held fixed | 10-20 | 104 % | 0 |
| Plan ration within the SRAC 282 band | low-high end | 55-70 % | 50-70 % |
| Feed design ratio (g/m²/day) | 60-100 | 21-30 % | 0 |
| Tilapia stocking size (g) | 50-79 | 5-6 % | 15 % |
| Tilapia upkeep feed (g/kg^0.8/day) | 1.1-1.7 | 1 % | 4 % |

- **Farm choices lead, not open facts.** Density and ration are what a farm decides; they set how much N reaches the plants.
- **Open biology values (upkeep, marginal FCR, dry matter, tissue N) move cost by less than 5 %.**
- **Prices at the top:** NL fingerlings 9-10 %, feed 5 %, gas 4-5 %; Karnataka KOH 5 %, tariff 4 %.
- **Feed + fingerlings per kg fish move by 6 % or less** (Karnataka ₹71-79/kg fish).

**Model limits:** one at a time; water held at 28 °C in both markets; fish deaths added later the same day (see the fish deaths entry); plant growth follows the nitrate score in a straight line; most year-run values have no recorded range (10 % probe only). Counted cost only: transport, own labour, land and packaging are not included.

## 2026-12-05: Nitrogen balance over a year, 1 % feed against the feeding plan (scenario estimate, not validated)

Tags: #topic/nitrogen-cycle #topic/fish-growth-feed #topic/costs-economics #species/tilapia #species/basil #species/lettuce #market/india

New candidate year run `src/nitrogen_balance.py` and `scripts/nitrogen_balance_year.py` ([[Project/Approvals/Approval Batch 041|Approval Batch 041]]). It joins the engine's feed-to-TAN, raft nitrification, nitrate sinks, fish growth, feeding plan and plant uptake, with fish harvest and restock and plant replant. Day 60 matches the daily engine exactly (fish 109 g and 180 g). Answer note: [[Learnings/Nitrogen Balance|Nitrogen Balance]].

| Basil, 28 °C, pH 6.9 | Fish days 50-500 g | Fish kg/yr | Basil kg/yr | Feed g/m²/day | Max TAN mg/L |
|---|---:|---:|---:|---|---:|
| Starter unit, 1 %, one batch | 436 | 34 | 51 | 4-35 | 0.9 |
| Starter unit, plan, staggered | 156 | 94 | 117 | 26-42 | 1.0 |
| Balanced unit, plan, one batch | 156 | 223 | 230 | 29-188 | 9.8 |
| Balanced unit, plan, staggered | 156 | 222 | 222 | 62-100 | 2.5 |

- **The plan beats 1 %:** 2.3 fish cycles a year against 0.8, and 1.63 against 1.85 kg feed per kg fish gain. Feed and fingerlings cost ₹74-77 against ₹83-86 per kg fish in Karnataka.
- **The starter unit is short of nitrogen** with both rules: the feed per m² stays below the UVI band of 60-100 g.
- **One batch in a balanced unit overloads the raft before harvest** (up to 1.16 times capacity). At pH 7.5, free NH3 reaches 0.12 mg/L against the 0.08 warning. Four staggered tanks hold the feed inside the UVI band.
- **Plant size changes little:** the size-driven uptake curve moves output by about 1 %. The fish cycle, not the plant cycle, drives the swing.
- **Plants take 10-19 % of the TAN made,** inside the published 9-17 % (NITR_0012).

**Model limits:** pH, DO and temperature held; no mortality; restock the same day; residual N loss calibrated at UVI water per m²; money counts only feed, fingerlings and sale value.

## 2026-12-05: Feeding plan against the scenario ration (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/nitrogen-cycle #species/tilapia #species/basil #species/lettuce

New candidate feeding plan `src/feeding_schedule.py` ([[Project/Approvals/Approval Batch 039|Approval Batch 039]]). Tilapia ration = SRAC 282 size-table midpoint, capped at the growth model's intake capacity. Answer note: [[Learnings/Fish Feeding Schedule|Fish Feeding Schedule]].

- **UVI check: no change.** UVI 79 g for 168 days ends at 786 g at 28 °C and 793 g with UVI seasons, with the plan and with the size table alike (difference under 0.1 %; published 814 g). The plan cuts the ration only when appetite is lower than the table.
- **The game starts underfeed the fish against the plan.** Farm game, 100 tilapia of 80 g, 60 days, coupled units, Karnataka and Netherlands sites give the same numbers:

| Start, feed | Feed in 60 days | Fish weight day 60 | Nitrate day 60 | Harvest in 60 days | Free NH3 day 60 |
|---|---:|---:|---:|---:|---:|
| Basil, Normal (1 % body weight) | 5.6 kg | 109 g | 10.8 mg/L | 24.6 kg | 0.002 mg/L |
| Basil, Plan (2.25 % at 80 g) | 16.5 kg | 180 g | 18.5 mg/L | 28.2 kg | 0.006 mg/L |
| Lettuce, Normal | 5.6 kg | 110 g | 9.7 mg/L | 54.7 kg | 0.001 mg/L |
| Lettuce, Plan | 16.6 kg | 181 g | 18.5 mg/L | 63.4 kg | 0.005 mg/L |

- Plan feeding gives about 3 times more feed, about 65 % more fish weight and about 15 % more plant harvest in 60 days. No new problem card fires, and the "plants short of nitrate" card stays on in all runs.
- Limits: the motor model spreads oxygen use evenly over the day (no peak after meals), and the pump and aerator are sized on the first day's feed. Feed cost rises with the feed; cost per kg was not rerun.

## 2026-12-04: Fish life stages and tank moves (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/oxygen-water-quality #species/tilapia #species/common_carp

New candidate model `fish_stage_models.json` and `src/fish_stages.py` ([[Project/Approvals/Approval Batch 036|Approval Batch 036]]). It names the stage by weight, checks tank density against a limit, finds the move day, and gives fish O2 use by size and temperature. The daily snapshot now shows life stage, density, density limit and fish respiration; the game has a density problem card. Answer note: [[Learnings/Fish Life Stages|Fish Life Stages]].

| Run (tilapia, 28 °C, size-table feed, mid) | Model | Published |
|---|---:|---:|
| UVI grow-out 79 g to 814 g | 171 days, 62.9 kg/m³ | 168 days, 61.5 kg/m³ (FISH_0006) |
| UVI nursery 1 g to 50 g | 90 days | 84 days (FST_0006) |
| 50 g to 500 g | 156 days | 6-8 months at 25 °C (FST_0005) |

- **100 fish in a 2,000 L tank reach the 20 kg/m³ limit on day 140 at about 404 g.** A 500 g harvest needs about 2,500 L at that limit, so split or harvest first.
- **Fish respiration sits at or below the low end of the feed-based fish O2 share.** 50 g: about 10 g O2/kg fish/day against 10-20 g from feed; 500 g: 4.5 g against 5.6-11.3 g. The feed path also counts bacteria, so it stays the sizing path for aeration.
- **Carp has stages but no growth or O2 table,** so the model gives no move day or respiration for carp.

**Model limits:** fish count held (no mortality by stage); O2 above 400 g and above 30 °C holds the table edge; nursery density is per m² of floor only.

## 2026-12-04: Pumps and aerators on and off (scenario estimate, not validated)

Tags: #topic/oxygen-water-quality #topic/energy-climate #topic/components-design #species/tilapia #species/basil #market/india #market/netherlands

The daily engine can now size a water pump and an air pump or blower from the component catalog, run them by a schedule or a DO band, and step dissolved oxygen (DO) hour by hour. Model: candidate `motor_control_v0`, [[Project/Approvals/Approval Batch 037|Approval Batch 037]]. Run: coupled basil + tilapia (8 kg fish, 0.08 kg feed/day, 6,000 L, 28 °C), day 3. Motor watts are rated part power, not measured.

| Site parts, aerator rule | DO min, mid demand | DO min, high demand | Aerator hours | Pump + aerator kWh/day |
|---|---:|---:|---:|---:|
| NL (75 W pump, 175 W air pump), on 24 h | 7.6 | 6.8 | 24 | 6.0 |
| NL, DO control 5.0-5.5 mg/L | 5.0 | 4.9 | 0.9 | 2.0 |
| NL, off 20:00-06:00 | 3.0 | 0.5 | 14 | 4.3 |
| India (373 W pump, 1.5 kW blower), on 24 h | 7.6 | 7.2 | 24 | 45.0 |
| India, DO control 5.0-5.5 mg/L | 5.0 | 4.9 | 0.4 | 9.6 |
| India, off 20:00-06:00 | 3.1 | 0.9 | 14 | 30.0 |

- **Aerator off at night: DO falls below the tilapia floor (5.0 mg/L) for about 4.3 h each night.** At the high demand end it falls to 0.5-0.9 mg/L, near the 0.8 mg/L level where SRAC 282 says fish survive under 10 minutes. Night-off saves power but is the riskiest rule.
- **DO control saves most of the aerator power in a lightly stocked unit.** The catalog parts are far larger than this unit needs: the 1.5 kW Indian blower can deliver about 31 times the peak O2 rate (0.17 against 0.0056 kg O2/h). The parts, not the fish, set the power bill.
- **The Indian parts use about 7 times the Dutch power on 24 h** (45 against 6 kWh/day). The old fixture (80 W + 60 W, 24 h) was 3.4 kWh/day. A smaller blower or air pump for India is a cost lever; the catalog has none yet.
- **Pump off at night is worse than aerator off alone in the model.** The fish tank then holds the oxygen of 2,000 L, not 6,000 L.

**Model limits:**

- No surface re-aeration: with the aerator off, an open tank gains some oxygen from the air, so the real fall is slower.
- O2 use is spread evenly over 24 h from the feed. Fish O2 use by size and temperature (OWQ_0011) waits for the fish-stages work.
- Pump flow is rated at zero head (no pump curves in the catalog).
## 2026-12-04: Seedling nursery stage (scenario estimate, not validated)

Tags: #topic/plants-light #species/basil #species/lettuce #species/coriander #market/india

Ajit asked how long seedlings take to be ready for the beds, and how to measure it. The crop models started on transplant day. A nursery stage now sits before it (`src/nursery.py`, values in [[Project/Approvals/Approval Batch 038|Approval Batch 038]]). Procedure: [[Project/Seedling Nursery Guide|Seedling Nursery Guide]].

- **Days from sowing to transplant:** basil 14-21, lettuce 11-21, coriander 11-19. Seedling light explains most of the lettuce spread (Cornell: 11 days at full light, about 22 at half).
- **The nursery does not change yield per year.** It overlaps the bed cycle, so the bed is replanted on harvest day. Seed to first harvest gets longer: basil about 46 days, lettuce 42, coriander 36 (mid).
- **Seeding straight into the bed would cost bed cycles.** Mid case: lettuce 14.0 to 8.7 cycles a year (-38 %), coriander 17.8 to 10.3 (-42 %), basil 13.0 to 11.3 cuts (-14 %, because one planting gives 4 cuts). This is the value of a nursery.
- **Nursery tray area is small** for a 100 m² Karnataka raft unit (mid): basil 0.2 m² staggered / 1.1 m² one batch; lettuce 0.9 / 2.2 m²; coriander 3.2 / 5.4 m². Aisles not counted. Lettuce holds 42 % of a bed's plants in the nursery; Alabama Extension's rule of thumb is 50 %.
- **Basil trade-off:** large cells (32 per tray) gave about twice the plant mass of small cells (162) in Doty 2020, but need 5 times the tray area.
- **Context splits, not contradictions:** Ball's 4-6 week plug times are for retail plugs; FAO's basil at 4-5 true leaves is older than the raft trial's 2-3.
- **Gaps:** no sourced transplant height for any of the three crops; no true-leaf count for coriander; the FAO manual was read from a mirror; nursery cost (trays, light, heat mat) and nursery labour are not costed.
- **Farm game:** a Nursery spot shows when to sow the next tray and the readiness checks for the current one.

## 2026-12-04: Farm game v1: what play shows (scenario estimate, not validated)

Tags: #topic/ph-alkalinity #topic/nitrogen-cycle #topic/fish-growth-feed #topic/components-design #topic/costs-economics #species/tilapia #species/basil #species/lettuce #market/india #market/netherlands

The [farm game](https://claude.ai/artifact/6cZEHgsFLmEqiaFK4GNyCu) runs the daily engine in the browser (Pyodide). The player's actions change the real model state. Over 3 starts x 30 days the browser gives the same numbers as Python. These findings come from play runs of the same engine.

- **Base dosing off: pH leaves the tilapia range in about four weeks.** Coupled basil + tilapia, pH buffer on, dosing off from day 1: pH falls from 6.9 to below 6.5 on day 29 and to 6.0 by day 30. The second basil harvest is 8.2 kg against 16.2 kg for the first, because the basil pH score falls with the pH.
- **Double feed raises TAN to about 4.2 mg/L in 20 days**, but at pH 6.0 the free NH3 stays below the warning level. Low pH hides the ammonia risk and slows the biofilter.
- **Lettuce + tilapia: the fish are below their preferred water temperature from day 1.** The lettuce scenario holds water at 24.8 °C, against the tilapia preferred minimum of 27 °C. The fish eat less (temperature factor 0.86). This is the warm-water / cool-water conflict of [[Project/Water Temperature Targets|Water Temperature Targets]], now shown as a problem card.
- **Structure swaps (Karnataka basil + tilapia, coupled, mid cost per kg):** polyhouse + shade net ₹147, shade net house ₹146, fan-pad polyhouse ₹171 (water 229 L/kg against 102), existing space ₹137. Netherlands: Venlo glasshouse €36, existing space €18.

**Model limits this exposed:**

- A structure changes cost and fan-pad water only. It does not change yield, light or water temperature in the model. The shade net house looks as good as the polyhouse for this reason.
- Water temperature and dissolved oxygen are held at the scenario values each day, so heat, cold and low-oxygen problems cannot grow or shrink during play.
- The lettuce start has no pH buffer, so its pH and base dosing are placeholders.
- Carp, coriander, the no-fish unit and decoupled lettuce have no daily scenario. They have a build card only.

## 2026-12-04: Coriander and common carp added through data (scenario estimate, not validated)

Tags: #topic/costs-economics #topic/fish-growth-feed #topic/plants-light #species/coriander #species/common_carp #species/tilapia #species/basil #species/lettuce #market/india #market/netherlands

Ajit chose coriander and common carp as the third crop and second fish (2026-12-04). The test: can a new crop and fish enter through data only? Answer: almost. Three small code changes were needed, and each now makes the next species data-only. Values are candidates in [[Project/Approvals/Approval Batch 035|Approval Batch 035]]. Costs leave out transport, own labour, land and packaging.

**Code changes that were needed (findings):**

- The species list for tags and hub notes was typed into two scripts. It now comes from the species catalog (`vault_name`, `tag_keywords`).
- The fingerling price had one name for every fish, so carp would have taken the tilapia price without a warning. Each fish now has its own price (`<fish>_fingerling_price_each`); a missing one is a gap.
- The break-even view ran one fish per crop build. A `fish_options` list now runs every crop with every fish (a crop x fish grid), set in the run file only.

**Karnataka, mid case, ₹ per kg plant (coupled unit, cost / margin with fish sold):**

| Crop + fish | Cost per kg | Margin per kg, worst / mid / best |
|---|---:|---|
| Basil + tilapia | 147 | −25 / 106 / 256 |
| Basil + carp | 167 | −37 / 89 / 227 (pending carp price) |
| Lettuce + carp | 85 | −110 / 9 / 73 (pending carp price) |
| Coriander + tilapia | 175 | −213 / −18 / 121 (pending coriander price) |
| Coriander + carp | 199 | −234 / −39 / 95 (pending prices) |

"Pending" rows use the Batch 035 candidate prices in a preview run; the committed view shows them as price gaps until Ajit approves. Update 2026-12-04: Ajit approved Batch 035, and the committed view now gives the same "pending" numbers.

- **Carp costs more per kg than tilapia** in the same unit (basil +₹20/kg). Carp produce about 44-50 kg per m³ of tank a year against tilapia's 160, so the tanks are 3.4 times larger. The pump flow follows tank volume (fixed retention time), so pump electricity rises by about ₹47,000 a year. Cheaper fingerlings (₹1-4) save only about ₹13,000.
- **Carp sells for ₹80-140/kg in bulk** against tilapia's ₹60-154. With basil, carp must fetch about ₹92/kg (low basil price) for the coupled unit to cover cost, inside the band.
- **Coriander does not pay in the mid case in Karnataka.** The mandi price swings from about ₹13 to ₹116/kg in a year, and its yield is lower than basil (13-28 kg/m² a year against 23-25). The no-fish coriander unit costs ₹62/kg mid.
- **Netherlands: no score for the new rows.** Coriander has a Rungis price per bunch (€4.86 per 10) but no bunch weight. Carp has no Dutch market price; the only recent ex-farm price is Hungarian RAS carp at €5.06/kg (2024). Carp does not close the Dutch fish-price gap. Cost per kg mid: coriander + tilapia €20.9, coriander + carp €19.4.

**Model limits this exposed:**

- The no-fish unit's cost changes with the fish chosen (basil ₹52 → ₹72/kg), because the hydroponic baseline keeps the pump flow sized for the fish loop. This was a known gap; carp's larger tanks make it visible.
- Coriander has no light response, so the Netherlands coriander yield is not cut for winter light (basil's is). The NL coriander cost is too low until a light response exists.
- The coriander yield anchors are hydroponic. No aquaponic yield per m² was found.

## 2026-12-04: pH base with no alkalinity returns in the base case (scenario estimate, not validated)

Tags: #topic/ph-alkalinity #topic/costs-economics #species/basil #species/lettuce #species/tilapia #market/india

UQ-019 is closed (Ajit, 2026-12-04): the base case credits no alkalinity returns. The configurator mid case for pH base is now 210 g per kg feed (it was the range midpoint, about 110). The low-cost case keeps 11 g, the "all returns credited" upside. Mid case, ₹ per kg plant:

| Run | Before | After |
|---|---:|---:|
| Basil coupled | 137.0 | 147.1 |
| Basil decoupled | 121.7 | 130.0 |
| Lettuce coupled | 69.8 | 75.0 |
| Lettuce decoupled | 61.3 | 65.5 |

- **pH base costs about ₹1 (upside) to ₹21 (base case) per kg of basil** in the Karnataka coupled unit. The cost-levers run shows the upside as lever `ph_base_low_end`: −₹20.3 per kg basil at mid.
- **No break-even score changes.** The low-cost and high-cost cases were already at 11 and 210 g, so only the mid case moves. The Netherlands is unchanged: its base price is still a gap.
- **The no-fish unit is unchanged.** It buys no base for fish feed.

Meaning: the base case now buys the most base. A measured aquaponics alkalinity series, or the site water test in the real-farm phase, can only lower this cost.

## 2026-12-04: Fan-pad follows the structure; shade net by default in Karnataka (scenario estimate, not validated)

Tags: #topic/energy-climate #topic/costs-economics #topic/system-basics #species/basil #species/lettuce #species/tilapia #market/india

Built [[Project/Approvals/Approval Batch 032|Approval Batch 032]] C1-C4 (candidate values). Fan-pad electricity and pad water now count only with a fan-pad structure. The Karnataka runs use a naturally ventilated polyhouse plus a summer shade net (₹14-40/m², 5 years). Mid case:

| Run | Before | After |
|---|---:|---:|
| Basil coupled, ₹/kg | 159.67 | 137.00 |
| Basil decoupled, ₹/kg | about 140 | 121.66 |
| Lettuce coupled, ₹/kg | 81.38 | 69.80 |
| Basil with the fan-pad structure swap, ₹/kg | — | 160.73 (fan-pad build cost not annualised: life is a gap) |

- **The fan-pad swap more than doubles the water.** Pad water is 844 L/day (mid) for the 234 m² house at 7.1-8.6 h/day. The unit goes from 674 to 1,517 L/day, and from 102 to 229 L per kg basil.
- **Pad water rate:** 0.35-0.66 L/m² per running hour by month, 0.46 year mean (upper value: afternoon peak used for every hour). Air leaves the pads at about 21-24 °C.
- **The tilapia break-even price against the no-fish unit did not change.** Cooling applies to all three unit types alike.

## 2026-12-04: Fan-pad cooling cost and water in the Karnataka basil run (scenario estimate, not validated)

Tags: #topic/energy-climate #topic/costs-economics #species/basil #market/india

Run: `run.py configure_basil_dwc_karnataka` on main after PR #104, mid case. Research: [[Learnings/Cooling Options Compared|Cooling Options Compared]].

- **Fan-pad electricity is the third-largest cost: Rs 23.3 per kg basil, 14.6 % of counted cost.** The run counts it every day of the year (upper bound, HEAT_0010).
- **The run mixes two structures.** It builds a naturally ventilated polyhouse (Rs 9.7/kg) but pays fan-pad electricity. It counts no fan-pad build cost and no pad water.
- **Pad water would be large.** Our psychrometric arithmetic (8 cfm/ft², 85 % pad efficiency, GKVK Tmax and afternoon RH) gives 0.34-0.65 L per m² per running hour. For the 234 m² structure that is 80-150 L per hour, against 674 L/day for the whole unit today. The same method gives about 1 L/m²/h for Tucson, inside Sabeh's measured 0.5-1.4.
- **A shade net instead would cost about Rs 0.3-0.8/kg** (Rs 14-40/m², 5-year life). Proposed in [[Project/Approvals/Approval Batch 032|Approval Batch 032]] C1-C4; not built.

## 2026-12-04: Lettuce prices in the break-even view (scenario estimate, not validated)

Tags: #topic/costs-economics #species/lettuce #species/tilapia #market/india #market/netherlands

Lettuce now has sale prices in the break-even view ([[Project/Approvals/Approval Batch 034|Approval Batch 034]] B5-B7). India: B2B iceberg ₹25-81/kg (base case) and specialty growers ₹80-180/kg (upside). Netherlands: Rungis wholesaler price €0.78-0.91/head excl. BTW, the selling price of a wholesaler, so a grower gets less. The view turns the per-head price into a price per kg with the build's plants started and kg grown per year: every plant started is sold as one head. Lighter heads may not reach category I, so this flatters the Dutch margin. Lettuce, 100 m². Not counted: transport, own labour, land, packaging.

| Market | Unit | Cost per kg (low / mid / high) | Margin per kg, base (worst / mid / best) | Score | Upside score |
|---|---|---|---|---|---|
| Karnataka | coupled, bulk fish sold | ₹40 / 70 / 165 | −99 / 23 / 83 | depends | breaks even in every case |
| | decoupled, bulk fish sold | ₹29 / 61 / 163 | −100 / 25 / 79 | depends | breaks even in every case |
| | no fish | ₹12 / 25 / 63 | −38 / 28 / 70 | depends | breaks even in every case |
| Netherlands | coupled, no fish price | €4.6 / 8.3 / 19.6 | −10.1 / −3.2 / −0.9 | needs a fish price | — |
| | decoupled, no fish price | €3.0 / 6.9 / 18.5 | −9.6 / −2.7 / −0.6 | needs a fish price | — |
| | no fish | €1.8 / 4.0 / 10.4 | −1.5 / 0.2 / 0.6 | depends | — |

- **Karnataka lettuce at the iceberg B2B price pays in the mid case** in every unit type. The wide cost range comes from the two yield regimes (23.6-71.2 kg/m²/yr).
- **At the specialty price every Karnataka unit pays in every case.** The upside for coupled and decoupled also uses live fish sale.
- **In Karnataka, tilapia must fetch about ₹118-120/kg (mid case) at the lowest lettuce price** for the fish units to break even. That is inside the bulk band.
- **Dutch lettuce with fish does not pay without a fish price.** Tilapia would need about €7-10/kg (mid case). The no-fish unit is near break-even (€0.2/kg mid).

Meaning: lettuce can be a second base crop in Karnataka. In the Netherlands it pays only near break-even, and only without fish.

## 2026-12-04: Tilapia sales channels in the break-even view (scenario estimate, not validated)

Tags: #topic/costs-economics #species/basil #species/tilapia #market/india

The India tilapia sale price is now two channels, not one Rs 100-250/kg band ([[Project/Approvals/Approval Batch 034|Approval Batch 034]] B1-B3, C1, D1): bulk farm-gate Rs 60-154/kg is the base case, and live direct sale Rs 194-250/kg is the upside case. Both are GST nil. The break-even view scores the base case and shows the upside beside it. Karnataka basil (₹100-250), 100 m², after the shade-net default. Not counted: transport, own labour, land, packaging.

| Unit | Cost per kg basil (low / mid / high) | Margin per kg, bulk fish (worst / mid / best) | Score | Margin per kg, live fish | Upside score |
|---|---|---|---|---|---|
| Coupled | ₹114 / 137 / 167 | −25 / 116 / 256 | depends | 68 / 200 / 331 | breaks even in every case |
| Decoupled | ₹84 / 122 / 169 | −30 / 118 / 244 | depends | 57 / 188 / 293 | breaks even in every case |
| No fish | ₹34 / 53 / 75 | 26 / 122 / 216 | breaks even in every case | — | — |

- **At basil ₹100, tilapia must fetch about ₹51/kg (coupled) or ₹36/kg (decoupled), mid case.** Both are below the bulk band (₹60-154).
- **Only the worst case fails with bulk fish:** high cost, ₹100 basil and ₹60 fish. With live direct sale every case pays.
- **The no-fish unit now breaks even in every case.** The shade-net default lowered its cost.
- **The configurator's fish sales offset uses the base case** (bulk), so the Cost Levers and Fish Loop runs now use Rs 60-154/kg.
- The Netherlands has no tilapia sale channel (only benchmarks), so its score does not change.

Meaning: in Karnataka the base unit covers its counted cost at mid prices with fish sold in bulk. A live-sale channel removes the losing case, but it needs a buyer and costs time and transport (PRC_0003).

## 2026-12-04: Break-even view of the base unit (scenario estimate, not validated)

Tags: #topic/costs-economics #species/basil #species/lettuce #species/tilapia #market/india #market/netherlands

A new view sets the counted cost per kg of plant against the sale prices in canon, for each test market, crop and unit type (`scripts/break_even_view.py`, `run.bat break_even_view`). It is the "score" panel on the farm snapshot dashboard. Margin = plant price − cost per kg; with fish sold, the fish sales are set against the cost. Worst = high-cost case at the low prices; best = low-cost case at the high prices. Not counted: transport, own labour, land, packaging.

| Market, crop | Unit | Cost per kg plant (low / mid / high) | Margin per kg (worst / mid / best) | Score |
|---|---|---|---|---|
| Karnataka basil (₹100-250) | coupled, tilapia sold at ₹100-250 | ₹132 / 160 / 194 | −25 / 143 / 312 | depends |
| | decoupled, tilapia sold | ₹96 / 140 / 194 | −30 / 140 / 281 | depends |
| | no fish | ₹46 / 71 / 100 | −0.3 / 104 / 204 | depends |
| Netherlands basil (€7-9) | coupled, no fish price | €22.8 / 36.0 / 59.8 | −52.8 / −28.0 / −13.8 | needs a fish price |
| | decoupled, no fish price | €14.9 / 30.0 / 56.3 | −49.3 / −22.0 / −5.9 | needs a fish price |
| | no fish | €9.5 / 19.0 / 35.1 | −28.1 / −11.0 / −0.5 | does not break even |
| Lettuce, both markets | all | KA ₹16-192, NL €1.8-19.6 | — | price gap |

- **Karnataka basil pays in the mid case in every unit type.** It fails only when the high-cost case meets the low price (₹100).
- **In Karnataka, tilapia must fetch about ₹82/kg (coupled) or ₹67/kg (decoupled), mid case, at basil ₹100.** At basil ₹250 the plants alone cover the cost. The tilapia price is low confidence (Tier 3 listings, UQ-024).
- **The Netherlands does not pay on basil at €7-9.** Even the no-fish unit misses at the best end (−€0.5/kg). Tilapia would need about €18-20/kg (mid) for the coupled or decoupled unit to break even. There is no Dutch tilapia price.
- **Lettuce has no usable price per kg in either market.** India has none; the NL price is per head (Belgian auction, pending approval), and canon has no head mass to convert it.
- **No sale price records its VAT/GST basis.** Costs show with and without VAT; prices show as listed.

Meaning: the base unit can break even in Karnataka at mid prices; the Netherlands needs a higher-value channel, a fish price or lower cost. The next price research (tilapia farm-gate, lettuce per kg, VAT basis) moves the score most.

## 2026-12-04: Sale prices by channel against the fish-loop break-even (scenario estimate, not validated)

Tags: #topic/costs-economics #species/tilapia #species/lettuce #species/basil #market/india #market/netherlands

No new model run. The break-even tilapia prices from the decoupled and no-fish checks (2026-12-03) are set against the new price candidates (in [[Project/Approvals/Approval Batch 034|Approval Batch 034]]; see [[Learnings/Price Drivers|Price Drivers]]). Not counted: transport, own labour, land, packaging.

- **India, bulk farm-gate (Rs 60-154/kg):** the decoupled line (Rs 109 mid, 98-133) sits near the band midpoint (about Rs 107). The coupled line (Rs 124-167) sits in the top third or above it. In bulk, the fish loop pays only with a good price.
- **India, live direct sale (Rs 194-250/kg):** above both lines. The fish loop pays, but the channel needs buyers, live transport and the grower's time (not counted).
- **Netherlands:** the line (EUR 9.4 decoupled, EUR 10.2-10.5 coupled) is about 3x the frozen import floor (EUR 3.10-3.45) and about half the retail fillet price (EUR 19-25). No grower price is known, so the answer is open.

Meaning: the sales channel decides whether the fish pay, more than any cost lever. The break-even view should show the result per channel.

## 2026-12-03: Base dose rule replaces the 30 mg/L/day cap (scenario estimate, not validated)

Tags: #topic/ph-alkalinity #topic/nitrogen-cycle #topic/costs-economics #species/basil #species/lettuce #species/tilapia #market/india #market/netherlands

The carbonate buffer model now replaces each day's alkalinity loss in full and closes an existing pH gap over 3 days (candidate, [[Project/Approvals/Approval Batch 028|Approval Batch 028]]). The fixed 30 mg/L/day cap (no source) is gone. Not counted: transport, own labour, land, packaging.

- **pH and TAN now hold at real feed rates.** Decoupled check at the Karnataka build's feed per m² (35 days): fish-loop pH 6.9, TAN max 2.4 mg/L, coupled and decoupled. With the old cap: TAN max 232 mg/L.
- **Basil and lettuce at the UVI feed ratio**, buffer on, source water 120 mg/L, target pH 7.0 (35 days): pH 6.94-7.0; TAN max 2.2 mg/L basil, 1.6 mg/L lettuce. With the old cap, basil fell to pH 6.44 and TAN 12.5 mg/L. Lettuce did not reach the cap (lower feed).
- **Base use is about 190-210 g KOH + Ca(OH)₂ per kg feed** with nitrification only (no alkalinity returns). UVI records 11-12.5 g/kg. The gap is UQ-019 (which returns to credit), not the dose rule.
- **The UVI base check moves from 168-170 to 207-210 g/kg feed.** The old value was capped: pH ended at 6.7, below the 7.25 target. The validation score does not change (4 of 20 scored metrics fail, as before).
- **Cost (Karnataka, mid):** basil ₹157.7 → ₹159.8/kg; lettuce ₹80.5 → ₹81.6/kg; decoupled basil ₹138.5 → ₹140.3/kg. High-cost end: about +₹5/kg each. The Netherlands does not change: its KOH price is a gap.
- **The gap-spread days do not matter in the shipped runs.** They start at the target pH, so there is no gap to close. The value matters only for a unit that starts below target.

Meaning: the base dose no longer hides an ammonia rise at real feed rates. The cost of base is now set by UQ-019, not by a cap.

## 2026-12-04: Climate-driven transpiration (scenario estimate, not validated)

Tags: #topic/system-basics #topic/energy-climate #species/basil #species/lettuce #species/tilapia #market/india #market/netherlands

With a site climate (`site_models.climate`), transpiration is now crop factor × greenhouse factor × Hargreaves ET0 × grow area, month by month (`src/reference_et.py`, candidate, [[Project/Approvals/Approval Batch 031|Approval Batch 031]]). Inputs: latitude and monthly Tmin and Tmax only. Without a climate, the per-kg rate of Batch 030 stays.

| Site | Outdoor ET0, mean mm/day | Crop ET under cover, L/m²/day (basil) | Basil coupled, L/day (100 m²) | Share of system water/day | L/kg basil | L/kg both |
|---|---:|---:|---:|---:|---:|---:|
| Bengaluru | 4.5 (3.5-5.7 by month) | about 3.1 | 674 | 1.47 % | 102 | 59 |
| De Bilt | 2.1 (0.3-4.3 by month) | about 1.4 | 509 | 1.11 % | 148 | 62 |

- **Karnataka now matches the UVI figure.** 1.47 % a day against the measured 1-1.5 % at UVI, which is also a tropical site.
- **Lettuce lands near the measured per-kg values.** Transpiration is about 23 L/kg in Bengaluru and about 11 L/kg in De Bilt, against the measured 10-21 L/kg.
- **The no-fish unit's water now depends on the site.** Karnataka 30-53 L/kg basil, NL 21-64 L/kg.
- **Hargreaves likely overstates De Bilt.** FAO-56 says it overpredicts in humid air. A heated glasshouse in winter may transpire more than the method shows. Both are unchecked.
- **Cost moved by less than ₹2/kg** (Karnataka coupled ₹159.67 mid).
- **The daily snapshot does not use this yet.** Daily scenarios have no climate table.

Not counted: transport, own labour, land, packaging.

## 2026-12-03: Water balance in the configurator and the farm day snapshot (scenario estimate, not validated)

Tags: #topic/system-basics #topic/components-design #species/basil #species/lettuce #species/tilapia #market/india #market/netherlands

Make-up water now comes from a water balance (`src/water_balance.py`, candidate, [[Project/Approvals/Approval Batch 030|Approval Batch 030]]), not from 1.5 % of system water. Terms: transpiration (crop kg × L/kg fresh), fish-side evaporation, sludge water (feed × L/kg feed), hydroponic flush (no-fish unit and decoupled plant loop) and deliberate exchange (0 by default). Runs: `run.bat decoupled_basil_karnataka`, `fish_loop_basil_nl`, `configure_*`.

| Unit (basil, 100 m², mid) | L/day | Sludge share | L/kg basil | L/kg fish | L/kg both |
|---|---:|---:|---:|---:|---:|
| Coupled, Karnataka | 550 | 62 % | 83 | 114 | 48 |
| Decoupled, Karnataka | 612 | about 56 % | 76 | 126 | 48 |
| No fish, Karnataka | 244 | 0 | 30 | — | 30 |
| Coupled, NL | 462 | 74 % | 135 | 95 | 56 |
| Coupled lettuce, Karnataka | 569 | 60 % | 44 | 117 | 32 |

- **Sludge water is the biggest term** where fish are fed at the UVI ratio (80 g/m²/day). This matches Zhu 2024, where sludge was 40-48 % of the loss (WAT_0002). It rests on one pilot with a drum filter (low confidence).
- **The total is 1.0-1.2 % of system water a day,** under the old 1.5 % rule. The UVI-like check gives 0.8-1.4 %/day across cases, against the measured 1-1.5 %. The model has no tropical evaporation yet.
- **Water now follows the crop.** The NL unit buys less water than Karnataka because it grows less basil. Its L/kg is higher because the sludge water stays the same.
- **The no-fish unit uses about 30 L/kg basil,** close to published hydroponic figures for lettuce (10-21 L/kg). The coupled unit is 2-3 times higher per kg of basil, mostly because of sludge water.
- **Cost moved very little.** Karnataka coupled basil is ₹158.19/kg mid. The Swap Trade-offs base moved from ₹11.68 to ₹11.65/kg. Water is a small cost line.
- **Daily snapshot:** the basil fixture buys about 34 L/day, the lettuce fixture 41 L/day and the decoupled fixture 37 L/day. The scenario top-up input is 25 L/day.

Not counted: transport, own labour, land, packaging.

## 2026-12-03: Water use per kg from the configurator (scenario estimate, not validated)

Tags: #topic/system-basics #topic/components-design #species/basil #species/tilapia #market/india #market/netherlands

Run: `scripts/configure_system.py` builds from `runs/decoupled_basil_karnataka.json` and `runs/decoupled_basil_nl.json`, mid case, read by hand (no new script). Make-up water = system water × 1.5 %/day (catalog `makeup_water_fraction_per_day`). Compared with published figures in [[Learnings/Water Use Compared|Water Use Compared]].

| Unit | L/day | L/kg basil, Karnataka | L/kg basil, NL |
|---|---:|---:|---:|
| Coupled | 687 | 104 (60 per kg basil + fish) | 200 |
| Decoupled | 697 | 87 | 168 |
| No fish | 476 | 59 | 115 |

- **Water follows tank volume, not crop or climate.** All three units lose the same 1.5 % of their volume. The no-fish unit looks better only because it holds less water. NL looks worse only because its basil yield is lower.
- **The model is above the published aquaponic lettuce range.** Published: 10-38 L/kg lettuce (WAT_0001, 0008, 0012). Basil yields less per m² than lettuce, so a higher figure is expected, but no measured basil L/kg at commercial scale exists (gap).
- **Meaning:** the total (1-3 %/day) agrees with the evidence. The cause split does not exist yet. A water balance (transpiration, evaporation, sludge, exchange) is the proposed next step, pending Ajit's decision.

## 2026-12-03: Decoupled loop run day by day (scenario estimate, not validated)

Tags: #topic/system-basics #topic/ph-alkalinity #topic/nitrogen-cycle #topic/costs-economics #species/basil #species/tilapia #market/india

The daily simulation now runs a decoupled unit with two water loops (`system.loop_type: "decoupled"`, `src/decoupled_loop.py`). `scripts/decoupled_daily_check.py` (`run.bat decoupled_daily_basil`) runs the same basil raft unit for 35 days as coupled and as decoupled. Approvals in [[Project/Approvals/Approval Batch 027|Approval Batch 027]]. Not counted: transport, own labour, land, packaging.

- **The fish loop gets no plant alkalinity back.** Its plant-uptake return is 0 every day. At the model default (return 0) the base dose is the same in both units (615 g against 618 g in 35 days). With a return of 0.5 or 1.0 eq/mol N (UQ-019), the coupled dose falls; the decoupled dose does not. Decoupled then needs 29 % or 82 % more base.
- **The fixture is underfed.** The basil raft fixture feeds about 7 g/m²/day; the Karnataka build feeds 80. At 7 g the coupled loop runs short of nitrate (score falls to 0.43), so decoupled harvests ×1.39. Scaled to the build's feed per m², both units harvest the same (×1.00-1.01). The daily model has no hydroponic yield gain, so it does not test the yearly ×1.21.
- **Fish water gives most of the plant N at the build's feed per m².** With fish water in at 1.5 % of the plant loop per day, it gives 81-95 % of the plant N. At the fixture it gives 14 %; ×3 gives 38 %, ×10 gives 96 %. The yearly rule is 62.8 % (Monsees 2019, all salts).
- **The yearly ₹139/kg holds.** With each daily N share in place of the rule, Karnataka decoupled basil is ₹137.3-140.4/kg (mid), against ₹138.5 with the rule.
- **The base-dose safeguard binds at real feed rates.** At the build's feed per m², the small fish loop needs about 100 mg/L/day of alkalinity. The model caps dosing at 30 mg/L/day (no source). pH then falls to 6.3 and TAN climbs to 232 mg/L in the decoupled fish loop, and to 33 mg/L in the coupled unit. With the cap lifted, TAN stays below 2.4 mg/L and pH at 6.9. The base is then about 190 g of KOH + Ca(OH)₂ per kg feed in both units. This is a model artefact, not a fish-safety result.
- **Fish-loop nitrate-N** stays at 44-87 mg/L at the build's feed per m² (cap lifted).

Meaning: the cheaper decoupled design runs day by day, and the fertiliser saving is not the weak point. The next fix is the base-dose cap, which affects coupled units too.

## 2026-12-03: Lettuce crop cycle (scenario estimate, not validated)

Tags: #topic/plants-light #topic/nitrogen-cycle #topic/costs-economics #species/lettuce #species/tilapia #market/india #market/netherlands

Lettuce now runs a full crop cycle in the daily simulation, like basil. Anchor: 30 plants/m², 26 days transplant to harvest, 169 g heads, 5.07 kg/m² per harvest (Anderson et al. 2017, corroborated by SRAC 454 and Pantanella 2012). All values are candidates in [[Project/Approvals/Approval Batch 026|Approval Batch 026]]. Costs exclude transport, own labour, land and packaging.

- **Starter fixture (`lettuce_raft_crop_cycle`, 8 kg fish, about 7 g feed/m²/day), 52 days:** two harvests, 3.2 and 1.6 kg/m². Nitrate falls from 41 to 12 mg/L, below the 47 mg/L minimal spec, so growth slows. The fixture is underfed for a raft (UVI design 60-100 g/m²/day); basil in the same fixture also falls short of its anchor (1.4 of 2.0 kg/m²).
- **At 60 g feed/m²/day (`..._uvi_feed_ratio`):** 4.2 and 4.1 kg/m² per harvest (about 82 % of the anchor). Nitrate settles near 38 mg/L. With the pH buffer on, pH stays at 6.9 and the plant score stays at 1.0.
- **Configurator, 100 m², sized at the design feed ratio (80 g/m²/day):** one 26-day cycle gives 4.73 kg/m² (93 % of the anchor).
- **Cost per kg of lettuce, Karnataka polyhouse (₹, incl. GST as listed):** 47 / 80 / 186 (low cost / mid / high cost). At mid prices: ₹162 at the UVI leaf-lettuce yield (23.6 kg/m²/yr), ₹54 at the butterhead anchor yield (71.2 kg/m²/yr). Basil for comparison: ₹134-187/kg.
- **Cost per kg of lettuce, Netherlands glasshouse at 24/19 °C (€, incl. BTW):** 4.66 / 8.35 / 19.64. At mid prices: €16.8 (UVI yield) and €5.6 (anchor yield). Without BTW: €4.16 / 7.49 / 17.65.
- **Yield per year decides the lettuce cost.** The 3x span comes from two growing regimes (UVI leaf lettuce with no head mass, and dense butterhead), not from prices. One measured farm year of lettuce kg/m² would firm it.
- **Not modelled:** warm water (the Karnataka run keeps tilapia water at 27-29 °C, while the anchor grew at 24.8 °C), Dutch winter light for lettuce (no lettuce light response yet), culls and unsold heads.
- **Snapshot trust marks, lettuce day 28:** 15 modelled, 15 scenario input, 9 placeholder, 6 not modelled (starter lettuce: 8 / 14 / 13 / 10). Head mass is now modelled. Density and light factors now show as placeholders (they were wrongly marked modelled at a fixed 1.0).

## 2026-12-03: Daily pH swing in the daily simulation (scenario estimate, not validated)

Tags: #topic/ph-alkalinity #topic/oxygen-water-quality #species/basil #species/tilapia

The daily simulation now runs the candidate `diel_co2_ph_swing` model per loop each day, when the scenario turns it on (`water_chemistry.ph_swing`). The farm day snapshot shows the daily pH min and max, the swing, the CO2 peak per loop and an hourly pH band. Approvals in [[Project/Approvals/Approval Batch 025|Approval Batch 025]].

- **Basil raft cycle with the pH buffer on (6 m³, 0.08-0.09 kg feed/day, fed 08:00-20:00, alkalinity 120, pH 6.9, 28 °C), 28 days:** pH stays at 6.887-6.914 each day. The swing is 0-0.027 pH (0 in the flat-feeding case). This is about 0.014 kg feed per m³ per day, much less than the UVI-like loop (0.17), so the small swing matches the earlier finding that swing grows with feed per m³.
- **CO2 in that scenario is about 29.6 mg/L (peak about 29.7).** The scenario's start pair, pH 6.9 at alkalinity 120 mg/L, implies it. It is above the 20 mg/L guideline. This is context about the starter values, not a safety claim; the start pH and alkalinity are scenario inputs, not measurements.
- **Decoupled:** the fed fish loop swings; the plant loop has no feed, so its pH is held at the scenario value. The daily pH buffer still gives plant nitrate-uptake alkalinity back to the one water body, which a real decoupled fish loop does not get (gap in Batch 025).
- **Run time:** a 28-day snapshot still takes about 3 seconds.

## 2026-12-03: Save point 015 added models, but no daily value became modelled (scenario estimate, not validated)

Tags: #topic/system-basics #topic/ph-alkalinity #species/basil #species/lettuce #species/tilapia

The dashboard export compares save-point-014 with save-point-015 (`src/export_dashboard_data.py`).

- New: the model `diel_co2_ph_swing`, the modules `scripts/decoupled_loop_check.py`, `src/ph_swing.py` and `src/farm_day_snapshot.py`, and 6 truths (2 decoupled loop, 4 pH swing). Accepted truths went from 107 to 110. The catalog did not change (36 components and variants).
- No snapshot reading changed its trust mark. Basil day 35 stays at 17 modelled values, and the lettuce starter at 4.
- Why: the decoupled loop is a cost check, and the pH swing is report-only. Neither feeds the daily simulation yet.

Meaning: new models only improve the daily farm when they are wired into the daily step. The pH swing wiring (in progress) is the first candidate.

## 2026-12-03: How much of a simulated day is modelled (scenario estimate, not validated)

Tags: #topic/system-basics #topic/nitrogen-cycle #topic/ph-alkalinity #topic/fish-growth-feed #species/basil #species/lettuce #species/tilapia

The new farm day snapshot (`src/farm_day_snapshot.py`) marks each of 40 readings as modelled, scenario input, placeholder or not modelled. Counts on day 28:

| Scenario | Modelled | Scenario input | Placeholder | Not modelled |
|---|---|---|---|---|
| Basil raft crop cycle (and the UVI feed-ratio variant) | 17 | 15 | 7 | 1 |
| Starter tilapia + lettuce | 4 | 14 | 14 | 8 |

- The basil scenarios use the current models. Their gaps are nitrite, pH and alkalinity, base dose, fish mortality, standing plant biomass, fixture energy and fixture cost.
- No shipped scenario turns on the alkalinity buffer (`water_chemistry.model`). So pH drifts by the old placeholder rule in every run.
- The lettuce starter still runs the old placeholder paths: TAN, fish growth and plant uptake are placeholders, and it has no harvest calibration. Lettuce has no crop-cycle scenario on the current models yet.
- Water temperature and dissolved oxygen are held at the scenario value. The heat and oxygen models report demand only.

Meaning: before the game or a farm report shows lettuce, lettuce needs a crop-cycle scenario like the basil one.

## 2026-12-03: Decoupled fish and plant loops (scenario estimate, not validated)

Tags: #topic/costs-economics #topic/system-basics #topic/components-design #species/basil #species/tilapia #market/india #market/netherlands

New: any configurator build can be costed as decoupled aquaponics (`"system_type": "decoupled"`), and `scripts/decoupled_loop_check.py` (`run.bat decoupled_basil_karnataka`, `decoupled_basil_nl`) sets coupled, decoupled and no-fish units side by side. Details in [[Learnings/Decoupled Loop Check|Decoupled Loop Check]]. Not counted: transport, labour (same regime), land, packaging.

- **Karnataka:** basil ₹139/kg decoupled against ₹158 coupled (mid; ₹96-188). The whole gain is the plant-loop yield (×1.21). At equal yield, decoupled costs ₹10/kg more: a second pump (+₹15.7k/yr electricity), biofilter and top-up salts.
- **Tilapia break-even against no fish falls to ₹109/kg** (mid; ₹98-133), from ₹124-167 coupled, and no longer depends on the basil price.
- **Netherlands:** €30.04 against €36.09/kg basil (mid); tilapia break-even about €9.4/kg.
- **Leans:** unpriced sump, valve, dosing kit and plant-loop acid, and a higher fish-loop base need (no alkalinity give-back), push decoupled cost up; a full-flow second pump probably overstates it.

## 2026-12-03: Daily pH swing per loop (scenario estimate, not validated)

Tags: #topic/ph-alkalinity #topic/oxygen-water-quality #species/tilapia

New candidate model `diel_co2_ph_swing` (`src/ph_swing.py`, record in `data/knowledge/models/water_chemistry_models.json`). It spreads the daily-model CO2 over the hours of the day: fish, bacteria and nitrification make CO2 on a feeding profile, and aeration strips it at a first-order rate. The rate is back-calculated from the daily-mean CO2, so the daily mass balance does not change. pH each hour comes from the carbonate buffer. It takes one loop at a time, so a decoupled system can run it per loop. Approvals in [[Project/Approvals/Approval Batch 024|Approval Batch 024]].

- **UVI-like loop (111.2 m³, 19.3 kg feed/day fed 08:00-20:00, alkalinity 100, mean pH 7.2, 26 °C):** pH swings 0.13-0.23 per day across the six sensitivity cases (feeding peak 1.55 or 1.9, fish O2 low or high). pH is lowest at about 21:00-22:00, just after feeding ends, and highest at about 09:00. CO2 runs about 9-15.5 mg/L around a 12.3 mg/L mean.
- **Range check:** both UVI contexts stay inside the pH UVI measured (7.0-7.6 batch basil, 6.9-7.3 staggered basil) in every case. This is a plausibility check, not validation: UVI's ranges cover a season, not one day.
- **What sets the size:** at a fixed mean pH, the swing grows with feed per m³ (0.06-0.12 at 0.05 kg/m³/day, 0.16-0.23 at 0.17, 0.24-0.25 at 0.5). Alkalinity matters less, because the mean pH fixes the CO2-to-bicarbonate ratio. A loop at alkalinity 200 and mean pH 7.0 holds about 39 mg/L CO2 and peaks near 46-49 mg/L, above the 20 mg/L guideline (context, not a safety claim).
- **Feeding window:** a short window (08:00-12:00) moves the low pH to about 14:00-16:00 but does not change the size much.
- **Not in the model:** plant root CO2, algae (default 0, no sourced rate), zone splits inside a loop, and short pH steps from a large base dose. No measured hourly pH or CO2 series from an aquaponics loop was found to check the shape.

## 2026-12-03: Tilapia growth and ammonia; small-unit losses (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/nitrogen-cycle #species/tilapia

Research and model pass for UQ-023 (report: `data/sources/research_reports/markdown/Tilapia growth vs ammonia and nitrite in small units.md`; summary: [[Project/Fish Growth in Cool and Crowded Water|Fish Growth in Cool and Crowded Water]]). New candidate: un-ionised ammonia lowers how much tilapia can eat (f_NH3, low confidence). Approvals in [[Project/Approvals/Approval Batch 021|Approval Batch 021]].

- **Ammonia held all grow-out, one fish from 79 g, 28 °C, high table ration, 168 days:** end weight unchanged at 0.05 mg NH3-N/L, -7% at 0.1, -16% at 0.15, -39% at 0.3, -61% at 0.5 against clean water. The steep case gives -61% already at 0.1. A daily cut in appetite compounds over a long grow-out, so a held level matters much more than a short spike.
- **Shipped scenarios do not change:** 120-day runs end with NH3-N between 0.0011 and 0.041 mg/L, under the 0.068 mg/L no-effect level; outputs are identical apart from the new `fish_ammonia_factor` field.
- **Validation unchanged:** tuned against 13 of 16, held out 3 of 4 within 25%. Hadjeb's 3.0 and 4.5 kg/m3 tanks are still missed: their measured ammonia is under 0.002 mg NH3-N/L and nitrite under 0.08 mg/L, so neither explains the loss.
- **What is left for UQ-023:** a small-tank or social effect (a clean-water aquarium trial shows it at 2.6-6.5 kg/m3), CO2 at low pH, or uneaten feed. Not modelled.

## 2026-12-03: Do the fish earn their keep? No-fish hydroponic baseline (scenario estimate, not validated)

Tags: #topic/costs-economics #topic/nitrogen-cycle #topic/system-basics #species/basil #species/tilapia #market/netherlands #market/india

New: any configurator build can be costed without fish (`"system_type": "hydroponic_no_fish"`), buying the crop's nitrogen as fertiliser salts, and `scripts/fish_loop_check.py` (`run.bat fish_loop_basil_karnataka`, `fish_loop_basil_nl`) sets the two side by side. Details in [[Learnings/Fish Loop Check|Fish Loop Check]]. Not counted: transport, labour (same regime in both), land, packaging.

- **Karnataka:** the no-fish unit covers its counted cost at ₹73/kg of basil (mid; ₹47-102), against ₹158 for the aquaponic unit before fish sales. The fish loop pays only if tilapia sells for ₹124/kg or more with basil at ₹100 (₹167 with basil at ₹250; ₹97 if yields were equal). The candidate listings run ₹100-250, so the farm-gate tilapia price (UQ-024) decides it.
- **Netherlands:** the fish loop needs tilapia at about €10.2-10.5/kg (mid; €12.5 high case). The no-fish unit still costs €19/kg of basil, against €7-9, because heating dominates both.
- **Yield ratio is the biggest unknown:** from 1.07 to 1.54 (GM_0001 CI), the Karnataka break-even moves from ₹106 to ₹168 (basil ₹100).
- **Leans:** India blower and pump kept at aquaponic size and fish labour uncounted, both push the real break-even higher; unpriced micronutrients, acid and (NL) three salts push it a little lower.

## 2026-12-02: Cost levers toward break-even (scenario estimate, not validated)

Tags: #topic/costs-economics #topic/fish-growth-feed #topic/energy-climate #species/basil #species/tilapia #market/netherlands #market/india

New tool `scripts/cost_levers.py` (`run.bat levers_basil_karnataka`, `levers_basil_nl`) runs each lever alone, then stacks them. Details in [[Learnings/Cost Levers|Cost Levers]]. Not counted yet: transport, owner labour, land, packaging (farm-gate production cost only; transport comes with the logistics layer).

- **The fish were never credited.** The 100 m² unit makes about 1,770 kg of tilapia a year. Sold at ₹100-250/kg (candidate), it lowers Karnataka net cost per kg of basil from ₹158 to ₹30 mid (₹−61 to ₹118). With basil at ₹100, the unit covers its counted cost in the mid case once tilapia sells for ₹79/kg or more (₹126 in the high-cost case).
- **Karnataka, next biggest:** dropping fan-pad cooling −₹23, duckweed for 30% of the ration −₹16, aeration from oxygen demand −₹9 (but +₹74 in the high case), rainwater −₹8, hard-water pH −₹8, own fingerlings −₹6.5. All conditional. Feeding at 60 instead of 80 g/m²/day saves ₹19 alone but raises net cost once fish are sold, so the stack skips it.
- **Netherlands:** lights to the plateau DLI (−€16.2) and a heat pump (−€5.5 after lights) take mid from €36.09 to €14.38/kg; all levers €10.51. Still above €7-9; break-even would need tilapia at about €10/kg with basil at €7 (no Dutch farm-gate price found).
- **Tariff check:** KERC lists aquaculture under LT-5, so the cheaper LT-4(c) tariff is not a lever.

## 2026-12-02: Tilapia growth in cool, low-oxygen and crowded water (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #topic/oxygen-water-quality #species/tilapia

Research and model pass for UQ-021 and UQ-022 (summary: [[Project/Fish Growth in Cool and Crowded Water|Fish Growth in Cool and Crowded Water]]; report: `data/sources/research_reports/markdown/Tilapia growth in cool, low-oxygen and crowded water.md`). New candidate: low dissolved oxygen lowers how much tilapia can eat (f_DO). No crowding term. Approvals in [[Project/Approvals/Approval Batch 017|Approval Batch 017]].

- **Low DO, one fish from 79 g, 28 °C, high table ration, 168 days:** end weight -11% at 5 mg/L, -32% at 4 mg/L, -50% at 3 mg/L against 6 mg/L. FCR on feed offered rises from 1.58 to 1.86 (4 mg/L) and 2.12 (3 mg/L) because the extra feed is not eaten. Big fish need more oxygen: f_DO at 4 mg/L is 1.0 for a 50 g fish and 0.85 for a 300 g fish.
- **Shipped scenarios do not change:** they hold DO at 5.5 mg/L, at or above the threshold for every fish size.
- **Validation unchanged:** tuned against 13 of 16, held out 3 of 4 within 25%. Hadjeb's 3.0 and 4.5 kg/m3 tanks (DO 4.7 and 3.95 mg/L) are still missed by +53% and +91% on weight: their DO is above the threshold for 20-57 g fish, so neither DO nor crowding explains them (new ticket UQ-023, water quality per fish).
- **Subramanian (22 °C) is explained by trial length:** spreading its printed feed over the three 3-month phases the paper describes (about 274 days) instead of the derived 140 days puts the unchanged model within 25% on all three rations (+17%, +6%, -11%). The appetite cap stays.

## 2026-12-02: What each location factor adds to cost per kg (scenario estimate, not validated)

Tags: #topic/costs-economics #topic/energy-climate #topic/oxygen-water-quality #species/basil #species/tilapia #market/netherlands #market/india

New hub: [[Learnings/Location Factors|Location Factors]]. It reads the two 100 m² tilapia + basil raft runs (`run.bat configure_basil_dwc_nl`, `configure_basil_dwc_karnataka`) by location factor. Owner labour is not costed, and land, packaging and logistics are left out.

- **Altitude (Karnataka, aeration costed from the oxygen balance):** 920 m instead of sea level raises aeration from ₹11.7 to ₹17.0 per kg of basil. Mid cost per kg goes from ₹143.3 to ₹148.6 (+3.7%), low from ₹113.9 to ₹115.3, and high from ₹223 to ₹261 (+17%). In the Netherlands, moving the same build to 920 m would take mid from €33.90 to €34.44. The shipped runs still cost aeration from rated power, so altitude does not change their totals (Batch 013 B4 not approved).
- **What each site pays for (mid):** Netherlands unlit €36.09/kg, of which heating gas is €20.16 (56%), and the light limit halves output. Karnataka ₹157.7/kg, of which electricity is ₹62.3 (40%: aeration ₹26.1, fan-pad ₹23.3, water pump ₹13.0), pH base ₹9.1, water ₹8.2 and the polyhouse ₹9.7.
- **Subsidies move cost per kg little:** all Karnataka build costs are ₹15.9/kg, so a 75% grant on every part would cut at most about ₹11.9 (8%). Their value is in the cash needed up front.
- **Against the approved price bands:** Karnataka counted cost ₹134 / 158 / 187 against ₹100-250. It clears only in the upper part of the band, and only before labour, land and packaging. Netherlands counted cost (€22.84-59.84 unlit, €17.36-29.50 lit to 80% of plateau) is above the €7-9 band in every case.

## 2026-12-02: Oxygen balance and aeration energy (scenario estimate, not validated)

Tags: #topic/oxygen-water-quality #topic/components-design #topic/energy-climate #species/tilapia #market/netherlands #market/india

A candidate oxygen model is in (`src/oxygen_aeration.py`, canon `data/knowledge/models/oxygen_aeration_models.json`, approved for scenario use in Batch 013). Oxygen demand = feed × (fish 0.25-0.5 + nitrifiers 0.12 + heterotrophs 0.13-0.5 kg O2/kg feed), so 0.50-1.12 kg O2 per kg feed. Aeration kWh = demand ÷ (diffused-air SAE 0.6-1.8 kg O2/kWh × a field factor for water temperature, saturation at the site's elevation and the 5.0 mg/L DO held). Saturation uses the USGS Benson & Krause equations (checked to 0.001 mg/L). The field factor gives 0.52 at Boyd's pond conditions, inside his 40-60% field rule. In the configurator it is opt-in (`site_models.oxygen_balance`) and, in the two shipped runs, reported beside the aeration parts without changing cost.

- **Aeration energy per kg of feed (mid case, water held at 27-29 °C):** about 2.0 kWh at sea level and 2.8-3.1 kWh at 920 m. The range from the best to the worst ends is wide on purpose: 0.7 to 10 kWh at sea level, 0.9 to 16 at 920 m. The low end of SAE, alpha and DO headroom stacks in the worst case.
- **Warm water and altitude compound.** At 32 °C and 920 m, saturation is 6.5 mg/L, so holding 5.0 leaves 1.5 mg/L of driving force and the mid case needs 3.6 kWh per kg feed, against 1.7 at 20 °C and sea level (about 2.1 times). The Dutch greenhouse is the easy case for oxygen; the Bengaluru case is the hard one.
- **The shipped builds (8 kg feed/day, 100 m² basil raft):** demand 4.0-9.0 kg O2/day. Netherlands: the SRAC air rule with 11 Hailea pumps draws about 16,900 kWh/yr; the oxygen balance says about 5,900 (range 2,000-29,200). Karnataka: the single 1.5 kW blower draws 13,140 kWh/yr; the oxygen balance says about 8,600 (range 2,800-46,400). Used for cost (`apply_to_aeration_energy`), mid cost per kg of basil falls about 6% in both markets (NL €36.1 to €33.9; Karnataka ₹157.7 to ₹148.6), but the high case rises.
- **What it means for the sim:** the air-flow rule of thumb and the oxygen balance agree within a factor of about 3, and the part sizes, not oxygen, set today's aeration bill. Before using the oxygen balance for cost, the evidence needs SAE for airstones in tanks under 0.9 m, an aquaponics-water alpha, plant-root oxygen demand and one measured aeration kWh from a working system. Bengaluru's elevation (920 m) is a Tier 3 candidate. This is not aeration adequacy, oxygen-transfer capacity or total oxygen demand.

## 2026-12-02: New held-out farms: warm climate, India and basil (scenario estimate, not validated)

Tags: #topic/published-systems #topic/fish-growth-feed #topic/plants-light #species/tilapia #species/basil #species/lettuce #market/india

Searched for farms the model was never tuned to, in warm climates, in India and with basil. Scored on the Batch 010 fish model (appetite cap and upkeep); nothing was changed for these farms. The old Batch 003 rule is shown in brackets for comparison.

- **Held-out score: 3 of 4 within 25%.** Two new scored farms:
  - **Hadjeb et al. 2026, Algeria** (greenhouse NFT, Nile tilapia + lettuce, 28 °C; Tier 2, medium confidence). Low stocking density: end weight 55.0 vs 57.2 g (-4%; old rule -6%), FCR 1.65 vs 1.54 (+7%; old +10%). The model works in warm water at a normal ration.
  - **Solanki et al. 2023, ICAR-CIFE Rohtak, India** (GIFT tilapia in clear-water tanks, 24.4 °C; Tier 2, medium; **fish module only, not aquaponics**). End weight 26.5 vs 31.4 g (-15%; old rule -37%), FCR 1.62 vs 1.28 (+26%, just outside; old +60%). The Batch 010 change roughly halves the miss on this independent Indian farm, which supports it out of sample.
- **Crowding and low oxygen are not in the model.** Hadjeb's fish at 3.0 and 4.5 kg/m³ (DO 4.7 and 3.95 mg/L) ended at 36 and 29 g with FCR 2.4 and 5.2; the model gives about 55 g and 1.65 for all three. Reported, not scored. New ticket UQ-022.
- **Reported, not scored (data problems):** Hundley 2018 (Brazil, 20.4 °C) printed growth that implies FCR near 1 in cool water, which no Tier 1 source supports (model -59%; old -76%). Espinosa-Moya 2018 (Mexico) printed FCR 1.41 with a ration and production that don't agree with it (model FCR +57%).
- **Basil: no farm could be scored.** None of the three usable basil papers measured light, and light drives the basil model. Reported as "the light level the model would need":
  - **Harika et al. 2023, ICAR-CIFE Mumbai, India** (the only Indian basil aquaponics yield found; pangasius, NFT, natural light, Nov to Feb): 0.73 to 1.02 kg/m² of leaves over 90 days, if the printed yield is per 12-plant unit (the paper doesn't say). The model matches at a DLI of about 5 mol/m²/day.
  - **Fernández-Cabanás et al. 2020, UC Davis greenhouse** (decoupled, sunlight only, 67 plants/m², 35 days): 0.94 kg/m². The model matches at a DLI of about 7. If that greenhouse got much more light (not measured), the model overpredicts young basil, as it did for Knaus.
  - **Howell and Askarian 2026, Texas indoor** printed per-plant growth that the measured light (about 4 mol/m²/day) cannot supply, so it is not usable.
- **What it means for the sim:** warm-water fish growth holds up on the two clean held-out farms, including one in India; crowding, low oxygen and every basil yield remain unchecked out of sample. A basil farm with measured light (DLI) is still the most valuable missing check. Ten more sources were screened and rejected (list in the observations file).

## 2026-12-01: Fish growth now limited by appetite and upkeep (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #species/tilapia

The fish model changed (candidate, pending Batch 010). Before, cool water made fish convert feed worse (FCR = 1.7 / temperature factor), and every gram of feed converted at the same rate. Now **cool water lowers how much a fish can eat** (appetite = the SRAC 282 feeding table's upper end × the temperature factor), **a fixed upkeep is paid first** (1.4 g feed per kg^0.8 per day at 28 °C, lower in cool water), and the rest converts at 1.5 g feed per g gain. Sources: FAO bioenergetic model for Nile tilapia, Schrama 2012, Konnert 2022, Mirea 2013, Hamed 2024 (truths FISH_0010 to FISH_0012). The old rule is kept as a sensitivity case.

- **Tuned farms still pass:** Knaus fish -7% (FCR +18%), Savidov 576 g (inside 500 to 640 g), Khater both feed levels inside the published range. UVI grow-out at the mid feeding rate: 793 g vs 814 g (-3%).
- **The UAE farm (Subramanian 2025) is still 3 of 6, but the misses moved.** Middle ration now passes (gain -12%, FCR +13%). Low ration: gain +26%. High ration: gain -37%, FCR +59% (was -30% and +43%). The high ration is 7.65 g feed per fish per day, about 9% of body weight at stocking and 3% on average at 22 °C; no other source lets tilapia eat that much at 22 °C, so the model leaves about 40% of it uneaten. Without the appetite cap the farm fits (gain +32%, +18%, +3%), so the whole miss is the question "how much do tilapia eat in cool water?" (new ticket UQ-021; Ajit chose to keep the cap, 2026-12-02).
- **This farm now counts as "tuned against"** (it prompted the change), so there is no held-out farm until new ones are added. In-sample: 13 of 16 within 25%.
- **What it means:** at fixed feeding in warm water the change is small (the shipped basil scenarios move by about 2% in fish weight). The cap matters for unheated Dutch water and any scenario that feeds more than fish can eat: the model now reports that feed as uneaten (it still adds nitrogen to the water).

## 2026-12-01: First held-out check, tilapia growth on a farm the model never saw (scenario estimate, not validated)

Tags: #topic/published-systems #topic/fish-growth-feed #species/tilapia

Until now every validation farm (Knaus, Savidov, Khater) was also used to adjust the model, so "0 of 10 off by more than 25%" is an in-sample score: it shows the model can be fitted, not that it predicts. The report now splits the score into **tuned against** and **held out**. The first held-out farm is Subramanian et al. 2025 (UAE greenhouse, Nile tilapia + lettuce rafts, three feed rations, 22.2 to 22.6 °C; Tier 2, low confidence, tables read through a fetch summary). Nothing in the model was changed for it.

- **Held-out score: 3 of 6 within 25%.** At the low ration the model is close (gain -9%, FCR +10%). At the high ration it is well off: gain -30% (478 vs 683 g per fish) and FCR +43% (2.39 vs 1.67). Gain and FCR come from the same feed numbers, so this is really 3 independent checks, of which 1 passes cleanly.
- **Why it misses: two simple rules, both too simple.** (1) The model makes cool water worsen feed conversion (FCR = 1.7 / temperature factor). This farm converted feed at 1.67 at 22.6 °C, normal for warm water. If cool water only lowers how much fish eat, the high-ration gain is within 2%. That leans one way on the open question UQ-017. (2) The model converts every gram of feed at one rate. This farm shows that is wrong: FCR was 2.25, 1.95 and 1.67 from low to high ration, because a fixed share of feed goes to upkeep (about 130 g per fish over the trial; extra feed converted at about 1.5). New ticket UQ-020.
- **What it means for the sim:** fish growth and feed cost per kg of fish are least reliable in cool water and at low feeding, which is exactly the Netherlands case without heating. Warm-water results (India, heated NL) are not affected by this finding.
- **Not changed yet:** one low-confidence source is not enough to change the model. The fix needs a sourced tilapia upkeep ration by size and temperature, and the paper's tables checked by hand.
- **Still not scorable:** lettuce yield (no lettuce yield model) and this farm's ammonia and nitrate (the paper does not say whether they are as N).

## 2026-12-01: Cost per kg with and without VAT (scenario estimate, not validated)

Tags: #topic/costs-economics #species/basil #market/netherlands #market/india

Every price in the catalog now carries a tax tag: whether VAT/GST is in the listed price, at what rate, and where the rate comes from. The configurator reports cost per kg both ways: with VAT (a buyer who can't reclaim it) and without VAT (a VAT-registered farm that reclaims it). Prices whose VAT basis isn't recorded are used as listed and named in the output, never guessed.

- **Netherlands, 100 m² unlit:** €22.84 / 36.09 / 59.84 per kg with VAT, **€20.16 / 31.91 / 52.90 without VAT** (about 12% lower). Six prices still have an unknown basis and are used as listed: fingerlings, fish feed, the glasshouse, the air pump, the XPS rafts and the trough walls. Fingerlings and feed are the big ones, so the true without-VAT figure is a little lower still.
- **Karnataka:** no change yet. No Indian price in the catalog records its GST basis and rate (except one inverter), so both views equal the listed prices, with 12 to 14 prices flagged.
- The tags make room for comparing tax treatment, and later subsidies, across markets: a subsidy would be a separate tag, not folded into the VAT rate.

## 2026-12-01: Which prices are worth firming up (scenario estimate, not validated)

Tags: #topic/costs-economics #species/basil #market/netherlands #market/india

Reran `scripts/cost_sensitivity.py` on the 100 m² tilapia + basil DWC builds: Netherlands unlit (mid €36.09/kg), Netherlands lit to DLI 13.2 (mid €23.18/kg) and Karnataka (mid ₹169.19/kg). Owner labour not costed.

- **The weak part prices don't matter much.** 43 of the 50 catalog parts have a single-listing or low-confidence price, but all build costs together are only 4% of cost per kg in the Netherlands and 9 to 10% in Karnataka. The largest single part is the glasshouse or polyhouse (0.4 to 1.1% swing). Firming them up would barely move results, so they stay weak on purpose.
- **The prices that matter are running prices.** Netherlands: fingerlings (8 to 9% swing), fish feed (4 to 5%), gas (4 to 5%), electricity (1.5% at its narrow range, but 18% of cost once lights are on). Karnataka: electricity tariff (28%), water (4%), KOH base (2%), feed (1.4%).
- **Karnataka electricity is now pinned to a tariff category.** The KERC 2025 schedule lists aquaculture and greenhouses under LT-5 (industrial): ₹4.40 per kWh for FY2026-27, ₹5.20 after the March 2026 review order (candidate, Batch 008). That replaces the old ₹3.45 to ₹7.10 guess between nursery and commercial tariffs. Both were approved in Batch 008 (2026-12-01) and are now the Karnataka defaults (water in a Karnataka-only slot, so other Indian states keep the Chennai value). With Bengaluru's own water tariff (₹60 to ₹99/kL non-domestic) in place of the Chennai proxy, Karnataka cost per kg goes from ₹126 / 169 / 221 (low / mid / high) to **₹134 / 158 / 187**, and the electricity swing drops from 28% to 7% (`run.bat configure_basil_dwc_karnataka`). Fan-pad cooling at the new tariff is ₹201 to ₹285 per m² a year (was ₹157 to ₹389). The LT-5 fixed charge (₹150 per HP per month) is still not counted.
- **Netherlands gas and electricity values are confirmed but sit on the wrong basis.** CBS confirms €1.34 to €1.45/m³ gas and €0.24 to €0.26/kWh, but both are for much larger users than a 100 m² farm, and both include 21% VAT that a VAT-registered farm reclaims. Left unchanged pending Ajit's call on the VAT basis.
- **Netherlands fingerling and feed prices could not be firmed up from public pages.** They need a supplier quote.
- **Next biggest non-price levers** (not prices, so out of scope here): the basil feeding-rate design choice (19 to 23% swing), pH base dose (UQ-019, 10% in Karnataka) and the UVI land-to-grow-area ratio (about 5% per 10% in the Netherlands, no range).
- **Tool gap:** the sensitivity report doesn't vary the grow-light fixture's price or lifetime, because lights are chosen through `site_models.supplemental_lighting` rather than as a component.

## 2026-11-30: Light lost between the lamps and the crop (scenario estimate, not validated)

Tags: #topic/plants-light #topic/energy-climate #species/basil #market/netherlands

The grow-light model now counts only the share of lamp photons that lands on the growing area: candidate design rule `lamp_photon_utilisation_fraction` 0.86 to 0.91 (truth SLM_0005, low confidence; 0.86 in the high-cost case, 0.91 in the low-cost case). Fixtures and lamp electricity are sized on canopy light ÷ utilisation; yield is unchanged. Rerun of `run.bat lighting_basil_nl` (100 m² NL basil, Lumatek 600 W), mid case:

- **Full top-up (DLI 16.5):** 16 fixtures instead of 14, lamp power 29,500 kWh/yr instead of 26,100 (+13%), cost per kg €22.08 instead of €21.69 (+1.8%; range €17.03 to €27.91, was €16.84 to €27.22). With the lamp heat credit, €19.87 instead of €19.73.
- **80% of plateau (DLI 13.2):** €23.18/kg instead of €22.89; the extra kg in the 40 to 80% band now costs €4.3 to €5.9 (was €4.0 to €5.3).
- **Switch-on tariff falls by about 12%.** Each mol at the canopy now needs 0.108 kWh (was 0.096). In the steep DLI 5.5 to 12.9 band the lights cover their running cost at the €7 to €9 basil price up to €0.34 to €0.56/kWh (was €0.39 to €0.63). By month, October to March stay worth it up to about €0.26 to €0.28/kWh at the €7 price (was about €0.30); June stops paying above €0.16/kWh (was €0.18).
- **The conclusions hold:** lights still lower cost per kg in every lit case, and the switch-on point (natural DLI below about 13) does not move. Lamp ageing and dirt (up to 10 to 15% each, Runkle 2018, HPS) are still not counted.

## 2026-11-30: When grow lights pay, and how much (scenario estimate, not validated)

Tags: #topic/plants-light #topic/energy-climate #topic/costs-economics #species/basil #market/netherlands

New: grow lights as a site model (`site_models.supplemental_lighting` in `scripts/configure_system.py`) with a switch-on rule (lights run in months whose natural inside DLI is below a threshold) and a supplement level (fill a share of the shortfall to a target DLI). `scripts/lighting_sweep.py` (`run.bat lighting_basil_nl`) sweeps it on the 100 m² NL basil build, Lumatek 600 W LED (2.9 µmol/J), at most 18 lamp hours a day, owner labour not costed. Mid case unless stated. Lamp photons are counted like sunlight on the basil DLI curve; a basil trial (SLM_0004) found some lit treatments yielded less than unlit, so real gains may be smaller.

- **Lights pay for themselves on cost per kg in every lit case.** Unlit: 1,252 kg/yr at €36.09/kg (€22.84 to €59.84). Topping every month up to the basil plateau (DLI 16.5) needs 14 fixtures (about €8,900, 236 µmol/m²/s) and 26,100 kWh/yr, gives 2,420 kg/yr and €21.69/kg (€16.84 to €27.22). Counting lamp heat against heating gas, €19.73/kg (€15.63 to €24.34). Heating is fixed per m², so more kg spreads it thinner.
- **When to switch on: natural DLI below about 13 mol/m²/d.** One more mol of lamp light costs about €0.026 (power + lamp wear). It is worth most where the basil curve is steep: from DLI 5.5 to 12.9 each extra kg costs €3.7 to €4.6 in running cost, which stays under the €7 to €9 basil price up to a tariff of about €0.39 to €0.63/kWh. Above 12.9 the curve flattens and the extra kg costs about €10, above the price, unless lamp heat replaces gas (then about €3.3).
- **How much: a small supplement is wasted.** Topping up to less than 40% of the plateau (DLI 6.6) adds little yield (marginal €14 to €25 per extra kg). The 40 to 80% band (DLI 6.6 to 13.2) adds the most kg per euro (€4.0 to €5.3 per extra kg, fixtures included). Topping up to 80% of plateau gets 2,186 kg (90% of the full-light yield) at €22.89/kg; the last 20% costs about €10.5 per extra kg.
- **Filling half the shortfall** to DLI 16.5 gives 1,932 kg and €25.28/kg, with lamps supplying 16 to 41% of the crop's yearly light.
- **By month** (full top-up, no heat credit): September to April each extra kg costs €5.5 to €6.5; May to July €8.2 to €9.3. At the €7/kg low price, June lighting stops paying above a tariff of about €0.18/kWh; October to March stay worth it up to about €0.30/kWh.
- **Karnataka not run**: Bengaluru radiation and the polyhouse's light transmission are missing, so there is no natural DLI to top up.

| Supplement (top up to % of plateau DLI 16.5) | kg/yr | Fixtures | Lamp kWh/yr | Cost per kg mid (low to high) | Cost per extra kg |
|---|---:|---:|---:|---|---:|
| 0% (unlit) | 1,252 | 0 | 0 | €36.09 (22.84 to 59.84) | |
| 40% (DLI 6.6) | 1,420 | 5 | 4,630 | €32.78 (21.80 to 49.99) | €5.00 |
| 60% (DLI 9.9) | 1,792 | 8 | 10,015 | €26.81 (19.16 to 37.07) | €4.13 |
| 80% (DLI 13.2) | 2,186 | 11 | 17,201 | €22.89 (17.36 to 29.50) | €5.27 |
| 100% (DLI 16.5) | 2,420 | 14 | 26,085 | €21.69 (16.84 to 27.22) | €10.53 |

## 2026-11-30: Site models wired into the cost tool (scenario estimate, not validated)

Tags: #topic/energy-climate #topic/costs-economics #topic/ph-alkalinity #species/basil #market/netherlands #market/india

`scripts/configure_system.py` now takes a `site_models` block. The 100 m² tilapia + basil DWC runs (`run.bat configure_basil_dwc_nl` and `configure_basil_dwc_karnataka`) turn them on. Owner labour is not costed in either.

- **Dutch light matters more than Dutch heat.** Without grow lights, inside DLI falls to about 1 to 3 mol/m²/d from November to January (De Bilt radiation × 1.96 to 2.02 mol/MJ × 35 to 70% cover transmission), so the year-average light factor on the UVI yield is 0.38 to 0.65. Mid-case basil output falls from 2,420 to about 1,250 kg/yr.
- **The basil heat model raises heating by about 2.6 times.** With a night screen at 24 to 26 °C the model gives 66.6 to 87.9 m³ gas/m²/yr instead of the sweet-pepper 21 to 30. That alone takes NL from €11.68 to €18.67/kg (mid). With the light limit too, it reaches €36.09/kg (range €22.84 to €59.84), and heating is 56% of counted cost.
- **Karnataka cooling and pH base add about a quarter.** Fan-pad electricity run every day (an upper bound) adds ₹25.6/kg mid. pH base at the UQ-019 range (11 to 168 g per kg feed, priced as KOH) adds ₹0.9 (low-cost case) to ₹20.8/kg (high-cost case), ₹9.1 mid. Karnataka moves from ₹134.46 to ₹169.19/kg (range ₹126 to ₹221).
- **Still left out:** Bengaluru radiation (so no light limit there), fan-pad hardware, boiler and heating installation, the NL base price, and acid for hard borewell water.

| Run (cost per kg basil) | Low cost | Mid | High cost |
|---|---|---|---|
| NL before | €9.15 | €11.68 | €14.55 |
| NL + heat model | €14.87 | €18.67 | €22.97 |
| NL + light limit | €14.06 | €22.58 | €37.91 |
| NL all site models | €22.84 | €36.09 | €59.84 |
| Karnataka before | ₹110.41 | ₹134.46 | ₹160.91 |
| Karnataka + cooling | ₹125.14 | ₹160.06 | ₹199.78 |
| Karnataka + pH base | ₹111.31 | ₹143.59 | ₹181.66 |
| Karnataka all site models | ₹126.04 | ₹169.19 | ₹220.53 |

## 2026-11-30: Which inputs move basil cost per kg (scenario estimate, not validated)

Tags: #topic/costs-economics #species/basil #market/netherlands #market/india

New tool: `scripts/cost_sensitivity.py` (`run.bat sensitivity_basil_nl` / `sensitivity_basil_karnataka`). It holds every input at the middle of its range, moves one input at a time to its own low and high, and re-runs the configurator. Swing = change in mid-case cost per kg, as a share of the mid case. Builds: 100 m² tilapia + basil DWC, owner-operated (labour not costed). One-at-a-time swings ignore interactions and are not a probability range.

**Netherlands glasshouse, mid case €11.68/kg** (running 79%, electricity 15%, build 6%)

| # | Input (range) | € per kg, low to high | Swing | Flags |
|---|---|---|---:|---|
| 1 | Basil feeding-rate ratio (60 to 100 g feed per m² per day) | 9.75 to 13.69 | 34% | design choice |
| 2 | Fingerling price (€0.50 to 1.50 each) | 10.87 to 12.50 | 14% | single source |
| 3 | Greenhouse heat demand (21 to 30 m³ gas per m² per yr, pepper figure) | 11.08 to 12.29 | 10% | single source |
| 4 | Fish feed price (€2.92 to 3.67/kg) | 11.23 to 12.14 | 8% | single source |
| 5 | Basil yield (23.4 to 25 kg/m²/yr) | 12.08 to 11.31 | 7% | |
| 6 | Air per kg feed (187 to 249 L/min) | 11.52 to 12.02 | 4% | |
| 7 | Tilapia FCR (1.5 to 1.8) | 11.86 to 11.54 | 3% | |
| 8 | Natural gas price (€1.34 to 1.45/m³) | 11.54 to 11.82 | 2% | single source |
| 9 | Electricity tariff (€0.24 to 0.26/kWh) | 11.61 to 11.76 | 1% | |
| 10 | Venlo glasshouse price (€50 to 63/m²) | 11.64 to 11.72 | 1% | single source |

**Karnataka polyhouse, mid case ₹134/kg** (running 56%, electricity 32%, build 12%)

| # | Input (range) | ₹ per kg, low to high | Swing | Flags |
|---|---|---|---:|---|
| 1 | Basil feeding-rate ratio (60 to 100 g/m²/day) | 118 to 151 | 25% | design choice |
| 2 | Electricity tariff (₹3.45 to 7.10/kWh) | 120 to 149 | 22% | |
| 3 | Basil yield (23.4 to 25 kg/m²/yr) | 139 to 130 | 7% | |
| 4 | Water price (₹99 to 163/m³) | 131 to 138 | 5% | single source |
| 5 | Fish feed price (₹45 to 47/kg) | 133 to 136 | 2% | conflicting |
| 6 | Tilapia FCR (1.5 to 1.8) | 136 to 134 | 1.5% | |
| 7 | Polyhouse lifetime (10 to 12 yr) | 135 to 134 | 1.3% | conflicting |
| 8 | Polyhouse price (₹1,000 to 1,200/m²) | 134 to 135 | 1.3% | |
| 9 | Raft trough width (1.22 to 2.44 m) | 135 to 134 | 0.6% | single source |
| 10 | Clarifier retention (15 to 30 min) | 134 to 135 | 0.4% | |

- **The biggest lever is a design choice, not a price.** Fish feed per m² of grow area sets feed, fingerlings and aeration together, so the UVI range of 60 to 100 g/m²/day moves cost per kg by a quarter to a third. Yield is held fixed across that range, so the low end may be optimistic: less feed likely means less basil.
- **Few prices matter.** In the Netherlands, fingerlings, fish feed and gas are the prices worth firming up; in Karnataka, the electricity tariff category (agricultural, horticultural or commercial) and water. All build parts together are 6% (NL) and 12% (Karnataka) of cost per kg.
- **Hidden uncertainty.** 26 NL and 27 Karnataka inputs have low = high (mostly single listings), so they show no swing. A 10% probe shows which would matter if wrong: NL land-to-grow-area ratio (+3.2% per 10%), air pump power (+1.5%) and raft air share (+1.4%); Karnataka blower power (+2.1%), pump power (+1.1%) and make-up water rate (+1.0%).
- **These rankings will change** once heating (basil heat model), Karnataka cooling, light-limited yield and pH dosing are wired into the configurator. Re-run the two sensitivity runs then.

## 2026-11-26: pH buffer added, validation re-run with pH free (scenario estimate, not validated)

Tags: #topic/ph-alkalinity #topic/published-systems

New candidate model: pH now comes from an alkalinity balance and a carbonate solve (ticket UQ-018). Rerun of `python scripts/validate_published_systems.py`; the scored runs still hold pH at the published mean (approved in Batch 005), and the pH-free runs are **reported, not scored**, because none of the papers gives start alkalinity, source-water alkalinity or base use. Research: `data/sources/research_reports/markdown/Aquaponics pH buffer and alkalinity.md`.

- **Nitrification alone drains the buffer in weeks.** At 7.05 g CaCO3 used per g N nitrified, the Knaus system runs out of alkalinity and pH falls from 8.0 to about 5.2 to 5.5 by day 70, with soft, tap or hard source water alike.
- **The published pH 8.0 is only reproduced when alkalinity returns are credited.** With the NH3-excretion credit, full denitrification of the residual N loss and plant nitrate uptake at their upper bounds, Knaus stays at pH 7.8 to 7.9 on tap or hard water (published 8.0), and basil is −24 percent, the same as the held run. On soft water (50 mg/L) it still sinks to 6.6.
- **UVI base use is the best check.** To hold pH 7.25 with UVI's 2.4 percent a day rainwater make-up, the model needs about 168 g of base per kg of feed with nitrification only (13 to 15 times UVI's recorded 11 to 12.5 g/kg), and 24 to 27 g/kg with every return at its upper bound (about twice UVI). Even the most generous bookkeeping overstates base use, so the return terms are the main uncertainty (new ticket UQ-019).
- **Savidov's low pH holds without dosing in the model** (6.0 to 6.2 over the cycle) because CO2 is held at the high level that pH 6.2 implies; basil is −11 to −22 percent with pH free against −2 percent held.
- **Source water flips the problem between markets.** Dutch tap water brings about 95 to 155 mg/L alkalinity, so a Dutch farm needs base. South Indian borewells often carry 150 to 400+ mg/L, so an Indian farm on borewell water may need acid instead (truths PHB_0009 to PHB_0011).

| Run (pH free, not scored) | pH day 70 | Knaus basil vs observed |
|---|---|---|
| Nitrification only, tap water 140 | 5.3 | +9% |
| All returns upper, tap water 140 | 7.8 | −24% |
| All returns upper, soft water 50 | 6.6 | +17% |

| UVI base check (not scored) | Base g per kg feed |
|---|---|
| UVI recorded (our arithmetic) | 11 to 12.5 |
| Model, nitrification only | 168 |
| Model, all returns upper | 24 to 27 |

## 2026-11-26: Validation round 3, pH drift found, scoring tightened (scenario estimate, not validated)

Tags: #topic/published-systems #topic/ph-alkalinity

Rerun of `python scripts/validate_published_systems.py`. The previous run is the entry further down ("Basil overprediction and gravel-bed nitrogen fixed"), left as it was.

- **The Knaus basil miss was a pH bug, not young plants.** The paper reports pH 8.0 as a trial mean, and the authors say growth suffered from the alkaline water. The model let pH drift down to about 7.5 by day 25 (nitrification acid with no buffer), which doubled the basil score halfway through. Validation runs now hold pH at the published mean. Ticket UQ-018. The shipped NL and India scenarios all run with pH control on, so their results do not change.
- **Young transplants do not need a growth lag.** In three raft studies the first cut after transplant grows about as fast as regrowth cuts (UVI batch 2.1 vs 2.0 kg/m²; Modarelli 2023 0.92 vs 1.01 g per day; Corrado 2020 first cut higher). Only UVI's staggered planting shows a lag (1.2 vs 2.4 kg/m²). UQ-016 is closed as not supported, and no lag was added.
- **Knaus basil is scored at the middle of the light range.** The photoperiod is not reported, so the DLI is a band (4.3 to 7.2 mol/m²/d). The model gives −48% at the low end, −24% at the midpoint (scored) and +30% at the high end, so the published 16.1 g sits inside the band. The published spread is large (SD 13.8 g).
- **Savidov fish is scored against the report's own range** (0.50 to 0.64 kg per fish): −6% from the low end. Against the 630 g point, which assumes no fish died, it is still −25%, so the model still grows fish a little slowly at 24.8 °C.
- **Khater FCR is reported but no longer scored.** Its 0.92 to 1.20 is below every Tier 1 range (1.4 to 1.8) and below UVI's measured 1.71 to 1.92, and the paper gives no feed intake to check it. Even with no temperature penalty the model's 1.7 would be +42%. Studies also disagree on whether cool water worsens FCR (UQ-017).

| Metric | Before | After |
|---|---|---|
| Knaus basil per plant | −13% (low DLI) / +112% (high DLI), both scored | −24% at mid DLI ✓ (band −48% to +30%, not scored) |
| Knaus NO3-N | +15% | +20% ✓ (pH hold) |
| Knaus TAN | −20% | −21% ✓ |
| Savidov fish harvest weight | −25% vs 630 g ✗ | −6% vs 0.50 to 0.64 kg ✓ |
| Khater FCR | +84% ✗ | +84%, reported, not scored |

- **0 of 10 scored metrics fail; 3 more are reported but not scored**, each with its reason in the results file. Two of the three fixes change how a metric is scored, not the model, so the Gatekeeper should check that those choices are fair. Weakest passes: Knaus basil (−24%, just inside the bar) and Knaus NO3-N (+20%).

## 2026-11-26: Component checkpoints, new prices in the base builds (scenario estimate, not validated)

Tags: #topic/components-design #topic/costs-economics #market/netherlands #market/india

Rerun of the two configurator builds (`run.bat configure_basil_dwc_nl`, `run.bat configure_basil_dwc_karnataka`, 100 m² tilapia + basil raft, owner labour) after the component-price pass. All new values are candidates pending Batch 004.

| Build | Before (low / mid / high per kg basil) | After |
|---|---|---|
| Netherlands heated glasshouse | €8.27 / 10.04 / 12.21 | €9.15 / 11.68 / 14.55 |
| Karnataka polyhouse | ₹109.7 / 133.5 / 159.4 | ₹110.4 / 134.5 / 160.9 |

- **Dutch fingerlings are the fourth-largest cost line.** At €0.50 to €1.50 per fish (one Vienna hatchery), the build needs about 3,900 fingerlings a year, so fingerlings add about €1.60 per kg of basil, 14% of the mid cost. Feed (34%), heating gas (29%) and aeration electricity (15%) stay the top three. Fish sales are still not credited.
- **Trough walls are small.** Blocks cost about €36 a year in the Netherlands and ₹1,537 a year in Karnataka, plus their share of the plumbing allowance. Mortar and labour are not priced.
- **India seed** (₹0.10 per basil seed, one hobby pack) adds ₹258 a year. It was a gap before.
- **Add-ons in the swap report** (propagation plugs, battery backup, a DO meter with pH meter and test kit, a UV steriliser) mostly show as gaps (*): their prices are known, but no lifetime is sourced, so the yearly cost can't be spread. The NL UV steriliser has a retailer life (5 years) and adds about €0.09 per kg.
- Lights are in the catalog for both markets, but no sourced hours per day exist for basil in a Dutch greenhouse, so their running cost needs your own assumption (`component_overrides`).

## 2026-11-26: Basil overprediction and gravel-bed nitrogen fixed (scenario estimate, not validated)

Tags: #topic/plants-light #topic/nitrogen-cycle #topic/published-systems #species/basil

Rerun of `python scripts/validate_published_systems.py` after three candidate changes (pending review). The entry below is the previous run, left as it was.

- **Basil density: closed canopy.** UVI's plants are already big at 8 plants/m² (about 250 g per plant per cut), so the canopy is closed and more plants per m² should not add yield per m². Above the UVI density, yield per m² now stays flat. The old baby-leaf exponent (0.394) is kept as a sensitivity case. Two raft trials at 20 to 23 plants/m² (Modarelli 2023, Corrado 2020) are consistent with this, but no one has run a density trial on cut-and-regrow basil.
- **Knaus light re-read from the paper.** The paper gives daytime PAR (146.6 µmol/m²/s) and night PAR (11.6) separately, so the old 12.7 mol/m²/d reading (daytime PAR held for 24 h) was not possible. With Rostock day length the DLI is 4.3 to 7.2. The old low case also used the carp unit's PAR by mistake.
- **Gravel beds count as gravel, not raft.** A gravel bed is now media volume × feed loading: 1.0 (FAO 589 minimum) to 3.6 kg feed/m³/day (SRAC 453 trickling filter, which Greiner and Timmons 1998 measured rates support). Knaus's 2,000 kg of gravel is about 1.25 to 1.43 m³.

| Metric | Before | After |
|---|---|---|
| Knaus TAN | +115% | −20% ✓ (+210% at the FAO low end) |
| Knaus NO3-N | −11% | +15% ✓ |
| Knaus basil per plant, low / high light | +30% / +441% | −13% ✓ / +112% ✗ |
| Savidov basil per m² per year at its density | +68% | −2% ✓ (+68% with the old exponent) |
| Savidov fish harvest weight | −25% | −25% (unchanged) |
| Khater FCR | +84% | +84% ✗ (unchanged) |

- **3 of 12 metrics fail, down from 6.** Basil fails only at the top of the Knaus light range. The likely cause is that young transplants grow at the regrowth rate of established plants from day 0 (new ticket UQ-016).
- **The TAN fix rests on one validation point.** Knaus sits near the trickling-filter end of the gravel range, and the conservative default (1.0 kg/m³) would put TAN 3 times too high.
- **No change at UVI:** the crop-cycle scenarios run at 8 plants/m², raft surfaces and no DLI set, so their results are unchanged.

## 2026-11-26: Validation fixes, basil density and light, tilapia temperature curve (scenario estimate, not validated)

Tags: #topic/published-systems #topic/plants-light #topic/fish-growth-feed #species/basil #species/tilapia

Rerun of `python scripts/validate_published_systems.py` after two candidate fixes (pending Batch 003). The previous run is the entry below and is left as it was, so you can compare the two.

- **Tilapia temperature factor** now follows measured growth rates (Santos et al. 2013, three strains). At 22 °C it is 0.674 of the 28 to 30 °C rate (was 1/3). The old point read SRAC 283's "three times greater growth" as a daily rate, but that ratio applies to final weight over a grow-out, not to daily growth. Full rate runs to 33 °C, falling to 0.745 at 37 °C (Baras 2001).
- **Basil** per-plant growth now falls with planting density: yield per m² scales with density to the power 0.394, fitted to Ciriello 2021's raft trial. It also falls with daily light integral (DLI) below about 16.5 mol/m²/d (Dou 2018, Walters 2023). At the UVI anchor (8 plants/m², tropical light) nothing changes, by construction.

| Metric | Before | After |
|---|---|---|
| Knaus fish end biomass | −8% | −7% ✓ |
| Knaus FCR | +21% | +16% ✓ |
| Knaus TAN | +115% | +115% ✗ (gravel-bed N issue, left open) |
| Knaus NO3-N | −32% | −11% ✓ |
| Knaus basil per plant | +670% | +30% (DLI 4.8) to +441% (DLI 12.7) ✗ |
| Savidov basil per m² per year at its density | +286% | +68% ✗ |
| Savidov basil at UVI density (reference) | −3% | −3% ✓ |
| Savidov fish harvest weight | −38% | −25% (just over the bar) |
| Khater fish gain, mid / high table feed | −36% / −20% | −10% / 0% ✓ |
| Khater FCR | +166% | +84% ✗ |
| UVI grow-out, mid table at UVI temperatures | −34% | −24% |

- **6 of 12 metrics now fail, down from 7 of 11.** The Knaus basil metric is now two metrics, one for each DLI reading.
- **Basil is still too high.** Knaus's photoperiod isn't reported, so its DLI could be anywhere from 4.8 to 12.7, which is why the result spans +30 to +441 percent. Savidov's +68 percent may come from extrapolating a baby-leaf density trial down to 32 plants/m².
- **Khater's published FCR (0.92 to 1.20) sits below the Tier 1 range of 1.4 to 1.8**, so part of that gap may lie in the paper rather than the model.
- **No change in the crop-cycle scenarios:** they run at 28 °C, 8 plants/m² and no DLI set.

## 2026-11-26: Validation against three published systems beyond UVI (scenario estimate, not validated)

Tags: #topic/published-systems #species/tilapia #species/basil

Run: `python scripts/validate_published_systems.py` (results in `data/simulation/results/published_system_validation.json`; observations in `data/knowledge/validation/published_system_observations.json`). A metric fails when the model is more than 25 percent off.

| System | Metric | Model | Published | Error |
|---|---|---|---|---|
| Knaus 2018, Rostock (tilapia, gravel beds, 70 days) | Fish end biomass | 17.8 kg | 19.45 kg | −8% ✓ |
| | FCR | 1.87 | 1.54 | +21% ✓ |
| | TAN mean | 0.45 mg/L | 0.21 | +115% ✗ |
| | NO3-N mean | 10.5 mg/L | 15.6 (SD 8.4) | −32% ✗ |
| | Basil fresh per plant | 124 g | 16.1 g | +670% ✗ |
| Savidov 2005, Alberta (tilapia + basil raft) | Basil per m² per year at 31.8 plants/m² | 99 kg | 25.7 kg | +286% ✗ |
| | Basil per m² per year at UVI density | 25.0 kg | 25.7 kg | −3% ✓ |
| | Fish harvest weight (24 weeks, 24.8 °C) | 392 g | about 630 g | −38% ✗ |
| Khater 2023, Egypt (tilapia + lettuce, 23.5 °C) | Fish gain per day (table feed, mid/high) | 0.68 / 0.84 g | 1.05 to 1.36 g | −36% / −20% |
| | FCR | 3.2 | 0.92 to 1.20 | +166% ✗ |

Where it fails:
- **Fish grow too slowly below 27 °C.** This shows up in three systems (Savidov at 24.8 °C, Khater at 23.5 °C, and UVI's winters) but not at 26.3 °C (Knaus, −8 percent). The straight-line temperature factor between 22 and 27 °C is the likely cause. Ticket UQ-013.
- **Basil yield does not respond to plant density or light.** It matches Savidov per m² only if the UVI density is assumed. At Savidov's real density, or under Knaus's dim autumn light, it is far too high. Ticket UQ-014.
- **The nitrogen balance is off for a small gravel-bed system.** TAN is too high (gravel is counted as raft area) and nitrate too low (the UVI-calibrated loss is probably too strong at low feed). Ticket UQ-015.
- **What held up:** fish growth at a near-optimal 26 °C, and basil yield per m² at the UVI density in a second raft system.
- Caveats: Savidov's yield period and fish harvest weight are derived, the report is low confidence, and Knaus mixed basil with mint and parsley.

## 2026-11-26: Fish growth and feed, tilapia (scenario estimate, not validated)

Tags: #topic/fish-growth-feed #species/tilapia

Run: `python src/fish_growth.py` (UVI check) and `src/simulate_crop_cycle.py`, 28 days, on both basil raft scenarios. Fish gain is now feed x temperature factor / FCR 1.7, replacing the placeholder feed / FCR x fish score x 0.8. All new values are candidates pending Batch 003.

- **Feeding at the SRAC 282 table brackets UVI's measured growth.** Starting from UVI's 79 g fish at UVI's 24 to 29 °C, the mid table rate gives 537 g after 24 weeks, the low rate 283 g and the high rate 1,021 g. UVI measured 814 g. At a steady 28 °C, the mid rate gives 721 g (11 percent low). UVI fed to satiation, which seems to sit in the upper half of the table.
- **The temperature curve may be too harsh at 24 °C.** It gives 60 percent of full growth at 24 °C, but UVI reported only a "slight growth depression" in its 24 °C winter. The straight line from 22 to 27 °C is an assumption between sourced points, and a measured thermal growth coefficient would settle it.
- **In the crop-cycle scenarios fish grow from 80 g to 94.3 g in 28 days (was 92.8 g).** Feed is still the scenario's 1 percent of body weight a day (Mode A input). Basil yield and revenue barely move.
- **Feeding the UVI feed-ratio fish at the table rate (about 2.25 percent) would overload the raft.** TAN climbs to about 94 mg/L in 28 days. So at table feeding the same raft carries only about 45 percent of that stock. This is a sensitivity run only; the committed scenarios keep 1 percent.

## 2026-11-26: Heating and climate, NL glasshouse and Karnataka polyhouse (scenario estimate, not validated)

Tags: #topic/energy-climate #market/netherlands #market/india

Run: `python src/heat_demand.py` (results in `data/simulation/results/greenhouse_heat_demand.json`). An hourly heat balance on a mean day per month from KNMI De Bilt and IMD Bengaluru 1991-2020 normals. The loss coefficient is calibrated to KEMA 2012's Venlo radish figure. All values are candidates pending Batch 003.

| Netherlands glasshouse setpoint | Heat demand (m³ gas eq. per m² per year) | Gas (m³/m²/yr) | Gas cost (€/m²/yr) |
|---|---|---|---|
| 10 °C, basil chilling floor only | 13 to 17 | 15 to 21 | 20 to 30 |
| 24 °C day and night, with night screen | 61 to 64 | 67 to 76 | 89 to 111 |
| 26 °C day and night, with night screen | 71 to 74 | 77 to 88 | 103 to 128 |
| 26 °C day and night, no screen | 89 to 102 | 97 to 122 | 130 to 177 |

- **Heating basil to its preferred 26 °C in a Dutch glasshouse would cost about €100 to €130 per m² per year in gas with a night screen, and more without one.** The basil gross revenue scenario was €154 to €222 per m² per year (UVI feed-ratio case), so heat alone would take roughly half or more. These are scenario estimates; total operating cost is not claimed.
- **The model checks out against a second KEMA figure (cold pot plant, 15/13 °C, screened) to within 3 to 6 percent.** It overshoots a chrysanthemum figure by 25 to 40 percent, but that one is probably lit and may be gas use, not heat demand.
- **The basil cases are an extrapolation.** The model is calibrated between 8 and 15 °C, and no published Dutch basil heat demand exists. Lit tomato uses about 32 m³/m² and warm Phalaenopsis 50 to 90, so basil at 24 to 26 °C landing at 61 to 88 sits where a warm crop would.
- **The biggest open uncertainty is KEMA's own radish number.** KEMA 2009 gives about 5.4 m³/m² for the same setpoints, against 12.0 in 2012. If 2009 is right, every Dutch figure here roughly halves (ticket UQ-012).
- **Karnataka needs no heating at 10 to 15 °C setpoints on mean nights.** Holding 24 to 26 °C at night would take about 74 to 252 kWh of heat per m² per year. Record lows went below basil's 10 °C chilling line in November to February, so cold-night protection may matter (low confidence: tertiary source).
- **Karnataka cooling is the larger question.** Outdoor air is above basil's preferred 27.5 °C for about 2,300 hours a year and above its tolerated 31 °C for about 600. Fan-pad cooling would use about 46 to 55 kWh per m² per year if run every day (low confidence: one North-West India source). At Karnataka's Batch 001 power rate (₹3.45 to ₹7.10 per kWh, low confidence, fixed charges excluded) that is about ₹157 to ₹389 per m² per year.

## 2026-11-26: Swaps checkpoint, NFT yield and Dutch NFT and media prices (scenario estimate, not validated)

Tags: #topic/components-design #topic/costs-economics #species/basil #market/netherlands

Run: `run.bat swaps_basil_nl` and `run.bat swaps_basil_karnataka` again, after adding a sourced NFT-to-raft basil yield ratio of 0.83 to 0.95 (Blunk 2023, Pasch 2021) and Dutch prices for NFT channels (€16.75 to €18.61 per m) and expanded clay (€188 to €440 per m³). All are candidates pending Batch 003.

- **NFT now has a cost per kg: NL €4.42 / 5.89 / 7.73, Karnataka ₹50.81 / 72.37 / 99.00** (low / mid / high), against €10.04 and ₹133.49 mid for the raft. That is still not like-for-like (*). Channel metres per m² aren't sourced, so the channels are unpriced, and in NL the separate biofilter NFT needs has no price. Most of the drop comes from fish feed at 25% of the raft rate (SRAC 454, low confidence) and no raft aeration, so this is the least reliable swap in the table.
- **Media bed still has no cost per kg.** Knaus 2020 found no significant weight difference between gravel, raft and grow pipes, but its numbers sit in a table image that couldn't be read. A non-significant difference isn't turned into a ratio. With clay media the NL media bed costs €130 per m² per year mid, against €243 for the raft, before the clay's lifetime and the bed container, which are both gaps.

## 2026-11-26: Swaps checkpoint, side-by-side part swaps (scenario estimate, not validated)

Tags: #topic/components-design #topic/costs-economics #market/netherlands #market/india

Run: `run.bat swaps_basil_nl` and `run.bat swaps_basil_karnataka` (`scripts/compare_swaps.py`). Base: 100 m² tilapia + basil DWC raft, owner labour, mid case. Each row is the change against the base. A (*) means the swap opens cost gaps, so some of its costs are left out and the change is not like-for-like. New values are candidates pending Batch 003.

| Swap | NL change per kg basil (base €10.04) | Karnataka change per kg basil (base ₹133.49) |
|---|---|---|
| Media bed instead of raft (*) | n/a (no sourced yield); −€116 per m² per yr, −42 m³ water, −13,800 kWh | n/a; −₹1,676 per m² per yr, −42 m³ water |
| NFT instead of raft (*) | n/a (no sourced yield or channel layout) | n/a (same) |
| Air-water heat pump instead of gas boiler (*) | −€2.04 (+12,500 kWh, gas to zero); heat pump life not sourced | not applicable (no heating) |
| Heating off | −€3.44 (yield kept at the heated value, so this is an upper bound on heating cost) | not applicable |
| New IBC instead of used IBC | +€0.06 | — |
| EPS instead of XPS rafts | −€0.03 | — |
| Fan-and-pad polyhouse (*) | — | −₹9.67, but only because its life and power are not sourced |
| Shade net instead of polyhouse | — | −₹0.97 |
| FRP 750 L tanks instead of PVC 5,000 L | — | +₹11.35 |
| 90 m³ cement RAS tank instead of PVC | — | +₹5.89 |

- **In the Netherlands, heating is the biggest swap lever.** A heat pump at a seasonal COP of 3.7 to 4.6 roughly halves the heating line at current CBS gas and power prices, before its build cost (life not sourced).
- **Media bed and NFT can't be priced per kg yet.** With no sourced yield for basil in those systems, only cost per m² is shown. Fish feed falls to 25% of the raft rate (SRAC 454 factor, low confidence), which drives the drop in electricity and water.
- **In Karnataka, tank choice matters more than structure choice** among the parts priced so far. PVC biofloc tanks remain the cheapest per kg.
- **The Karnataka base is now ₹109.68 / 133.49 / 159.43 per kg** (low / mid / high), up from earlier runs because the MIDH 2025 polyhouse norm (Batch 002, F1) replaced the older range.

## 2026-11-26: Equipment P1 research, Batch 002 candidates (scenario estimate, not validated)

Tags: #topic/components-design #topic/costs-economics #market/netherlands #market/india

- Karnataka basil DWC configurator, mid case: INR 110.25 to 130.78 per kg of plant output (low to high case moves from 91.65-130.41 to 106.95-156.78). Why: polyhouse life (10-12 yr) and an India water price are now counted instead of left out as gaps. The water price is Chennai's commercial tariff (Rs 99-163/m3) used as a proxy, because no current Bengaluru tariff was found.
- Netherlands basil DWC: unchanged at EUR 8.27 / 10.04 / 12.21 per kg. The basil seed price added (EUR 0.0005-0.002 per seed) is too small to move it.
- All new values are candidates pending Batch 002 approval.

## 2026-11-25: Nitrate removal added (water exchange and filter-tank losses)

Tags: #topic/nitrogen-cycle #species/basil

Run: `src/simulate_crop_cycle.py`, 28 days, both basil raft scenarios, with UVI-style solids handling assumed. Scenario estimate, not validated. New values are candidates pending Batch 002.

| Scenario | Nitrate-N (mg/L) over 28 days | Basil kg/m² | € per m² per year (cons. / base / opt.) |
|---|---|---:|---|
| Starter fixture (8 kg fish) | 41 → 21 (was 42 → 38) | 1.44 (was 1.91) | 111 / 135 / 160 |
| UVI feed ratio | 42 → 43 (was 45 → 161) | 1.99 | 154 / 187 / 222 |

- **At the UVI feed ratio, nitrate now holds near UVI's measured 42 mg/L** instead of building up to about 161. This is by construction: the residual loss is calibrated to that anchor.
- **About 73 percent of nitrified N is lost to denitrification and solids** in the calibration, roughly 42 percent of feed N. A peer-reviewed tilapia aquaponics N budget (Yang and Kim 2020) found 45 to 50 percent lost by denitrification, so the size looks plausible.
- **Water exchange at 1.5 percent a day (UVI) removes only a small share.** On its own it would leave nitrate far too high.
- **The starter fixture is now nitrate-limited again** (1.44 kg/m²). With only about a tenth of UVI's feed per m², the same loss fraction leaves too little nitrate for 90 plants. This again says to size fish feed to about 80 g per m² per day.

## 2026-11-25: Cost of production per kg from the component configurator

Tags: #topic/costs-economics #topic/components-design #species/basil #market/netherlands #market/india

Run: `scripts/configure_system.py` (or `run.bat configure_basil_dwc_nl` / `configure_basil_dwc_karnataka`) on the candidate catalog in `data/catalog/`. Scenario estimate, not validated. Tilapia + basil DWC raft, 100 m² grow area, sized from UVI rules (80 g feed per m² per day, 160 kg fish per m³ tank per year). Counts build cost spread over each part's life, electricity, feed, fingerlings, seeds, water, heating and labour. Logistics, packaging, land and financing are not included. Fish are a co-product and are not credited.

| Build | Labour | € or ₹ per kg basil (low / mid / high cost) | per kg of basil + fish |
|---|---|---|---|
| Netherlands, glasshouse, heated | owner, not costed (830 h/yr needed) | €8.3 / 10.0 / 12.2 | €4.7 / 5.8 / 7.2 |
| Netherlands | hired, lean (Hawaii) | €9.6 / 11.5 / 13.9 | €5.4 / 6.6 / 8.2 |
| Netherlands | hired, UVI intensity | €17.6 / 20.6 / 24.0 | €9.9 / 11.9 / 14.2 |
| Karnataka, polyhouse | owner, not costed | ₹89 / 108 / 128 | ₹50 / 62 / 75 |
| Karnataka | hired, UVI intensity | ₹134 / 154 / 176 | ₹75 / 89 / 104 |

- **Feed is the biggest line** (about 40% in NL, 52% in Karnataka) because fish feed is charged to basil and the fish aren't credited. Crediting fish sales is the next lever.
- **NL heating is the second line** (about 34%), from a transferred sweet-pepper gas range, so it is the least reliable big number.
- **Air pumps matter:** small piston air pumps (NL) cost 17% of the total in electricity; one oversized 1.5 kW blower (India) costs 27%. A right-sized regenerative blower is the obvious alternative to source.
- **Build cost is small per kg** (under €0.70/kg in NL) once spread over 10-20 year lives, but several prices are still missing (trough walls, India pump, polyhouse life).
- **Next to the candidate price bands (comparison only, not a margin):** the NL cost range sits above the €7-9/kg wholesale band even owner-run; the Karnataka range overlaps the ₹65-180/kg Bangalore band. Fish income and logistics are not in yet.
- Simulator cross-check: the sized 100 m² system harvests about 2.0 kg/m² per cut at TAN about 2.3 mg/L, close to the catalog yield (1.9). The simulator runs at tropical water temperature in both regions.
- Gaps: NL fingerling and seed prices, India pump price, water price and seed price, structure lifetime in India, labour by task.

## 2026-11-25: Unit design comparison rerun after PR #11

Tags: #topic/costs-economics #species/basil #market/netherlands #market/india

Rerun of `scripts/compare_unit_configurations.py` after the nitrate-uptake fix (PR #11). Scenario estimate, not validated. The simulated UVI-ratio basil yield is now 2.00 kg/m² per harvest, so the top of the basil yield range is 26.0 kg/m² per year (was 25.9). The starter fixture now simulates 1.91 kg/m² per harvest (was 0.77).

- **Only the high and mid cases move, by under 1%.** Netherlands owner-run: €111 to €207 per m² per year (was €111 to €206). Karnataka owner-run at Ajit's price: ₹1,097 to ₹5,766.
- The break-even labour intensity in the Netherlands is unchanged at about 0.25 to 0.50 h per kg.
- Current numbers live in `docs/unit_configuration_economics_review.md`. The two entries below keep their original numbers as history.

## 2026-11-25: Karnataka rerun at Ajit's Bangalore price

Tags: #topic/costs-economics #species/basil #market/india

Run: `scripts/compare_unit_configurations.py`, Karnataka basil price set to ₹100-250/kg (Ajit's local read, depends on processed, fresh or organic; agrees with the ₹65-180 listings). Scenario estimate, not validated. Headroom = revenue minus labour and electricity.

- **Owner-run basil: ₹1,100 to ₹5,740 per m² per year** (about €10 to €52), up about 50% from the listing price, but still well below the Dutch owner-run case (€111 to €206).
- **Hired staff at UVI or Purdue labour intensity: about break-even in the low case** (₹-70 to ₹-20), ₹2,000 to ₹4,700 in the mid and high cases.
- Where a unit lands in the band depends on grade (fresh, processed, organic). A defined grade and buyer would settle it.

## 2026-11-25: Which unit design clears labour and electricity (Netherlands vs India)

Tags: #topic/costs-economics #species/basil #market/netherlands #market/india

Run: `scripts/compare_unit_configurations.py` on `data/scenarios/unit_configuration_candidates_v0.json`. Scenario estimate, not validated. **Headroom** = revenue minus labour and electricity per m² per year; it still has to pay heating, CAPEX, consumables and any uncosted owner time. Review: `docs/unit_configuration_economics_review.md`.

Basil yield: 23.4 to 25.9 kg/m² per year (UVI canon to simulated UVI feed ratio). Tropical yields; Dutch winter is not in the range.

| Design | NL € per m²/yr (low / mid / high) | India ₹ per m²/yr at the demoted study band (low / mid / high) |
|---|---|---|
| A. UVI-style DWC basil, hired, UVI labour (0.56-0.62 h/kg) | -166 / -105 / -38 | 8,913 / 14,946 / 22,113 |
| B. Large raceway DWC basil, hired, Hawaii-farm labour per m² (0.08-0.09 h/kg) | 72 / 120 / 174 | 10,015 / 16,071 / 23,214 |
| C. Basil farm at Purdue labour per kg (0.53-0.65 h/kg) | -177 / -98 / -13 | 8,862 / 15,153 / 22,520 |
| D. Large raceway DWC lettuce, Flemish auction price | -42 / -19 / 6 | no India lettuce price |
| E. Owner-operated DWC basil | 111 / 156 / 206 | 10,195 / 16,221 / 23,335 |

- **Netherlands: hired basil labour must stay under about 0.25-0.50 h per harvested kg.** Every sourced basil labour figure (0.53-0.65 h/kg) is above that. Only design B clears, and it borrows a lettuce farm's labour per m².
- **Scale and a simple raceway layout cut labour per m² about sevenfold** (UVI 214 m² vs Hawaii about 1,142 m²). Processing and packing was 44% of Hawaii's hours.
- **Owner-operated NL leaves €111-206 per m² per year** for heating, CAPEX and owner pay (about €7.6 to €19 per owner hour in the low and mid cases).
- **Wholesale lettuce doesn't work** at Low Countries auction prices. Basil earns about 4 to 11 times more revenue per m².
- **India base price is now ₹65-180/kg** (Bangalore level, confirmed by Ajit, matching ten Bengaluru B2B listings). At that price, owner-run basil leaves only about ₹180-4,070 per m² per year (about €2-37), less than the Dutch owner-run case. Hired staff at UVI or Purdue labour intensity lose money in the low case. By state, owner-run in the low case: Karnataka ₹441, Tamil Nadu ₹76, Andhra Pradesh ₹725, Telangana ₹289 per m².
- **The old ₹600-1,000/kg study band is demoted** to a sensitivity case. At that band everything cleared (about €81-213 per m²), which shows how much India depends on price.
- The India table above uses the demoted band; see `docs/unit_configuration_economics_review.md` for base-price numbers.
- Biggest gaps: basil harvest and pack hours per kg, Dutch heating demand, build cost per m².

Related truths: [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]] (UE_0001 to UE_0011, candidates).

## 2026-11-25: New nitrification and nitrate uptake models (PR #6 and PR #11)

Tags: #topic/nitrogen-cycle #topic/plants-light #species/basil

Run: `src/simulate_crop_cycle.py`, 28 days, both basil raft scenarios, with the raft (11.25 m²) as the only nitrifying surface. All new model values are candidates. This **supersedes the revenue rerun entry below** for current numbers. Details and source reliability: [[Learnings/Nitrification Model Findings|Nitrification Model Findings]].

| Scenario | TAN (mg/L) | NH3 (mg/L) | Nitrate (mg/L) | Basil kg/m² | € per m² per year (cons. / base / opt.) |
|---|---|---|---|---:|---|
| Starter fixture (8 kg fish) | about 0.2 | about 0.0015 | 42 to 38 | 1.91 (was 1.21) | 148 / 179 / 213 |
| UVI feed ratio | 1.9 to 2.3 (was about 14) | about 0.015 (was about 1.1) | 45 to 161 | 2.00 | 155 / 187 / 222 |

- **The UVI-scale fish load is now a valid operating point for ammonia.** The raft runs at about 58 percent of its modelled capacity.
- **TAN of about 2 mg/L is above the NMSU guidance of TAN under 1 ppm**, but NH3 stays low at pH 6.9.
- **The old nitrate uptake placeholder was about 7 times too high.** Growth-based uptake is about 0.6 mg/L per day for 90 plants in 6,000 L. The starter case is no longer nitrate-limited, so its yield rises to 1.91 kg/m².
- **Nitrate now builds up to about 161 mg/L in the UVI case; UVI measured about 42.** The model has no nitrogen sinks besides plant shoots: no water exchange, sludge removal, denitrification or root uptake. That is the next gap to close.

## 2026-11-25: Basil revenue range rerun after the nitrification and pH fix

Tags: #topic/costs-economics #species/basil

The 28-day basil runs were regenerated after PR #6 (nitrification model and basil pH scoring fix), and the revenue range was rebuilt from them. This **supersedes the two entries below** for current numbers. Same price and saleability inputs as before, still pending your approval.

| Scenario | Harvest kg/m² | Water state over the run | € per m² per year (cons. / base / opt.) |
|---|---:|---|---|
| Starter fixture | 0.77 (was 1.21) | TAN max about 0.22 mg/L, nitrate falls to about 5.7 mg/L | 60 / 72 / 86 |
| UVI feed ratio | 1.99 (was 2.00) | TAN max about 2.3 mg/L, NH3 max about 0.016 mg/L, nitrate stays near 41 to 44 mg/L | 154 / 187 / 222 |

- **Range: about €60 to €222 per m² per year gross.**
- **The UVI feed-ratio case now holds water quality in a normal-looking range** (TAN about 2.3 mg/L, close to the UVI trial mean of 2.2), so 2.0 kg/m² is no longer just a plant-side ceiling. This is context, not a fish-safety assessment.
- **The starter fixture is more nitrate-limited than before.** It has too little fish feed for its 90 plants. The 11.25 m² system grosses about €670 to €970 a year at that yield.
- **Takeaway:** feed per m² of grow area drives basil output. A real design should size fish feed to the UVI ratio, about 80 to 100 g per m² per day.

## 2026-11-25: Basil gross revenue range

Tags: #topic/costs-economics #species/basil

Run: `scripts/build_basil_revenue_range.py` on the two 28-day basil results (PR #3). Gross revenue only, with no costs, margin or profit. 13 crops per year (UVI staggered trial). Prices are €7, €8 and €9/kg (provisional Dutch wholesale examples). Saleability is 85%, 90% and 95% (provisional assumptions).

| Scenario | Harvest kg/m² | € per m² per year (cons. / base / opt.) |
|---|---:|---|
| Starter fixture (nitrate-limited) | 1.21 | 93 / 113 / 134 |
| UVI feed ratio (TAN up to about 14 mg/L, NH3 about 1.2 mg/L) | 2.00 | 155 / 187 / 222 |

- **Range: about €93 to €222 per m² per year gross.** Treat the top end as a plant-side ceiling until the nitrification model can carry that feed load.
- The 11.25 m² starter system grosses about €1,050 to €1,500 a year at its current yield.
- Biggest unknowns: today's real prices, saleability, and every cost line. The Farm inputs work covers these.

## 2026-11-25: Basil grown to a full 28-day harvest

Tags: #topic/plants-light #species/basil

Run: `src/simulate_crop_cycle.py` on the `basil_raft_crop_cycle` scenarios (PR #1). Basil cut-mass growth is calibrated to the UVI anchor: 8 plants/m², 28 days, 2.0 kg/m² per harvest.

- **Starter fixture (8 kg tilapia, 90 basil plants, 11.25 m²): about 1.2 kg/m² per harvest.** The basil runs short of nitrate, which falls from 42 to about 15 mg/L by day 27. Feed per m² is about a tenth of what UVI used.
- **Fish scaled to the UVI feed ratio: 2.0 kg/m².** Water quality collapses, though: TAN about 14 mg/L, NH3 about 1.1 mg/L. The placeholder nitrification model can't remove that load, so this isn't a valid operating point.
- **Bug found:** before this run, basil was never nitrate-limited because of a mismatched field name. Earlier basil runs were too optimistic.
- **Model gap:** the basil pH score is 0 at any pH from 6.9 to 7.6, the normal aquaponic range, because it uses hydroponic ranges. UVI grew basil well at pH 7.4.

Related truths: [[Truths/Plants and Light/Plants and Light|Plants and Light]] (CROP_0002 to CROP_0004, CROP_0006, CROP_0007).

## Related Notes

- [[Learnings/Simulation Learnings|Simulation Learnings]] (older generated summary)
- [[Project/Project|Project]]
