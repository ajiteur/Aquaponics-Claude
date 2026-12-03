# Approval Batch 030

Status: approved as recommended by Ajit on 2026-12-04 (00:37 Europe/Amsterdam, "Merged and approve", in reply to the "approve batch 030 as recommended" ask), after he merged PR #102. Applied: A1-A5 approved for scenario use and A6 as a design choice in the catalog; WAT_0015 and WAT_0016 stay candidates with certainty approved (B3); the water balance model and the snapshot water readings run for scenario use (C1, C2); D1: next, make evaporation and transpiration change with site climate. Opened 2026-12-03 with the water balance build (thread "Track water use per kg against other methods"). Ajit approved Batch 029 B1 (build) and B2 (per kg plant, fish and both). This batch holds the values the build uses. All are candidates. The rule used: approve for scenario use when the value is sourced and labelled, even at low confidence (Ajit, 2026-12-01: run low-confidence values as ranges).

Evidence: `data/sources/research_reports/markdown/Aquaponics water use per kg compared.md`. Summary: [[Learnings/Water Use Compared|Water Use Compared]].

## A. Values (catalog, scenario use)

| # | Value | Source, tier, confidence | Recommendation |
|---|---|---|---|
| A1 | Lettuce evapotranspiration 10.2-20.8 L per kg fresh (`species_sizing_v0.json`) | Calone 2019 WUE; Tier 1, medium, corroborated (Pennisi, Barbosa) | **Approve for scenario use** |
| A2 | Basil evapotranspiration 27.6 L per kg fresh | Pennisi 2020, derived; Tier 1, low, single source | **Approve for scenario use; run ×2 as a sensitivity case** |
| A3 | Fish-side evaporation 0.0018 of fish-side water per day (`fish_side_evaporation_fraction_per_day`) | Calone 2019 Table 2, derived; Tier 1, low; cross-checked with Howell 2026 pan evaporation | **Approve for scenario use** |
| A4 | Sludge water 34.2-51.3 L per kg feed (`sludge_water_l_per_kg_feed`) | Zhu 2024, derived; Tier 1, low, single source | **Approve for scenario use** |
| A5 | Hydroponic flush 10 % of evapotranspiration (`hydroponic_flush_fraction_of_transpiration`) | Barbosa 2015 modelling assumption; Tier 1, low | **Approve for scenario use** |
| A6 | Deliberate exchange 0 per day (`deliberate_exchange_fraction_per_day`) | Design choice, labelled | **Approve** |

## B. Truths (2 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| B1 | WAT_0015: Calone 2019 RAS evaporation by component (biofilter 17.7, sump 6.7, fish tanks 5.8 L/day) | Tier 1, low, corroborated | **Keep as candidate** |
| B2 | WAT_0016: Zhu 2024, 154 L/kg feed exchange; sludge 3-4.5 % of RAS volume a day | Tier 1, low, single source | **Keep as candidate** |
| B3 | GRADE certainty for both as recorded | — | **Approve** |

## C. Model

| # | Item | Recommendation |
|---|---|---|
| C1 | `src/water_balance.py` replaces the 1.5 % make-up rule in the configurator. The rule stays as a fallback when a term is missing, and as a cross-check. | **Approve for scenario use** |
| C2 | The farm day snapshot shows six water-use readings (L/day by cause), and the dashboard picks them up | **Approve** |

## D. Question for Ajit

- **D1. What next for water?** Recommended: make evaporation and transpiration change with site climate (air temperature, humidity, radiation), starting with a sourced reference evapotranspiration method. Without it, a hot, dry Karnataka summer uses as much water per kg as a Dutch winter. Alternative: add a cooling-pad water figure first, because fan-pad cooling in Karnataka evaporates water too.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
