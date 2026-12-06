# Approval Batch 046

Status: approved. Approved as recommended by Ajit on 2026-12-06 (21:24 Europe/Amsterdam, "Merged and approve 043 to 047 as recommended"), after he merged PR #129. See [[Project/Approvals/Approval Batches 043 to 047 (one reply)|Approval Batches 043 to 047 (one reply)]]. Opened 2026-12-06 in the thread "Wire fish oxygen need by size into aerators". Ajit chose plan A (fish oxygen from the size table, aerator sized for the harvest load) and asked to check the fish day/night and meal cycle too. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/fish_stage_facts.json` (FST_0016-0018). Model: record `fish_o2_by_size` in `data/knowledge/models/motor_control_models.json`, code `src/motor_control.py`. Answer note: [[Learnings/Fish Oxygen Use by Size and Meal|Fish Oxygen Use by Size and Meal]].

## A. Truths (3 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | FST_0016: 400 g tilapia in a farm RAS tank; meal peak 2.0x the daily mean at 1 meal a day, 1.1x at 9; peak 30-50 min after a meal; fasted 39.3 mg O2/kg/h (Kim & Jo 1999b) | Tier 1, low, corroborated (abstract only) | **Keep as candidate** |
| A2 | FST_0017: 104 g tilapia at 28 C; fed 262.2, unfed 130.3 mg O2/kg/h; light phase higher (Biswas & Takeuchi 2002) | Tier 1, medium, corroborated | **Accept** |
| A3 | FST_0018: 20 g tilapia, lab meal; rise peaks after 12 h at about 1.9x rest, lasts 64 h (Moffatt et al. 2022) | Tier 1, low, single source | **Keep as candidate** |
| A4 | GRADE certainty for the 3 as recorded | | **Approve** |

## B. Model (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Fish oxygen from the size-by-temperature table (FST_0009) in the hourly DO balance and in aerator sizing; bacteria stay per kg feed; carp keeps the per-feed path | **Approve for scenario use** |
| B2 | Size the aerator for the harvest load: all fish at market size, capped at the density limit, feed at the SRAC 282 band midpoint | **Approve for scenario use** |
| B3 | Daily meal-peak check (report only), from FST_0016 | **Approve** |

## C. Choices for Ajit

| # | Choice | Options | Recommendation |
|---|---|---|---|
| C1 | Feed for the harvest-load sizing | SRAC 282 band midpoint (2.25 % at 500 g) / the scenario's own feed rate | **Band midpoint**: it matches the feeding plan (Batch 041 C1). It gives 3 NL air pumps, against 2 at a 1 % ration |
| C2 | Hourly meal peak in the DO balance | Keep it a check / add a peak shape later | **Keep it a check** until a source gives the hourly curve |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Fish Oxygen Use by Size and Meal|Fish Oxygen Use by Size and Meal]]
