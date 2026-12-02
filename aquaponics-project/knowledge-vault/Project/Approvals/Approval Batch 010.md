# Approval Batch 010

Status: approved as recommended by Ajit on 2026-12-02 ("approve batch 010 as recommended", 03:25 Europe/Amsterdam). B1 and B2 are approved for scenario use and C1 (FISH_0012) is accepted; B3, B4, C2 and C3 stay candidates. The approval records go next to each value in PR #51.

Opened: 2026-12-02, against `main` after Approval Batch 009. Covers PR #50 (ready after the Batch 009 record) and PR #51 (tilapia growth: cool water lowers appetite, upkeep is paid before growth). Rule used (AGENTS.md 6A): approve medium or high confidence items that are corroborated; keep low-confidence, single-source and conflicting items as candidates. Low-confidence values may still be used when labelled and run as ranges (Ajit, 2026-12-01).

## A. Pull requests

| # | PR | Recommendation |
|---|---|---|
| A1 | #50: Obsidian gaps, the source check of the 47 oldest truths, and the Batch 009 record | **Merge now.** Re-checked at `e202bfc`: 310 tests OK, integrity PASS, runtime sync no changes, vault exports clean, merges cleanly with main. CORE_0012 and WARN_0001 are candidates again. |
| A2 | #51: new tilapia growth structure, truths FISH_0010 to FISH_0012, ticket UQ-021 | **Merge after #50.** At `31cda27`: 313 tests OK, integrity PASS, runtime sync and truths export clean. It conflicts with #50 in the Decisions Log and the generated Truths index, so it needs main merged in and the truths re-exported first. |
| A3 | This note | Merge any time. |

## B. Model and values (PR #51)

| # | Item | Recommendation |
|---|---|---|
| B1 | Default growth structure: fish eat the lower of the feed offered and an appetite cap that falls in cool water; upkeep is paid first; the rest converts to growth. The Batch 003 rule (gain = feed × temperature factor / 1.7) stays as a sensitivity case. #51 already makes the new structure the default. | **Approve for scenario use as the default, still a candidate model.** It follows the FAO tilapia growth model (Tier 1), the three tuned farms stay within range, and the middle Subramanian ration now passes. Trade-off: the high ration got worse (gain −37%, FCR +59%), and the count is unchanged at 3 of 6. If you decline, the default goes back to the Batch 003 rule. |
| B2 | Marginal FCR 1.5 for feed above upkeep (FAO W5268E gives 1.49; the Subramanian ration slope gives 1.5) | **Approve for scenario use.** Two sources agree, medium confidence. |
| B3 | Upkeep ration 1.4 g feed per kg^0.8 per day at 28 °C, range 1.1 to 1.7 (Schrama 2012, Tier 2, our arithmetic on one table) | **Keep as candidate, used as a labelled range.** Low confidence, one source. |
| B4 | Appetite cap: SRAC 282 high feeding band × temperature factor (UQ-021) | **Keep as candidate.** Sources disagree on appetite at 20 to 24 °C. You already chose to keep the cap (2026-12-02), so nothing new to approve. |

## C. Truths (PR #51)

| # | Item | Recommendation |
|---|---|---|
| C1 | FISH_0012: tilapia feed conversion improves as the ration rises from restricted levels (Konnert 2022, Schrama 2012, Tier 2, medium, corroborated) | **Approve.** It holds below full appetite only, as the truth says. |
| C2 | FISH_0010: FAO growth model structure (Tier 1, medium, conflicting: Workagegn 2014 and Azaza 2008 disagree) | Keep as candidate. |
| C3 | FISH_0011: Schrama upkeep value (Tier 2, low, single source) | Keep as candidate. |

## D. Validation framing (PR #51)

| # | Item | Recommendation |
|---|---|---|
| D1 | Subramanian 2025 now counts as "tuned against", because it shaped this change. In-sample: 13 of 16 within 25%. There is no held-out farm until new ones are added. | Nothing to approve. Summaries must not call the model validated; the next step is new held-out farms (basil, and an NL or India site). |

## Related Notes

- [[Project/Approvals/Approval Batch 009|Approval Batch 009]]
- [[Project/Feasibility Register|Feasibility Register]]
- [[Project/Save Points|Save Points]]
