# Approval Batch 008

Open. When it's ready, reply "approve batch 008 as recommended", or list the item numbers you want changed. Approvals are then recorded next to each value (who, date, scope).

Opened: 2026-12-01, against `main` at `897df17` (save-point-008). Covers PR #47 (firming up the prices that move cost per kg most). Rule used (AGENTS.md 6A, with the Batch 002 E1 precedent for corroborated Tier 3 prices): approve medium or high confidence items that are corroborated; keep low-confidence and single-source items as candidates.

## A. Pull requests

| # | PR | Recommendation |
|---|---|---|
| A1 | #47: Karnataka electricity and Bengaluru water candidates, NL energy price checks, Batch 008 runs | **Merge.** Tests, integrity and syncs pass, and it merges cleanly with main and with #46. New values are run-file overrides only, so default builds don't change until approval. |
| A2 | #46: Save Points log for 007 and 008, plus this note | Merge any time. |

## B. Values

| # | Item | Recommendation |
|---|---|---|
| B1 | Karnataka electricity, energy charge ₹4.40 to ₹5.20/kWh (KERC Tariff Order 2025, Tier 2, medium, corroborated). It would replace the Batch 001 band of ₹3.45 to ₹7.10. | **Approve for scenario use.** It is narrower and newer. It is the energy charge only, so fixed charges stay a gap. |
| B2 | Bengaluru non-domestic water ₹60 to ₹99 per kL (BWSSB 2025 revision, Tier 3, medium, corroborated). It would replace the Chennai rate used for all of India. | **Approve for scenario use** for Karnataka. |
| B3 | India tilapia fingerlings ₹2 to ₹4 each (Tier 3, low) | Keep as candidate. |

## C. Checks with no value change

| # | Item | Recommendation |
|---|---|---|
| C1 | NL gas €1.34 to €1.45/m³ and electricity €0.24 to €0.26/kWh confirmed by CBS | Nothing to approve. |
| C2 | Both NL prices include 21% VAT, which a VAT-registered farm reclaims, and come from consumption bands far larger than this farm | **Your call later.** Whether the model should use prices excluding VAT. It would cut NL energy costs by about a sixth. Not part of this approval. |
| C3 | NL fingerling and feed prices | Still a gap. They need a supplier quote. |

## Related Notes

- [[Project/Approval Batch 007|Approval Batch 007]]
- [[Project/Save Points|Save Points]]
