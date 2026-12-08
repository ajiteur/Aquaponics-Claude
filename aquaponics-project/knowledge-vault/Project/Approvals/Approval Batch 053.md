# Approval Batch 053

Status: approved as recommended by Ajit on 2026-12-08 (16:56 Europe/Amsterdam, "Approve as recommended"), with Batches 051-055 in one reply; see [[Project/Approvals/Approval Batches 051 to 055 (one reply)|Approval Batches 051 to 055 (one reply)]]. Opened 2026-12-07 in the thread "Spot and fix fish and plant diseases". Ajit chose option A on 2026-12-07: problem cards only, no disease penalty in the model. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep Tier 3, low-confidence, single-source or conflicting truths as candidates.

Evidence: `data/knowledge/atomic_facts/disease_facts.json`. Cards: `data/game/problem_guide_v0.json` (areas `fish_health`, `plant_health`). Answer note: [[Learnings/Fish and Plant Diseases|Fish and Plant Diseases]]. Report: `data/sources/research_reports/markdown/Fish and plant diseases.md`.

## A. Truths (18 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | DIS_0001: FAO TP 589 fish health: no antibacterials in the unit, hospital tank, salt bath, 45-day quarantine | Tier 1, medium, corroborated | **Keep as candidate** until checked in the FAO PDF (read from a reproduction) |
| A2 | DIS_0002: Streptococcus in tilapia: signs, warm-water trigger, vet treatment | Tier 1, high, corroborated | **Accept** |
| A3 | DIS_0003: Aeromonas (SRAC 478): signs, stress triggers, prevention | Tier 1, high, corroborated | **Accept** |
| A4 | DIS_0004: columnaris (SRAC 479): saddleback, 25-32 °C, stress | Tier 1, medium, corroborated | **Accept** |
| A5 | DIS_0005: Ich (UF/IFAS): white spots, 3-6 day cycle, salt 4-5 g/L 7-10 days, 30-day quarantine | Tier 1, high, corroborated | **Accept** |
| A6 | DIS_0006: water mould (SRAC 4700): cottony patches below 15 °C | Tier 1, medium, corroborated | **Accept** |
| A7 | DIS_0007: TiLV (UF/IFAS FA213 + WOAH): 15-30 °C, fingerlings, no cure, tested stock | Tier 1, high, corroborated | **Accept** |
| A8 | DIS_0008: KHV (WOAH manual): 16-25 °C, 70-80 % deaths, carriers | Tier 1, high, single source | **Keep as candidate** (single source) |
| A9 | DIS_0009: spring viraemia of carp (CFSPH 2007): 17 °C or below | Tier 1, medium, single source | **Keep as candidate** (single source, 2007) |
| A10 | DIS_0010: fish lice loss in Indian carp ponds, Rs 29,524/ha/year | Tier 2, low, single source | **Keep as candidate** (abstract only, ponds) |
| A11 | DIS_0011: basil downy mildew control (Cornell): fans, RH below 85 %, night light, resistant varieties | Tier 1, high, corroborated | **Accept** |
| A12 | DIS_0012: basil Fusarium wilt (UMD): seedborne, resistant varieties | Tier 1, medium, single source | **Keep as candidate** (single source) |
| A13 | DIS_0013: lettuce downy mildew (UC IPM): signs, resistant cultivars, races | Tier 1, medium, corroborated | **Accept** |
| A14 | DIS_0014: lettuce tipburn: calcium and transpiration; vertical fans cut burnt leaves from 39 % to 7 % or less | Tier 2, medium, corroborated | **Accept** |
| A15 | DIS_0015: coriander bacterial leaf spot (UC IPM): seedborne, hot-water seed | Tier 1, medium, single source | **Keep as candidate** (single source) |
| A16 | DIS_0016: spider mites (UMass): hot dry air, predatory mites | Tier 1, medium, single source | **Keep as candidate** (single source) |
| A17 | DIS_0017: Rašković 2022: neem harms tilapia and nitrifiers; pyrethrum and spinosad barely reach the water | Tier 2, medium, conflicting | **Keep as candidate** (UQ-026) |
| A18 | DIS_0018: KSU manual and Pattillo: limit spray contact with water; Bt safe for fish | Tier 1, medium, conflicting | **Keep as candidate** (UQ-026) |

## B. Content

| # | Item | Recommendation |
|---|---|---|
| B1 | 13 problem cards: 6 fish (`fish_health`), 7 plant (`plant_health`), each with signs, causes and short/medium/long fixes | **Approve as guide content** |
| B2 | Two concepts: Fish Diseases and Parasites, Plant Pests and Diseases | **Approve** |
| B3 | Nine farm-visit questions in the answer note | **Approve** |

## C. Choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Neem and pyrethrum in the guide (UQ-026) | treat as not proven safe / allow pyrethrum and spinosad per the 2022 trial | **Not proven safe** until a second source; Bt and beneficial insects are the safe fixes |
| C2 | Disease cards in the farm game | add game events now / later | **Later**: the game file is open in another PR, and the cards already show in the game's problem guide |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Fish and Plant Diseases|Fish and Plant Diseases]]
