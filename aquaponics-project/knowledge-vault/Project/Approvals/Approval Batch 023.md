# Approval Batch 023

Status: approved as recommended by Ajit on 2026-12-03 (17:05 Europe/Amsterdam, "approve batches 023 and 024 as recommended"). Applied: decoupled build, plant-loop yield ratio, fertiliser saving 0.628 (low confidence, 0 as a case) and plant-loop flow approved for scenario use; DEC_0001 accepted, DEC_0002 stays a candidate; GRADE certainty approved. Decoupled aquaponics (two water loops), 2026-12-03. Summary: [[Learnings/Decoupled Loop Check|Decoupled Loop Check]]. Follows Ajit's choice of plan option 1 on 2026-12-03.

Answer with one line, for example "approve batch 023 as recommended", or name the items you want changed.

## A. Model and design rules (scenario use, candidates)

| # | Item | Recommendation |
|---|---|---|
| A1 | The decoupled build (`system_type: decoupled`): coupled fish loop plus its own biofilter; plant loop with its own pump, hydroponic yield and top-up salts | **Approve for scenario use.** Keeps everything else equal to the coupled unit. |
| A2 | Plant-loop yield = the approved hydroponic ratio 1.21 (1.07-1.54); equal yield always shown | **Approve for scenario use, low confidence.** Monsees 2019 and Kloas 2015 both report hydroponic-level plant output. |
| A3 | Fertiliser saving 0.628 of the hydroponic salts (`decoupled_fertiliser_saving_fraction`), from Monsees 2019; 0 run as a sensitivity case | **Approve for scenario use, low confidence.** One trial, Tier 1, at its own fish-to-plant ratio. |
| A4 | Plant-loop pump flow = fish-loop flow (`decoupled_plant_loop_flow_share` 1.0) | **Approve as a design choice.** No sourced hydroponic flow rate; likely an upper bound. |

## B. Truths (2 candidates)

| # | Truth | Recommendation |
|---|---|---|
| B1 | [[Truths/System Basics/DEC_0001 In decoupled aquaponics (Nile tilapia RAS fed 37% crude protein feed,|DEC_0001]] (Monsees 2019: same lettuce yield as hydroponics, 62.8% fertiliser saved, pH 7.2 and 5.8) | **Accept.** Tier 1, corroborated by Kloas 2015 on yield. |
| B2 | [[Truths/System Basics/DEC_0002 In two lettuce (var. Sucrine) trials, a complemented aquaponic|DEC_0002]] (Delaide 2016: complemented fish water +39% lettuce growth) | **Keep as candidate.** One small trial, tables not read. |
| B3 | GRADE certainty for the 2 as recorded | **Approve.** |

## C. Notes for Ajit

- Decoupling is worth it only if the plant loop really reaches hydroponic yield. At equal yield it costs about ₹10/kg more in Karnataka.
- The farm-gate tilapia price (UQ-024) still decides whether the fish loop pays. Decoupled, the line drops to about ₹109/kg.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
