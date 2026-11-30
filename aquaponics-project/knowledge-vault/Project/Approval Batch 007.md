# Approval Batch 007

Open. When it's ready, reply "approve batch 007 as recommended", or list the item numbers you want changed. Approvals are then recorded next to each value (who, date, scope).

Opened: 2026-11-30, against `main` at `7f82151` (after PR #39; `save-point-006` is `2c11590`). Rule used (AGENTS.md 6A): approve medium or high confidence items that are corroborated; single-source, low-confidence and model-dependent items stay candidates.

## A. Pull requests

| # | PR | Recommendation |
|---|---|---|
| A1 | #39 (merged): cost sensitivity, top 10 drivers for NL and Karnataka | Reviewed after the merge: tests, integrity and syncs pass on `main`, outputs are labelled scenario estimates, and it adds no new values. Nothing to approve. |
| A2 | #40: connect the site models to the configurator (heat demand, light-limited yield, fan-pad cooling, pH base) | **Merge.** Tests, integrity and syncs pass, and it merges cleanly with main. |
| A3 | This note | Merge after #40. |

## B. Values and truths from PR #40

| # | Item | Recommendation |
|---|---|---|
| B1 | SLM_0001 and the catalog input `global_radiation_to_par_mol_per_mj` 1.96 to 2.02 (Faust and Logan 2018, Tier 1, high, corroborated) | **Approve** (the input for scenario use). |
| B2 | SLM_0002 (greenhouse covers pass 35 to 70% of outside light; low confidence) | Keep as candidate. |
| B3 | SLM_0003 (GKVK Bangalore sunshine hours; single source) | Keep as candidate. |
| B4 | `ph_base_g_per_kg_feed` (scenario range pending UQ-019) | Keep as candidate. It depends on the UQ-019 choice. |

## Related Notes

- [[Project/Approval Batch 006|Approval Batch 006]]
- [[Project/Save Points|Save Points]]
