# Approval Batch 026

Status: approved as recommended by Ajit on 2026-12-03 (23:23 Europe/Amsterdam, "approve batches 026 and 027 as recommended"), after he merged PR #95. Applied: A1-A4 and B1-B3 approved for scenario use in canon; C1-C3 approved in the catalog (C1 and C2 as low-confidence ranges); C4 heat case approved; C5 design choices approved; LET_0001, 0002 and 0004 accepted; LET_0003, 0005 and 0006 stay candidates; D7 certainty approved for all six. The gaps in E stay open. Lettuce crop cycle: lettuce becomes the second modelled base crop. Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-03 entry "Lettuce crop cycle"). Canon: `data/knowledge/species/plants/lettuce.json`. Truths: LET_0001-0006 (`data/knowledge/atomic_facts/lettuce_crop_cycle_facts.json`). Catalog: `data/catalog/species_sizing_v0.json` (lettuce). Scenarios: `data/simulation/scenarios/lettuce_raft_crop_cycle.json` and `..._uvi_feed_ratio.json`. Runs: `configure_lettuce_dwc_karnataka`, `configure_lettuce_dwc_nl`.

Every value below is a candidate. Answer with one line, for example "approve batch 026 as recommended", or name the items you want changed.

## A. Lettuce yield anchor (canon, `crop_cycle_context`)

| # | Item | Value | Source and reliability | Recommendation |
|---|---|---|---|---|
| A1 | Planting density | 30 plants/m² | Anderson et al. 2017 (Tier 1, Cornell aquaponic raft, butterhead 'Flandria'); SRAC 454 gives 29.3 for Bibb lettuce (Tier 1). Corroborated, confidence medium | **Approve for scenario use** |
| A2 | Growing period, transplant to harvest | 26 days (range 21-31) | Mean of Anderson's three trials (31, 23, 23 days, our arithmetic); SRAC 454 Bibb: three weeks. Corroborated, medium | **Approve for scenario use** |
| A3 | Yield anchor per harvest | 5.07 kg/m² (169 g heads) | 30 plants/m² x 169 g mean aquaponic head (Anderson Table 6), our arithmetic. Inside Pantanella 2012's 2.3-5.7 kg/m² (aquaponic romaine, 20 plants/m²). Medium | **Approve for scenario use.** It is head mass, not `saleable_harvest_mass_kg` |
| A4 | Anchor reference conditions | pH 6.95, water 24.8 °C, air 24.0 °C | pH and root-zone temperature: Anderson Table 3 means. Air: the greenhouse day setpoint (measured means 22.4-28.8 °C), a stated assumption | **Approve.** The plant score at these values counts as 100 % of the anchor |

## B. Nitrogen uptake and pH scoring (canon)

| # | Item | Value | Source and reliability | Recommendation |
|---|---|---|---|---|
| B1 | Shoot dry matter fraction | 0.040 (0.039-0.044) | Anderson Table 6, single source, medium | **Approve** |
| B2 | Tissue N | 5.84 % of dry mass (5.68-5.84) | Anderson Table 10, single source, medium. Uptake at the anchor is about 0.46 g N/m²/day, below the 0.83 g total N/m²/day raft removal under romaine at UVI | **Approve** |
| B3 | Coupled-aquaponics pH scoring for lettuce | preferred 5.6-7.0, tolerated 5.5-7.0 | Upper edge 7.0: aquaponic lettuce at pH 6.95 reached 95 % of the pH 5.8 hydroponic head (Anderson); UH extension range 6.0-7.0. Medium | **Approve.** Above pH 7.0 the score is 0: an evidence edge, not an observed failure |

## C. Catalog and heat model (scenario inputs)

| # | Item | Value | Recommendation |
|---|---|---|---|
| C1 | Lettuce yield per year | 23.6-71.2 kg/m²/yr (mid 47.4) | **Approve as a low-confidence range.** Low end: UVI leaf lettuce (heads per year x a borrowed 150 g head). High end: the A3 anchor x 365/26, replanted at once. The two ends are two growing regimes, not a measured spread |
| C2 | Heads per m² per year | 157-421 | **Approve.** Same two regimes; drives seed count only |
| C3 | Catalog density and cycle | 30 plants/m², 21-31 days | **Approve** (same evidence as A1 and A2) |
| C4 | Heat setpoint case `lettuce_anchor_24_19_night_screen` | 24 °C day, 19 °C night, night screen | **Approve.** Anderson's greenhouse setpoints, matching the Cornell CEA 24/19 °C and the lettuce profile |
| C5 | Lettuce scenario design | Basil fixture fish and water, 338 plants on the same 11.25 m² raft; UVI feed-ratio variant at 60 g feed/m²/day (SRAC 454 Bibb example) | **Approve as scenario design choices**, not a farm design |

## D. Truths (all `provisional`, `candidate_pending_user_review`)

| # | Truth | Recommendation |
|---|---|---|
| D1 | LET_0001: 30 plants/m², 35-43 days seed to harvest (Anderson 2017) | **Accept** (corroborated by SRAC 454) |
| D2 | LET_0002: 169 g aquaponic heads vs 178 g hydroponic; about 5.1 kg/m² | **Accept** (corroborated by Pantanella 2012) |
| D3 | LET_0003: dry matter 0.039-0.044, tissue N 5.68-5.84 % | **Keep candidate** (single source) |
| D4 | LET_0004: SRAC 454 Bibb and green leaf design examples | **Accept** (corroborated by Anderson) |
| D5 | LET_0005: Pantanella 2012 romaine yields | **Keep candidate** (abstract only) |
| D6 | LET_0006: UVI leaf lettuce 1,404 cases a year | **Keep candidate.** Gatekeeper change: SRAC 454 comes from the same UVI group, so it is not independent corroboration |
| D7 | GRADE certainty for LET_0001-0006 as recorded (moderate; LET_0005 low) | **Approve** |

## E. Known gaps (no action needed now)

- **Air temperature cliff.** The lettuce profile tolerates air only up to 24 °C, the same as its preferred maximum. Any air above 24 °C scores 0 and halves the plant score. This conflicts with OWQ_0039 (market-quality heads at 31 °C air with 24 °C water) and Anderson (good heads at 25-29 °C day air). The lettuce scenarios run at 24 °C air, so they are not affected. Fix it with the warm-water research, as problems and countermeasures, not a penalty.
- **Nitrate threshold unit.** The 47 mg/L "minimal" nitrate spec (UH CTAHR) does not say if it is nitrate or nitrate-N. The model reads it as nitrate-N, so it may be too strict.
- **No lettuce light or density response.** The density and light factors are fixed at 1.0 and now show as placeholders. Dutch winter light is therefore not applied to lettuce yield (reported as a gap in the NL run).
- **Warm water in Karnataka.** The cost run keeps the tilapia water optimum 27-29 °C. The yield anchor grew at 24.8 °C. See [[Project/Warm Water Lettuce Plan|Warm Water Lettuce Plan]].
- **Prices.** India lettuce seed price is missing.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Species/Lettuce|Lettuce]]
- [[Project/Decisions Log|Decisions Log]]
