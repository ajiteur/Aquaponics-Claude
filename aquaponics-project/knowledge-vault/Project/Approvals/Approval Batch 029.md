# Approval Batch 029

Status: approved as recommended by Ajit on 2026-12-04 (00:00 Europe/Amsterdam, "approve batches 028 and 029 as recommended"), after he merged PR #99. Applied: WAT_0001, 0007, 0008, 0009, 0010 and 0014 accepted; the other 8 stay candidates; certainty approved for all 14 (A15); concept Water Use per kg and prefix WAT approved (A16). B1: next, build the water balance as one PR. B2: show water per kg plant, per kg fish and per kg of both side by side; never add them. Opened 2026-12-03 with the water use research (thread "Track water use per kg against other methods"). 14 candidate truths, WAT_0001 to WAT_0014. Rule used for the recommendations: accept only corroborated Tier 1 or Tier 2 truths with medium or high confidence. Keep the rest as candidates. Nothing here changes the simulation.

Evidence: `data/sources/research_reports/markdown/Aquaponics water use per kg compared.md`. Summary: [[Learnings/Water Use Compared|Water Use Compared]].

## A. Truths (14 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | WAT_0001: refill water 30 L/kg lettuce in coupled, 38 in decoupled and 14 with a sludge digester (1.1-2.8 % a day) | Tier 1, medium, corroborated | **Accept** |
| A2 | WAT_0002: sludge water is 40-48 % of the loss when drained; transpiration is 77 % when not | Tier 1, medium, single source | **Keep as candidate** |
| A3 | WAT_0003: 220-322 L per kg fish in aquaponics; 165-260 L per kg feed | Tier 1, low, corroborated | **Keep as candidate** |
| A4 | WAT_0004: bench koi-basil, about 1 %/day loss, transpiration 82-87 % | Tier 1, low, corroborated | **Keep as candidate** |
| A5 | WAT_0005: UVI 1-1.5 %/day for waste removal, evaporation and evapotranspiration; about 63 L/kg lettuce | Tier 3, low, corroborated | **Keep as candidate** |
| A6 | WAT_0006: KSU manual, 1-3 %/day depending on climate, season and crop | Tier 2, low, corroborated | **Keep as candidate** |
| A7 | WAT_0007: catfish RAS 0.59 m³/kg; tilapia RAS 0.24; RAS about 1; ponds up to 45 m³/kg | Tier 1, medium, corroborated | **Accept** |
| A8 | WAT_0008: same water per plant in aquaponics and hydroponics; WUE 20.6 % lower in aquaponics | Tier 1, medium, corroborated | **Accept** |
| A9 | WAT_0009: hydroponic 20 L/kg vs field 250 L/kg lettuce (Arizona, modelled) | Tier 1, medium, corroborated | **Accept** |
| A10 | WAT_0010: global vegetable water footprint about 300 m³/t (green, blue and grey) | Tier 1, medium, corroborated | **Accept** |
| A11 | WAT_0011: indoor chamber, about 15.5 L/kg lettuce and 27.6 L/kg basil (derived) | Tier 1, low, corroborated | **Keep as candidate** |
| A12 | WAT_0012: mullet-lettuce aquaponics, 2.6-2.7 L per head (about 10 L/kg) | Tier 1, low, corroborated | **Keep as candidate** |
| A13 | WAT_0013: Danish trout farms up to 3,600 L/kg fish | Tier 2, low, corroborated | **Keep as candidate** |
| A14 | WAT_0014: decoupled aquaponics can condense transpired water and return it | Tier 1, medium, corroborated | **Accept** |
| A15 | GRADE certainty for all 14 as recorded | — | **Approve** |
| A16 | Concept Water Use per kg and fact prefix WAT | — | **Approve** |

## B. Questions for Ajit

- **B1. What next for water?** Recommended: build the water balance (plan steps 2-6). Four terms (transpiration, evaporation, sludge, exchange), climate as an input, and L/day and L/kg in the configurator, snapshot and dashboard. One PR. The daily-sim part waits for the base-dose thread.
- **B2. How to show water per kg when fish and plants share the water?** Recommended: show per kg plant, per kg fish and per kg of both, side by side. Never add them.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
