# Approval Batch 027

Status: approved as recommended by Ajit on 2026-12-03 (23:23 Europe/Amsterdam, "approve batches 026 and 027 as recommended"), after he merged PR #95. Applied: the decoupled daily plant loop (A1-A6) runs for scenario use; the example scenario and run file are design choices (B1-B3); the findings in C stay open. No canon value changed. Decoupled system in the daily simulation: a second water loop for the plants. Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-03 entry "Decoupled loop run day by day"). Code: `src/decoupled_loop.py`, `src/simulate_day.py`, `src/ph_swing.py`, `src/farm_day_snapshot.py`, `scripts/decoupled_daily_check.py` (`run.bat decoupled_daily_basil`). Contract: `docs/farm_day_snapshot_contract.md`.

This batch adds no new truth and no sourced number. It asks for the way the daily model runs a decoupled unit, and for the example scenario's design choices. Everything is a candidate and a scenario estimate, not validated.

Answer with one line, for example "approve batch 027 as recommended", or name the items you want changed.

## A. How a decoupled unit runs each day (candidate `decoupled_plant_loop`)

| # | Item | Recommendation |
|---|---|---|
| A1 | With `system.loop_type: "decoupled"`, the daily water state is the fish loop. Plants take their N from a second loop (top-level `plant_loop` block), not from the fish loop. So the fish loop gets **no plant-uptake alkalinity back**. | **Approve for scenario use.** This closes the gap in [[Project/Approvals/Approval Batch 025|Batch 025]] C. |
| A2 | Fish water goes one way to the plant loop and is replaced by source water. It counts as fish-loop water exchange, for nitrate and for alkalinity. The fish loop's own exchange (UVI 1.5 %/day) stays as well. | **Approve.** |
| A3 | Plant loop: N in from fish water; growth-based plant uptake as in a coupled loop; salts top nitrate-N up to a target (default: the basil nitrate anchor, 42 mg/L, so the nitrate score stays 1.0); pH held by dosing. Only N is tracked. | **Approve.** P, K, Ca, Fe and micronutrients are not tracked (gap). |
| A4 | Plants are scored at the plant-loop pH and temperature, against the hydroponic pH ranges. | **Approve.** |
| A5 | Plant-loop acid demand = fish-water alkalinity above the plant-loop alkalinity, plus any plant-uptake return. Plant-loop alkalinity, when not given, comes from the held pH with CO2 at air equilibrium. | **Approve, report-only.** The acid is not priced. |
| A6 | The raft area does not count as a nitrifying surface in the fish loop. The fish loop needs its own biofilter. | **Approve.** Same rule as the yearly decoupled build. |

## B. Example scenario and run file (design choices, not values)

| # | Item | Recommendation |
|---|---|---|
| B1 | `basil_raft_decoupled_ph_swing.json`: the coupled pH-swing scenario split into a 5000 L fish loop and a 1000 L plant loop; MBBR 0.253 m³ (same nitrifying capacity as the coupled raft at 8 kg feed/m³/day); plant-loop pH 6.25 (the model's plant-yield set-point) | **Approve as scenario design choices.** |
| B2 | Fish water in = 1.5 % of the plant-loop volume per day (UVI exchange rate, catalog `makeup_water_fraction_per_day`). Basis: fish water replaces the plant loop's water loss (Monsees 2019, DEC_0001: fish water "fully substituted the required water for the nutrient solution"). | **Approve as a design choice.** No sourced plant-loop water loss for basil yet. The run file tests ×3 and ×10. |
| B3 | `runs/decoupled_daily_basil.json`: sensitivity cases (fixture scaled to the Karnataka build per m², the base-dose cap lifted, fish water ×3 and ×10, plant-uptake return 0.5 and 1.0) and the yearly cost cross-check | **Approve.** |

## C. Findings to note (no action needed now)

- **The yearly ₹139/kg holds.** With the daily fish-water N share in place of the 0.628 rule, Karnataka decoupled basil is ₹137.3-140.4/kg (mid). At the build's feed per m², fish water gives 81-95 % of plant N.
- **Base dose cap.** At the build's feed per m², fish loops need about 100 mg/L/day of alkalinity. The model's 30 mg/L/day safeguard (no source) then binds, pH falls and TAN rises. This also hits the coupled unit. **Proposed next step:** replace the cap with a sourced or per-kg-feed rule.
- **Yield.** The daily model has no hydroponic yield gain. At equal feed per m², decoupled harvest = coupled harvest (×1.00-1.01). The yearly ×1.21 (GM_0001) is not tested by the daily run.

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
- [[Learnings/Decoupled Loop Check|Decoupled Loop Check]]
