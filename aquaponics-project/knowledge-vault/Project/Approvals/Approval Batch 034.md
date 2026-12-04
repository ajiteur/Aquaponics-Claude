# Approval Batch 034

Status: approved as recommended by Ajit on 2026-12-04 (17:35 Europe/Amsterdam, "merged and approve Batches 032 and 034"), after he merged PR #109. Applied: PRC_0002, 0009, 0014, 0015 and 0017 accepted; the other 16 stay candidates; certainty approved for all 21 (A22); the price candidates in `data/catalog/candidates_batch_034_v0.jsonl` carry their approval (B1, B2, B5-B7 for scenario use; B4 and B8 as benchmarks; B9 the India GST rule); D1: bulk farm-gate is the base case for tilapia, live direct sale the upside case. B3 (replace the single Rs 100-250 tilapia band), C1 (a channel on each sale price, picked per scenario) and the lettuce prices B5-B7 are wired in the catalog and the break-even view (2026-12-04, thread "Show if the base unit breaks even"). Opened 2026-12-04 with the price drivers research (thread "Research what drives crop and fish prices"). Ajit asked for the research on 2026-12-04: tilapia farm-gate price first, then basil and lettuce, and the factors that set and change prices. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates; approve sourced and labelled values for scenario use only.

Evidence: `data/sources/research_reports/markdown/Crop and fish price drivers.md`. Summary: [[Learnings/Price Drivers|Price Drivers]]. Price candidates: `data/catalog/candidates_batch_034_v0.jsonl`.

## A. Truths (21 candidates, PRC_0001-0021)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | PRC_0001: India tilapia farm-gate Rs 60-90/kg, market Rs 80-150 (2022) | Tier 2 via news, low, conflicting | **Keep as candidate** |
| A2 | PRC_0002: Kerala GIFT tilapia Rs 153.81 chilled, Rs 193.52 live (+25.8 %) | Tier 1, medium, corroborated | **Accept** |
| A3 | PRC_0003: live-fish price drivers (perception, transport loss, small lots, distance) | Tier 1, medium, single source | **Keep as candidate** |
| A4 | PRC_0004: Telangana farmer, tilapia Rs 10-20/kg, consumer aversion | Tier 3 anecdote, low, conflicting | **Keep as candidate** |
| A5 | PRC_0005: Pune GIFT Rs 150 wholesale, Rs 250 farmer retail (2020) | Tier 3, low | **Keep as candidate** |
| A6 | PRC_0006: Kerala tilapia Rs 250 → 110-140 on fish from other states (2021) | Tier 3, low | **Keep as candidate** |
| A7 | PRC_0007: fish prices -20-30 % in Purattasi; Shravan slump | Tier 3, low, corroborated | **Keep as candidate** |
| A8 | PRC_0008: Kerala trawling ban raises farmed-fish demand | Tier 3, low | **Keep as candidate** |
| A9 | PRC_0009: FAO, frozen China tilapia EUR 3.10-3.45/kg whole, 4.35-4.75 fillet (May 2026) | Tier 1, medium, corroborated | **Accept** |
| A10 | PRC_0010: CBI 2018, pangasius competition, ASC demand, ethnic market for whole fish | Tier 1, low (old data) | **Keep as candidate** |
| A11 | PRC_0011: Dutch retail tilapia fillet EUR 19.19-25.00/kg | Tier 3, medium, corroborated | **Keep as candidate** |
| A12 | PRC_0012: Vietnam farm-gate up 2.4x on US export demand | Tier 3, very low | **Keep as candidate** |
| A13 | PRC_0013: China, size grade and processor orders set farm-gate price | Tier 2, low | **Keep as candidate** |
| A14 | PRC_0014: EU organic rules exclude aquaponic plants | Tier 1, high, corroborated | **Accept** |
| A15 | PRC_0015: UK, 43 % would pay a premium of about 23 % for aquaponic produce | Tier 1, medium, corroborated | **Accept** |
| A16 | PRC_0016: Nairobi trade buyers, 70 % would pay 10-25 % more | Tier 1, low (n = 14) | **Keep as candidate** |
| A17 | PRC_0017: Rungis Sep 2025, basil EUR 0.50/bunch, lettuce EUR 0.78-0.91/head | Tier 1, medium, corroborated | **Accept** |
| A18 | PRC_0018: European winter basil depends on air freight; 2026 disruption | Tier 3, low, corroborated | **Keep as candidate** |
| A19 | PRC_0019: Bengaluru lettuce Rs 25-81/kg iceberg, Rs 80-180 specialty, Rs 95-234 HoReCa | Tier 3, low | **Keep as candidate** |
| A20 | PRC_0020: India HoReCa basil Rs 120-360/kg | Tier 3, very low | **Keep as candidate** |
| A21 | PRC_0021: India GST nil on fresh fish and fresh vegetables | Tier 3, medium, single source | **Keep as candidate** |
| A22 | GRADE certainty for all 21 as recorded | — | **Approve** |

## B. Values (scenario use only, not yet wired)

| # | Value | Source, confidence | Recommendation |
|---|---|---|---|
| B1 | India tilapia `farm_gate_bulk` Rs 60-154/kg (GST nil) | PRC_0001, 0002, 0005; low | **Approve for scenario use as the base case** |
| B2 | India tilapia `live_direct` Rs 194-250/kg (GST nil) | PRC_0002, 0005, Bengaluru listing; low | **Approve for scenario use as an upside case** |
| B3 | Replace the single Rs 100-250 band (Batch 016 B1) with B1 and B2 | — | **Approve** |
| B4 | Netherlands tilapia: import floor EUR 3.10-3.45/kg and retail fillet EUR 19.19-25.00/kg as **benchmarks only**; farm-gate stays a gap (UQ-024) | PRC_0009, PRC_0011 | **Approve as benchmarks** |
| B5 | Netherlands lettuce wholesaler price EUR 0.78-0.91/head excl. BTW | PRC_0017; medium | **Approve for scenario use** |
| B6 | India lettuce B2B iceberg Rs 25-81/kg (median 65) | PRC_0019; low | **Approve for scenario use** (first India lettuce price) |
| B7 | India lettuce specialty growers Rs 80-180/kg | PRC_0019; low | **Approve for scenario use as an upside case** |
| B8 | Basil: keep the approved bands (Rs 100-250; EUR 7-9). Add Rungis EUR 0.50/bunch and HoReCa Rs 120-360/kg as benchmarks only | PRC_0017, PRC_0020 | **Approve** |
| B9 | India GST rule: fresh fish (0302) and fresh vegetables nil; live fish and fresh herbs open | PRC_0021; medium | **Approve for scenario use** (new `tax_rules.india`) |

## C. Structure

| # | Item | Recommendation |
|---|---|---|
| C1 | Sale prices carry a `channel` and a `product_form`, so one market can hold bulk, wholesale, HoReCa, live direct and retail prices side by side. The break-even view picks the channel per scenario. Location-agnostic. | **Approve** |
| C2 | "Aquaponic" label premium (about 10-25 %) is an upside sensitivity case only, never a base price. No organic premium in the EU. | **Approve** |

## D. Questions for Ajit

- **D1. Which tilapia channel is the base case?** Recommended: bulk farm-gate (B1). Live direct sale (B2) shows as an upside case.
- **D2. Can you get one real price?** Either an NFDB weekly fish price report (download from nfdb.gov.in on your PC; this environment cannot reach it), or a quote from a Bengaluru buyer for 0.5 kg live tilapia. One of them would firm up B1 and B2.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Price Drivers|Price Drivers]]
- [[Project/Decisions Log|Decisions Log]]
