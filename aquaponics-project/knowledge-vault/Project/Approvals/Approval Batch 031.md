# Approval Batch 031

Status: approved as recommended by Ajit on 2026-12-04 (00:50 Europe/Amsterdam, "Merged. Approve"), after he merged PR #104. Applied: WAT_0020 and WAT_0021 accepted; WAT_0017-0019 stay candidates; certainty approved for all five (A6, basis label corrected from Batch 029 to Batch 031); B1-B3 approved for scenario use in the catalog; the climate-driven transpiration (C1, C2) runs for scenario use. D1: fan-pad water next, with Ajit's condition (see the Decisions Log). Opened 2026-12-04 with the climate-driven transpiration build (thread "Track water use per kg against other methods"). Ajit approved Batch 030 D1 and the plan (option "Approve the plan"). Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; approve sourced and labelled values for scenario use.

Evidence: FAO-56 (Allen et al. 1998), Jaafar & Ahmad 2019, Orgaz et al. 2005. Summary: [[Learnings/Water Use Compared|Water Use Compared]].

## A. Truths (5 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | WAT_0017: FAO-56 Hargreaves ET0 equation and its limits | Tier 1, medium, single source (FAO standard) | **Keep as candidate** (limits read from a summary) |
| A2 | WAT_0018: FAO-56 extraterrestrial radiation sub-equations | Tier 1, medium, single source; code matches FAO Example 8 | **Keep as candidate** |
| A3 | WAT_0019: FAO-56 Table 12, lettuce Kc mid 1.00, small vegetables 1.05 | Tier 1, medium, single source | **Keep as candidate** |
| A4 | WAT_0020: greenhouse ET0 = 60 % of outdoor (ventilated) | Tier 1, medium, corroborated | **Accept** |
| A5 | WAT_0021: unheated plastic greenhouse demand 30-40 % lower than outdoors | Tier 1, medium, corroborated | **Accept** |
| A6 | GRADE certainty for all 5 as recorded | — | **Approve** |

## B. Values (catalog, scenario use)

| # | Value | Source, confidence | Recommendation |
|---|---|---|---|
| B1 | `greenhouse_et0_fraction_of_outdoor` 0.6-0.7 | Jaafar 2019, Orgaz 2005; medium | **Approve for scenario use** |
| B2 | Lettuce `crop_coefficient_kc` 1.00 | FAO-56 Table 12; medium | **Approve for scenario use** |
| B3 | Basil `crop_coefficient_kc` 1.05 (FAO small vegetables, assumption) | FAO-56 group value; low; run 0.7 as a sensitivity case | **Approve for scenario use** |

## C. Model

| # | Item | Recommendation |
|---|---|---|
| C1 | `src/reference_et.py`: Hargreaves ET0 from latitude and monthly Tmin and Tmax | **Approve for scenario use** |
| C2 | Configurator transpiration follows the site climate when the build has one; per-kg rate as fallback and cross-check | **Approve for scenario use** |

## D. Question for Ajit

- **D1. What next for water?** Recommended: count fan-pad (evaporative cooler) water for Karnataka polyhouses. Cooling may use more water than the plants. Alternative: give the daily scenarios a climate table, so the farm day snapshot follows the season.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
