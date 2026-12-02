# Approval Batch 009

Status: approved as recommended by Ajit on 2026-12-01 ("approve batch 009 as recommended", 23:39 Europe/Amsterdam). B1: CORE_0012 and WARN_0001 move back to candidate. B2: the backfilled reliability fields are accepted. Both are recorded on the truths in PR #50.

Opened: 2026-12-01, against `main` at `29f6742` (save-point-009). Covers PR #50 (Obsidian gaps and the source check of the 47 oldest truths). Rule used (AGENTS.md 6A): single-source items stay provisional unless Tier 1 or 2 sources corroborate them.

## A. Pull requests

| # | PR | Recommendation |
|---|---|---|
| A1 | #50: approval sections in truth notes, generated Source Register and open-questions log, reliability fields for the 47 oldest truths | **Merge.** 309 tests OK, integrity PASS, runtime sync no changes, both vault exports have nothing to write. The canon change adds reliability fields only and lowers 9 Tier 3 candidates from high to medium confidence; no truth changes status. Merges cleanly with main. |
| A2 | #49: save-point-009 log entry, Feasibility Register review, this note | Merge any time. |

## B. Truths

| # | Item | Recommendation |
|---|---|---|
| B1 | CORE_0012 ("earthen ponds can use and make unavailable water and nutrients") and WARN_0001 ("earthen ponds can lower water and nutrient use efficiency"). Both accepted with high confidence, but both rest on one source (WUR aquaponics book chapter, Tier 1) and no second source was found. | **Move back to candidate, medium confidence.** The project rule keeps single-source items provisional. No model or test uses them, so nothing in the simulation changes. They can be re-accepted when a second source turns up. |
| B2 | The backfilled reliability fields on the 47 oldest truths (tier, tier reason, confidence reason, cross-check), shown under Reliability in each truth note | **Accept as recorded.** I checked that only reliability fields and 9 confidence downgrades changed. The backfill marker stays on each truth so any one can be revisited. |

## Related Notes

- [[Project/Approvals/Approval Batch 008|Approval Batch 008]]
- [[Project/Feasibility Register|Feasibility Register]]
- [[Project/Save Points|Save Points]]
