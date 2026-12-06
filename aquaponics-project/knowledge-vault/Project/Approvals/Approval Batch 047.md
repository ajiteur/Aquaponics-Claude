# Approval Batch 047

Status: approved. Approved as recommended by Ajit on 2026-12-06 (21:24 Europe/Amsterdam, "Merged and approve 043 to 047 as recommended"), after he merged PR #129. See [[Project/Approvals/Approval Batches 043 to 047 (one reply)|Approval Batches 043 to 047 (one reply)]]. Opened 2026-12-06 in the thread "Settle common carp feeding" (ticket UQ-025). Ajit approved the plan (one PR) on 2026-12-06. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/fish_feeding_facts.json` (FEED_0013-0021). Model: `common_carp` in `data/knowledge/models/feeding_schedule_models.json`, `src/feeding_schedule.py`, tests `tests/test_carp_feeding.py`. Report: `data/sources/research_reports/markdown/Common carp feeding.md`. Answer note: [[Learnings/Fish Feeding Schedule|Fish Feeding Schedule]].

## A. Truths (9 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | FEED_0013: Huisman 1974 tank trials, production-optimal ration 10, 8, 5, 4 % at 23 °C by size; 3 % at 17 °C (30-100 g) | Tier 2, medium, corroborated (FAO table) | **Accept** |
| A2 | FEED_0014: Huisman best-conversion ration 3 % at 23 °C, 2 % at 17 °C (30 g); FCR by ration | Tier 2, medium, corroborated (Cordeli RAS trial) | **Accept** |
| A3 | FEED_0015: Huisman fed 5-10 equal portions over 10-12 h; outflow DO above about 3.0 mg/L | Tier 2, medium, corroborated | **Accept** |
| A4 | FEED_0016: Huisman pellet sizes by carp size | Tier 2, medium, corroborated | **Accept** |
| A5 | FEED_0017: FAO AFFRIS commercial carp feeds, pellet size by fish weight | Tier 1, medium, corroborated | **Accept** |
| A6 | FEED_0018: Czech pond method: feed above 3 mg/L DO, stop at or below 2 mg/L, no feed below 10 °C or above 29 °C | Tier 2, low, single source | **Keep as candidate** |
| A7 | FEED_0019: Czech pond method: 2-3 % for 300-1,500 g carp | Tier 2, medium, corroborated | **Accept** |
| A8 | FEED_0020: FAO pond feeding chart (Hepher 1988), g per fish per day | Tier 1, medium, corroborated | **Accept** |
| A9 | FEED_0021: carp aquaponics fed 2 %, 1 %, 0.5 % by temperature, once a day | Tier 2, medium, single source | **Keep as candidate** |
| A10 | Raise FEED_0008 (FAO carp table) from low to medium confidence, corroborated by FEED_0013 | | **Approve** |
| A11 | GRADE certainty for the 9 as recorded | | **Approve** |

## B. Model (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Carp ration: FAO table as the production-optimal default (confidence medium at 17-26 °C, 1.5-1,000 g), feed-efficient ration shown where sourced | **Approve for scenario use** |
| B2 | Carp pellet size by weight (6 bands) | **Approve** |
| B3 | Carp DO rule: stop at or below 2 mg/L, at most 1 % below 3 mg/L (low confidence) | **Approve for scenario use** |
| B4 | UQ-025 status: model changed (candidate), context split | **Approve** |

## C. Choices for Ajit

| # | Choice | Options | Recommendation |
|---|---|---|---|
| C1 | Carp meals under 100 g | 5 meals / keep 3 | **5 meals**: Huisman fed production rations in 5-10 portions; with 3 meals, rations above 3 % wasted feed (FEED_0010). Fish of 100 g and over keep 3. |
| C2 | Carp default ration | Production-optimal (FAO table) / feed-efficient | **Production-optimal**: it covers every size and temperature; the feed-efficient ration is known only for 11-35 g fish. The plan shows the feed-efficient value as a low case. |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Fish Feeding Schedule|Fish Feeding Schedule]]
