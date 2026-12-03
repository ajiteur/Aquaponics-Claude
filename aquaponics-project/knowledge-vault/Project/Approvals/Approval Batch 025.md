# Approval Batch 025

Status: approved as recommended by Ajit on 2026-12-03 (17:31 Europe/Amsterdam, "approve batch 025 as recommended"), after he merged PR #91. Applied: the daily pH swing runs per loop in the daily simulation for scenario use, report-only (A1-A3); the example scenario inputs are design choices (B1); the gaps in C stay open. No canon value changed. Daily pH swing wired into the daily simulation, per loop. Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-03 entry "Daily pH swing in the daily simulation"). Code: `src/simulate_day.py`, `src/ph_swing.py`, `src/farm_day_snapshot.py`. Contract: `docs/farm_day_snapshot_contract.md`.

This batch adds no new number and no new truth. It asks for the way the approved model ([[Project/Approvals/Approval Batch 024|Approval Batch 024]]) runs inside the daily simulation.

Answer with one line, for example "approve batch 025 as recommended", or name the items you want changed.

## A. How the swing runs each day (scenario use)

| # | Item | Recommendation |
|---|---|---|
| A1 | When a scenario has `water_chemistry.ph_swing` and the pH buffer model, each simulated day runs `diel_co2_ph_swing` for every loop and stores the result in `derived.ph_swing`. It uses the day's start and end alkalinity, the day's CO2, feed and TAN-N nitrified. | **Approve for scenario use, report-only.** The daily pH, alkalinity and CO2 do not change. Without the setting, nothing runs and the snapshot shows the gap. |
| A2 | Coupled: one loop with all the water. Decoupled: the daily water state is the fish loop; the plant loop comes from scenario inputs (`volume_l`, `pH`, `alkalinity_mg_L_as_CaCO3`). | **Approve.** The plant loop has no feed, so it has no CO2 production and its pH is held. The snapshot marks it as a scenario input, not as modelled. |
| A3 | Daily pH min and max per loop = the lowest and highest value over all six sensitivity cases. The hourly band shows the lowest and highest case each hour. | **Approve.** A range, never one value (AGENTS.md 1C style). |

## B. Example scenario (scenario inputs, not values)

| # | Item | Recommendation |
|---|---|---|
| B1 | `basil_raft_crop_cycle_ph_swing.json`: a copy of the basil raft cycle with the pH buffer on, source-water alkalinity 120 mg/L as CaCO3 (equal to the start value) and feeding 08:00-20:00 | **Approve as scenario design choices.** They are not measured site values. Change them per site. |

## C. Known gaps (no action needed now)

- **Decoupled fish-loop alkalinity.** The daily pH buffer still credits plant nitrate uptake to the one water body. In a real decoupled unit that give-back goes to the plant loop. No decoupled daily scenario exists yet. Fix this when one is built.
- **Plant-loop chemistry** (hydroponic acid and nutrient dosing) is not in the daily model. Its pH is a held scenario input.
- **The swing shape** is not checked against measured hourly pH. One week of hourly pH from a real loop, with feeding times, would calibrate it (same ask as Batch 024).

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Decisions Log|Decisions Log]]
