# Fish Farm Practice

What working fish farms measure, record and do in grow-out, and what we can copy into the model and the game. Hand-written answer note. Built 2026-12-05 in [[Project/Approvals/Approval Batch 040|Approval Batch 040]]. All values are candidates until Ajit approves them.

Truths: [[Concepts/Farm Routines and Records|Farm Routines and Records]] (FFP_0001-0011). Research report: `data/sources/research_reports/markdown/Fish farm practice and records.md`. Feeding amounts and meal times are in the feeding thread (Batch 039, FEED ids), not here.

## 1. The farm routine

| When | What farms do | Basis |
|---|---|---|
| Every day, early morning | Check pumps, water flow, water level, leaks, water temperature. Watch the fish at each feeding. Remove dead fish. Clear the clarifier. | FFP_0002 (FAO TP 589), FFP_0004 (FAO farm manual) |
| Every day (commercial tanks) | Test DO, temperature, pH, ammonia, nitrite, alkalinity, chloride, calcium hardness. | FFP_0003 (SRAC 282); UVI checks pH daily |
| Every week (small units) | Test pH, ammonia, nitrite, nitrate before feeding. Harvest fish if needed. | FFP_0002 |
| Every 2 to 4 weeks | Weigh a sample (at least 1-2 % of the fish). Check 10-15 fish for disease. Revise the ration. | FFP_0001; NCRAC 114 |
| At each tank move | Count, weigh, grade by size, remove runts. | FST_0001, FFP_0006 |
| Every 6 weeks or each month | Harvest one cohort and stock a new one. | FFP_0008 (UVI, Lily Pad Farms) |
| 3-5 days before harvest | Stop feeding, exchange and cool the water, keep DO at 4 mg/L or more while crowding. | FFP_0007 |
| New fish arrive | Quarantine 30 days, check daily for signs of disease. | FFP_0009 |

**Limit:** the test frequency depends on scale. Commercial tanks test daily, small units weekly, ponds every 7-15 days. This is a context split, not a conflict.

## 2. Farm records checklist

This is what a real farm writes down. It is the base for the farm-visit question list.

| Record | Fields | How often | Basis |
|---|---|---|---|
| Stock record (per tank) | Stocking date, number, total and average weight, source of fingerlings, harvest date, number and weight, survival %, daily growth g/day, cycle length | Each stocking, sample and harvest | FFP_0004 |
| Sample record | Sample count and weight, average weight, size groups, fish checked for disease | Every 2-4 weeks | FFP_0001 |
| Feed record | Feed type and protein, daily ration, % body weight, total feed, FCR, feed stock | Daily; stock weekly | FFP_0004 |
| Water record | Temperature, DO, pH, ammonia, nitrite, alkalinity, remarks (weather, actions) | Daily (tanks) to every 7-15 days (ponds) | FFP_0003, FFP_0004 |
| Mortality record | Dead fish count and disposal, per day | Daily | FFP_0005 (ASC 6.3.1) |
| Health record | Signs seen, treatments, product, dose, who prescribed | Each event | FFP_0005 (ASC 6.2.4), FFP_0009 |
| Business record | Inputs bought and their cost, labour hours and wages, sales per harvest, power and water use | Daily; sales per harvest | FFP_0004, Pomeroy (CT Sea Grant) |

**Limit:** many farms keep only basic records per cycle. In the Andhra Pradesh carp survey, monthly data were often missing (FFP_0011). Ask how complete a farm's records are before you trust them.

## 3. Practices to copy into the model and the game

Proposal only. Each item needs Ajit's approval before it is built.

| # | Practice | Where it goes | Status in the repo |
|---|---|---|---|
| 1 | Sample every 2-4 weeks: the game shows the "true" average weight only after a sample action; between samples the player sees the last sampled weight | New game action `sample_fish` (fish tank station); `src/game_step.py` | New |
| 2 | Daily dead-fish count and a mortality record | Modelled since 2026-12-05 when the scenario has a `fish_mortality` block: `count`, `mortality_count` and `deaths_today` in the snapshot | Candidate rates in [[Learnings/Fish Deaths\|Fish Deaths]] (Batch 043) |
| 3 | Water test cadence by scale (daily for commercial, weekly for small) | Game: test action reveals readings; a missed test hides a problem card until it is serious | New |
| 4 | Staggered cohorts with a fixed harvest rhythm (UVI: 4 tanks, every 6 weeks) | `src/fish_stages.py` (stages and moves exist); add a cohort schedule | Extends Batch 036; staggered tanks in the year run since Batch 041; sequential rearing option since 2026-12-09 (Batch 061) |
| 5 | Purge 3-5 days before harvest | Harvest step in the fish stage model; game harvest action | Purge days in the year run since 2026-12-09 (Batch 061, `harvest_options`); [[Project/SOP Fish Harvest\|SOP Fish Harvest]]; game action not yet |
| 6 | Quarantine new fish 30 days | Game problem card "new fish not quarantined" with short, medium and long fixes | New card |
| 7 | Cull runts at grading; small fish do not catch up | Fish stage model move rule | Extends FST_0001 |
| 8 | Survival floor 65 % (ASC) as a "bad cycle" marker | Game score panel | New |
| 9 | Summer die-off risk: untreated water, untested wild fish, shared equipment | Game problem cards | New |

## 4. Seeds for the farm-visit question list

Use the records checklist above. For each record, ask:

1. Do you record it? How often? On paper or in an app?
2. What was the value last cycle (survival, FCR, days to market, harvest weight)?
3. What do you do when it goes wrong (low DO, a die-off, slow growth)?
4. How many minutes a day does each task take?

The ranked list (by model sensitivity) is a separate next step.

## Gaps

- No typical daily or monthly mortality rate for tilapia or carp in tanks.
- No size-spread trigger for grading in grow-out.
- No sample-size rule for tanks (the 1-2 % rule is for ponds).
- Carp tank practice: only Indian pond practice was read. The NFDB carp Package of Practices did not load.
- No labour minutes per fish task.

## Related Notes

- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
- [[Learnings/Fish Life Stages|Fish Life Stages]]
- [[Project/Approvals/Approval Batch 040|Approval Batch 040]]
