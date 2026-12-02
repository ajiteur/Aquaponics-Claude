# Approval Batch 007

**Status: approved as recommended by Ajit on 2026-11-30 (06:30 Europe/Amsterdam).** Each approval is recorded next to its value. PR #40 was merged directly and #41 then landed this note.

Opened: 2026-11-30, against `main` at `7f82151` (after PR #39; `save-point-006` is `2c11590`). Rule used (AGENTS.md 6A): approve medium or high confidence items that are corroborated; single-source, low-confidence and model-dependent items stay candidates.

## A. Pull requests

| # | PR | Recommendation |
|---|---|---|
| A1 | #39 (merged): cost sensitivity, top 10 drivers for NL and Karnataka | Reviewed after the merge: tests, integrity and syncs pass on `main`, outputs are labelled scenario estimates, and it adds no new values. Nothing to approve. |
| A2 | #40: connect the site models to the configurator (heat demand, light-limited yield, fan-pad cooling, pH base) | **Carried in this PR.** #40 conflicted with main after #39 (Findings Log, Decisions Log, truths index) and its thread is closed, so this PR merges #40's head with both log entries kept and the truths re-exported. Merging this PR lands #40. 278 tests, integrity and syncs pass. |
| A3 | This PR | **Merge**, then tag `save-point-007` on the exact merge commit I give you. |

## B. Values and truths from PR #40

| # | Item | Recommendation |
|---|---|---|
| B1 | SLM_0001 and the catalog input `global_radiation_to_par_mol_per_mj` 1.96 to 2.02 (Faust and Logan 2018, Tier 1, high, corroborated) | **Approve** (the input for scenario use). |
| B2 | SLM_0002 (greenhouse covers pass 35 to 70% of outside light; low confidence) | Keep as candidate. |
| B3 | SLM_0003 (GKVK Bangalore sunshine hours; single source) | Keep as candidate. |
| B4 | `ph_base_g_per_kg_feed` (scenario range pending UQ-019) | Keep as candidate. It depends on the UQ-019 choice. |

## Related Notes

- [[Project/Approvals/Approval Batch 006|Approval Batch 006]]
- [[Project/Save Points|Save Points]]
