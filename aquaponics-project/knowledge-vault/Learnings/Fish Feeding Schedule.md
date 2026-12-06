# Fish Feeding Schedule

How much feed to give each day, how many meals, at what times, and when to cut or stop feeding. Hand-written answer note, built 2026-12-05 in [[Project/Approvals/Approval Batch 039|Approval Batch 039]]. All values are candidates until Ajit approves them. Results are **scenario estimates, not validated**. Not fish safety.

Model: `data/knowledge/models/feeding_schedule_models.json`, code `src/feeding_schedule.py`. Truths: [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]] (FEED_0001-0012).

## How much (tilapia)

1. Find the size-table ration for the fish weight (SRAC 282 midpoint; for example 2.25 % of body weight a day for 75-150 g fish).
2. Find what the fish can eat today: the size-table high band times the temperature, oxygen and ammonia factors of the growth model.
3. Feed the smaller of the two. Feed per day = ration x fish count x weight.
4. Stop feeding below 3 mg/L DO (NCRAC 114, FEED_0002). Tilapia do not feed at or below about 17 C (OWQ_0036).

Example: 100 fish of 80 g at 28 °C and 5.5 mg/L DO get 180 g a day in 3 meals of 60 g, pellet 3 mm.

## How much (common carp)

Updated 2026-12-06 in [[Project/Approvals/Approval Batch 047|Approval Batch 047]] (candidates). UQ-025 is a context split, not a contradiction. Report: `data/sources/research_reports/markdown/Common carp feeding.md`.

- **Default: production-optimal ration.** The plan uses the FAO carp table by weight and temperature (FEED_0008). Huisman's tank trials agree within 2 points: 10, 8, 5 and 4 % at 23 °C for 1.5-7.5, 7.5-17, 30-100 and 100-1,000 g, and 3 % at 17 °C for 30-100 g (FEED_0013).
- **Low case: feed-efficient ration.** Best feed conversion is near 3 % at 23 °C and 2 % at 17 °C for 11-35 g fish (FEED_0014, FEED_0010). The plan shows it as `efficient_ration_pct_bw` where a source gives it.
- **DO rule (low confidence):** stop at or below 2 mg/L; at most 1 % of body weight below 3 mg/L (FEED_0018).
- **Cold water:** no feed below 8 °C (FEED_0009).
- **Pellet size:** 0.5-1 mm under 1 g, 0.9-1.6 mm for 1-3 g, 1-2 mm for 3-15 g, 2 mm for 15-50 g, 3-4 mm for 50-300 g, 4-6 mm above (FEED_0016, FEED_0017).

| Carp, 23 °C | Production ration | Feed-efficient ration | FCR measured |
|---|---:|---:|---|
| 15 g | 10 % | 3 % | 1.05 at 3 %; 1.83-2.82 at 3.9-6 % with 3 meals (FEED_0010) |
| 30 g | 8 % | 3 % | 1.18-1.38 at about 5 % (FEED_0014) |
| 30 g, 17 °C | 5 % | 2 % | 2.12 at 3 %; 3.45 at 5 % (FEED_0014) |

## When (meals and times)

| Tilapia weight | Meals a day (range) | Plan | Basis |
|---|---|---|---|
| 0-1 g | 8-10 | 8 | FEED_0001, FST_0007 |
| 1-20 g | 4 | 4 | FEED_0001, FST_0007 |
| 20-100 g | 2-3 | 3 | FST_0007, FEED_0005 |
| over 100 g | 2-3 | 2 | FEED_0005, FEED_0001 |
| Carp, under 100 g | 3-10 | 5 | FEED_0015, FEED_0010, FEED_0011 (Batch 047 C1) |
| Carp, 100 g and over | 1-3 | 3 | FEED_0011, FEED_0021 |

- Meals are spread evenly from 08:00 to 18:00. Example: 3 meals at 08:00, 13:00 and 18:00.
- Why daytime: SRAC 282 spreads the ration over 10-12 h (FEED_0004), FAO TP 589 feeds morning and afternoon (FEED_0005), and DO is lowest at night and before dawn (FEED_0007).
- Remove feed that is left after 30 minutes. Cut the next meal if feed was left; raise it if none was left (FEED_0005).
- Do not feed for 3-5 days before harvest (off-flavour purge, FFP_0007) or for at least 1 day before moving fish (FEED_0012).

## FAO TP 589 check (2026-12-06)

The FAO PDF was read on 2026-12-06 ([[Project/Approvals/Approval Batch 048|Approval Batch 048]], waits for Ajit). The FAO meal and feed rules in FEED_0005 and FEED_0006 match the PDF word for word.

- FAO's worked example for tilapia in a 1 000 L tank feeds about 3 % at 50 g, about 2.5 % at 80-100 g and 1 % at 500 g (FEED_0022). This is at or below the SRAC 282 bands that the plan uses (4 % midpoint at 50 g, 2.25 % above 150 g). It is a cautious small-unit case, not a trial. The plan does not change.
- FAO confirms the 17 °C feeding stop and gives 12 °C as the death limit and 27-30 °C as ideal (FEED_0023).
- FAO weighs 10-20 % of the fish in a small tank, 5 fish at a time, every month (FEED_0024). Large farms sample 1-2 % (FFP_0001).
- FAO's feed rate ratio is 40-50 g/m²/day for leafy greens (FEED_0025), below the UVI band of 60-100 that sizes the grow bed.

## Results (scenario estimate, not validated)

- UVI tilapia, 79 g for 168 days: the plan gives the same end weight as the size-table run (within 0.1 % at 28 °C and with UVI seasons). The plan only caps the ration at appetite.
- Farm game starts (100 fish of 80 g): the scenario ration is 1 % of body weight, while the plan gives 2.25 %. Over 60 days the plan feeds about 3 times more feed. The fish reach about 180 g instead of 109 g, nitrate rises from about 10 to 19 mg/L, and basil harvest rises about 15 %. Free ammonia stays below the warning level. See the [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-05).

## Gaps

- Carp: no tank ration trial above 26 °C; no carp growth model, so a year run cannot test the carp ration.
- No sourced rule for how long to wait before feeding after stocking or handling.
- The motor model spreads oxygen use evenly over the day; the peak after each meal is not modelled.
- NCRAC 114 says "reduce" between 3 and 5 mg/L DO but gives no amount. The plan uses the measured intake response instead.

## Related Notes

- [[Learnings/Fish Life Stages|Fish Life Stages]]
- [[Learnings/Setup and Operation Problems|Setup and Operation Problems]]
