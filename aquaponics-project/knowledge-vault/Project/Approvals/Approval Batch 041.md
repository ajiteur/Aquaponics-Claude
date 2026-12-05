# Approval Batch 041

Status: approved. Approved as recommended by Ajit on 2026-12-05 (04:54 Europe/Amsterdam, "Merged and Approve 041"), after he merged PR #125. NBAL_0002 is accepted; NBAL_0001 and NBAL_0003 stay candidates. Opened 2026-12-05 in the thread "Balance fish ammonia with plant uptake". Ajit asked whether the plants can use the ammonia the growing fish make, and whether the feeding plan beats the old 1 % default over a full year. Ajit approved the plan (option A+B: one batch and staggered) on 2026-12-05. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/nitrogen_balance_facts.json`. Model: `data/knowledge/models/nitrogen_balance_models.json`, `src/nitrogen_balance.py`, `scripts/nitrogen_balance_year.py`, run file `runs/nitrogen_balance_year.json`. Answer note: [[Learnings/Nitrogen Balance|Nitrogen Balance]].

## A. Truths (3 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | NBAL_0001: greenhouse basil growth fits a quadratic curve; after week 4 the plants take up all N supplied (Solis-Toapanta 2020) | Tier 2, low, single source | **Keep as candidate** |
| A2 | NBAL_0002: field lettuce takes up less than 0.5 kg N/ha/day in the first 4 weeks, then about 4 (Bottoms 2012) | Tier 2, medium, corroborated | **Accept** |
| A3 | NBAL_0003: California guideline: 70-80 % of lettuce N in the last month | Tier 1, medium, single source (rests on A2's study) | **Keep as candidate** |
| A4 | GRADE certainty for the 3 as recorded | | **Approve** |

## B. Model (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Year-long nitrogen balance model (`nitrogen_balance_models.json`, `src/nitrogen_balance.py`): fish harvest and restock, plant replant, daily TAN, nitrate and plant uptake from the engine's own parts | **Approve for scenario use** |
| B2 | Two problem cards in the game guide: "One fish batch: ammonia peaks before harvest" and "Too few fish for the plant area", with short, medium and long countermeasures | **Approve** |

## C. Choices for Ajit

| # | Choice | Options | Recommendation |
|---|---|---|---|
| C1 | Make the feeding plan the game's default feed | Plan / keep 1 % | **Plan**: 2.3 fish cycles a year against 0.8, and less feed per kg of fish (Batch 039 C3 (approved 2026-12-05) kept 1 % as the default before this year run existed; this asks again with the new result) |
| C2 | Plant uptake shape | Even (the daily engine) as default, size-driven as a sensitivity case / size-driven as default | **Even as default**: the size-driven curve is low confidence and moves results by about 1 % |
| C3 | Fish layout in the starter units and the configurator | Staggered tanks (3-4, harvested in turn) / one batch | **Staggered**: it keeps the feed inside the UVI band and removes the TAN peak (UVI uses four tanks, FISH_0006, FFP_0008) |
| C4 | Starter unit size | Grow the fish tank to about 4,700 L for the 11.25 m² raft / shrink the raft to about 4.7 m² / keep as is | **Grow the fish tank** (or use aeration for a higher density limit): it keeps the plant output and raises fish output |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Nitrogen Balance|Nitrogen Balance]]
