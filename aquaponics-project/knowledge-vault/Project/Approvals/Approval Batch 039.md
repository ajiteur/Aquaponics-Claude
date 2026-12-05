# Approval Batch 039

Status: approved. Approved as recommended by Ajit on 2026-12-05 (04:32 Europe/Amsterdam), after he merged PR #120. See [[Project/Approvals/Approval Batches 039 and 040 (one reply)|Approval Batches 039 and 040 (one reply)]]. Opened 2026-12-05 in the thread "Add fish feeding schedule and setup problems". Ajit asked how much feed to give and when, what conditions the nursery needs, and the common problems at setup and during operation for fish, pumps and aerators, and the nursery (project chat, 2026-12-05 01:54 Europe/Amsterdam). Ajit approved the plan as one PR (2026-12-05 01:55). Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates; keep FAO TP 589 truths read through a reproduction as candidates until someone reads the FAO PDF. Results are scenario estimates, not validated.

Evidence: `data/knowledge/atomic_facts/fish_feeding_facts.json` (FEED), `nursery_condition_facts.json` (NCD), `operating_problem_facts.json` (PRB). Models: `data/knowledge/models/feeding_schedule_models.json`, `nursery_condition_models.json`. Code: `src/feeding_schedule.py`. Game content: `data/game/problem_guide_v0.json`, feed option "Plan", card `fish_appetite_low`. Notes: [[Learnings/Fish Feeding Schedule|Fish Feeding Schedule]], [[Learnings/Setup and Operation Problems|Setup and Operation Problems]], [[Project/Seedling Nursery Guide|Seedling Nursery Guide]] (growing conditions).

## A. Truths (27 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | FEED_0001: NCRAC 114: fry 8-10 meals, fingerlings at least 4; 4-5 h interval | Tier 1, medium, corroborated | **Accept** |
| A2 | FEED_0002: NCRAC 114: DO above 5 best; reduce at 3-5; stop below 3 mg/L; cut for ammonia, stress, cold | Tier 1, medium, corroborated | **Accept** |
| A3 | FEED_0003: NCRAC 114: pellet sizes; ration update weekly 5-30 g, two-weekly above 30 g; NRC ration table | Tier 1, medium, corroborated | **Accept** |
| A4 | FEED_0004: SRAC 282: feed size by fish size; ration over 10-12 h; not fed continuously | Tier 1, medium, corroborated | **Accept** |
| A5 | FEED_0005: FAO TP 589: morning and afternoon meals (+ lunch for juveniles); remove feed after 30 min; 2-3 meals | Tier 1, medium, corroborated | **Keep as candidate** until read in the FAO PDF |
| A6 | FEED_0006: FAO TP 589: grow-out 1-2 % body weight; 30 min; store feed dark, dry, cool | Tier 1, medium, corroborated | **Keep as candidate** until read in the FAO PDF |
| A7 | FEED_0007: Shoko 2014: pond DO lowest at midnight and before dawn; fed 09-10 h and 15-16 h | Tier 2, medium, corroborated | **Accept** |
| A8 | FEED_0008: FAO experimental carp table: % body weight by weight and temperature | Tier 1, low, conflicting | **Keep as candidate** |
| A9 | FEED_0009: FAO AFFRIS: carp feed actively above 18-20 C; stop below about 8 C | Tier 1, medium, corroborated | **Accept** |
| A10 | FEED_0010: Cordeli 2021: carp RAS 11-21 g, 23 C: 3 % best; 3 meals | Tier 2, low, conflicting | **Keep as candidate** |
| A11 | FEED_0011: Hama Amin 2018: carp 23 g: 3 meals beat 1 or 2 | Tier 2, low, corroborated | **Keep as candidate** |
| A12 | FEED_0012: WSU: withhold feed at least 1 day before moving fish | Tier 2, medium, corroborated | **Accept** |
| A13 | NCD_0001: Johnny's: dome off at germination; plain water, then dilute feed; 24/16-18 C; DLI 12, 14 h; pH 5.8-6.2 | Tier 3, low, corroborated | **Keep as candidate** |
| A14 | NCD_0002: CAFRE: germinate at about 20 C stable, 95 % RH; seedlings at half feed; Pythium; coriander bolts | Tier 2, medium, corroborated | **Accept** |
| A15 | NCD_0003: Rutgers (Both): lettuce at 24 C, 200 umol, cover 2 days, transplant day 11 | Tier 2, medium, corroborated | **Accept** |
| A16 | NCD_0004: Walters & Lopez 2022: basil seedling light up to DLI 35 gave +80 % harvest mass | Tier 2, medium, corroborated | **Accept** |
| A17 | NCD_0005: Nguyen 2019: coriander seedlings 25/22 C, 60-80 % RH, DLI 8.6, EC 0.6 from day 10, transplant day 18 | Tier 2, low, single source | **Keep as candidate** |
| A18 | NCD_0006: Johnny's cilantro: germinate 18-21 C; sow direct (tap root); bolts in heat | Tier 3, low, corroborated | **Keep as candidate** |
| A19 | NCD_0007: Lopez & Garcia 2021: days of 12 h or less delay flowering of coriander and sweet basil | Tier 2, low, corroborated | **Keep as candidate** |
| A20 | NCD_0008: Penn State: damping-off causes and prevention (clean media, bottom heat 22-24 C) | Tier 1, medium, corroborated | **Accept** |
| A21 | PRB_0001: FAO TP 589: pump stopped by power cut or clogging, and the fixes | Tier 1, medium, corroborated | **Keep as candidate** until read in the FAO PDF |
| A22 | PRB_0002: FAO TP 589: fish gasping, fish not eating, leaks, and the fixes | Tier 1, medium, corroborated | **Keep as candidate** until read in the FAO PDF |
| A23 | PRB_0003: FAO TP 589: pump and air-stone design rules, backups | Tier 1, medium, corroborated | **Keep as candidate** until read in the FAO PDF |
| A24 | PRB_0004: FAO TP 589: start-up checks, cycling 3-6 weeks, stocking and acclimation | Tier 1, medium, corroborated | **Keep as candidate** until read in the FAO PDF |
| A25 | PRB_0005: FAO TP 589: daily, weekly and monthly routine | Tier 1, medium, corroborated | **Keep as candidate** until read in the FAO PDF |
| A26 | PRB_0006: SRAC 282: power and equipment failure risk; alarms, generators; isolate new fish | Tier 1, medium, corroborated | **Accept** |
| A27 | PRB_0007: OSU + grower reports: power or pump loss, unplugging, clogged screen, flat backup battery | Tier 2, low, corroborated | **Keep as candidate** |
| A28 | GRADE certainty for the 27 as recorded | | **Approve** |

