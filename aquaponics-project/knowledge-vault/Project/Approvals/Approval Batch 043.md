# Approval Batch 043

Status: approved. Approved as recommended by Ajit on 2026-12-06 (21:24 Europe/Amsterdam, "Merged and approve 043 to 047 as recommended"), after he merged PR #129. See [[Project/Approvals/Approval Batches 043 to 047 (one reply)|Approval Batches 043 to 047 (one reply)]]. Opened 2026-12-05 in the thread "Add fish deaths to the model". Ajit approved the plan and its two defaults on 2026-12-05: deaths on by default in the year run and the game, off in older scenarios; the game card waits for the Batch 041 game PR. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/fish_mortality_facts.json`. Model: `data/knowledge/models/fish_mortality_models.json`, `src/fish_mortality.py`. Research report: `data/sources/research_reports/markdown/Fish deaths and survival.md`. Answer note: [[Learnings/Fish Deaths|Fish Deaths]].

## A. Truths (15 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | FMORT_0001: UVI Nile tilapia 98.3 % survival at 77 fish/m³; red tilapia 89.9 % at 154 fish/m³ | Tier 2, medium, corroborated | **Accept** |
| A2 | FMORT_0002: outdoor tanks 78.9-81.0 % survival, heron predation | Tier 2, medium, single source | **Keep as candidate** |
| A3 | FMORT_0003: FAO tilapia lethal 11-12 °C and 42 °C; cages 65 % (streptococcosis) | Tier 1, medium, single source | **Keep as candidate** |
| A4 | FMORT_0004: tilapia nursery tanks 92 / 86.5 / 52 % in 42 d | Tier 3, low, single source | **Keep as candidate** |
| A5 | FMORT_0005: FAO tilapia fry: half survive sex reversal; 12.93 % loss in fingerling cages | Tier 1, low, single source | **Keep as candidate** |
| A6 | FMORT_0006: carp RAS nursery 90 d, 20 % loss; grow-out 215 d, 97 % survival | Tier 1, medium, corroborated | **Accept** |
| A7 | FMORT_0007: FAO carp pond fingerlings 40-50 % and 25-30 % survival | Tier 1, medium, single source | **Keep as candidate** |
| A8 | FMORT_0008: Boyd: tilapia 96 h LC50 2.88 mg/L NH3-N; warmwater 1.0-3.0 | Tier 2, low, conflicting | **Keep as candidate** |
| A9 | FMORT_0009: 57 g tilapia 96 h LC50 0.86 mg/L ammonia-N (form not stated) | Tier 1, low, conflicting | **Keep as candidate** |
| A10 | FMORT_0010: tilapia eggs and larvae 96 h LC50 0.8 mg/L NH3-N | Tier 1, low, single source | **Keep as candidate** |
| A11 | FMORT_0011: carp 3.1 g 96 h LC50 1.17 mg/L NH3 | Tier 3, low, corroborated | **Keep as candidate** |
| A12 | FMORT_0012: carp CTmax 39.7-42.9 °C, CTmin 8.4-10.2 °C | Tier 1, medium, single source | **Keep as candidate** |
| A13 | FMORT_0013: tilapia hold out at 10 % O2 saturation for hours | Tier 1, medium, corroborated | **Accept** |
| A14 | FMORT_0014: tilapia semi-lethal low temperature 9.39-10.13 °C (cited) | Tier 1, low, corroborated | **Keep as candidate** |
| A15 | FMORT_0015: SRAC 282: farms add a mortality allowance; little loss in 18 h transport | Tier 1, medium, single source | **Keep as candidate** |
| A16 | GRADE certainty for the 15 as recorded | | **Approve** |

## B. Model (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Fish deaths model (`fish_mortality_models.json`, `src/fish_mortality.py`): background rate per phase from cycle survival, low/mid/high cases | **Approve for scenario use** |
| B2 | Event deaths past lethal limits for free ammonia, low DO, cold and heat | **Approve for scenario use** |
| B3 | Deaths in the daily engine (opt-in `fish_mortality` block) and in the year run (mid case by default) | **Approve** |

## C. Choices for Ajit

| # | Choice | Options | Recommendation |
|---|---|---|---|
| C1 | Share of fish that die per day below the oxygen and temperature limits | Use the LC50 convention (15.9 % a day, half in 4 days) / count no deaths and only flag the event / wait for a source | **LC50 convention**: it is the only sourced share we have, and it keeps the low-DO and cold cards meaningful. It likely understates a full night below 0.8 mg/L. |
| C2 | Stocking allowance | Stock extra fish to cover the expected deaths (about 6 % at mid) / stock the density count only | **Stock the density count only** for now: no source gives the allowance, and the year run shows the loss directly |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Fish Deaths|Fish Deaths]]