## B. Models (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Tilapia ration: SRAC 282 size-table midpoint, capped at the growth model's intake capacity; no feed below 3 mg/L DO. The UVI grow-out does not change (within 0.1 %). | **Approve for scenario use** |
| B2 | Carp ration: FAO experimental table as an upper bound, low confidence; no feed below 8 °C. Ticket UQ-025 (table conflicts with a RAS trial). | **Approve for scenario use, labelled low confidence** |
| B3 | Meals a day by fish size (tilapia 8 / 4 / 3 / 2; carp 3) and pellet size by fish size (tilapia only) | **Approve for scenario use** |
| B4 | Nursery growing conditions per crop (temperature, humidity, light, media, watering, pH) | **Approve for scenario use** |
| B5 | Problem guide: 28 problems with short, medium and long countermeasures; 9 have a time frame with no sourced step (shown as a gap) | **Approve as game and guide content** |

## C. Choices for Ajit (no new value)

| # | Item | Recommendation |
|---|---|---|
| C1 | Feeding window 08:00-18:00. The sources say "daytime", "morning and afternoon" and "10-12 h", not clock times. | **Approve.** It is a scenario input, so a farm can change it. |
| C2 | Meal default: 3 for 20-100 g tilapia, 2 above 100 g (FAO TP 589). UVI fed 3. | **Approve** |
| C3 | The farm game keeps the scenario ration (1 % of body weight) as "Normal". "Plan" is a new option. The plan feeds about 3 times more and grows the fish faster (see the 2026-12-05 finding). | **Keep "Normal" as the default for now.** Make "Plan" the default later if Ajit wants the game to feed by appetite. |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
