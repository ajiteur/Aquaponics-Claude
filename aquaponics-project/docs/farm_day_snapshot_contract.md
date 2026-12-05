# Farm day snapshot contract (v0)

Status: candidate, 2026-12-03. Step 0 of the game design in
`knowledge-vault/Project/Game Design Proposal.md`. It serves the farm path too.

## Purpose

A farm day snapshot is one JSON object for one simulated day. It shows every
layer of the farm and gives each value a trust mark. A game screen, a dashboard
or a farm report reads the snapshot. It does not read the engine's internal state.

## Limits

- A snapshot is derived runtime output. It is a scenario estimate, not validated, and never canon.
- The snapshot adds no number. It only reorganises the day state of `src/simulate_day.py`.
- It does not hold `saleable_harvest_mass_kg` in any layer. A harvest event keeps the engine's own null value.
- The money layer is fixture cost pressure only. It is not total operating cost, revenue or profit.

## How to run

From the `aquaponics-project` folder:

```
python src/farm_day_snapshot.py data/simulation/scenarios/basil_raft_crop_cycle.json 28
```

The output is JSON Lines, one snapshot per line, day 1 first. The default path is
`data/simulation/results/local_runs/snapshots/<scenario_id>_<N>d.jsonl`. Git ignores
that folder. Use `--out` to write somewhere else.

## Shape

Schema: `schemas/farm_day_snapshot.schema.json`.

| Key | Content |
|---|---|
| `snapshot_version` | `farm_day_snapshot_v0` |
| `scenario_id`, `day` | Which run and which day |
| `estimate_status`, `label` | `scenario_estimate`, "Scenario estimate, not validated." |
| `layers` | `site`, `water`, `fish`, `plants`, `equipment`, `money`, `controls` |
| `events` | Events of the day. v0 has `harvest` only. |
| `hourly` | `pH_band`: per water loop, 24 rows of `{hour, pH_low, pH_high}` (lowest and highest sensitivity case at the end of each hour). Empty when the scenario has no pH swing. |
| `trust_summary` | A count of readings per status, and a list of gaps |

Each reading in a layer is `{value, unit, status, basis}`.

## Trust status

| Status | Meaning |
|---|---|
| `modelled` | A model updates the value every day. The model can still be a candidate; `basis` names it. |
| `scenario_input` | The scenario file sets the value and the engine holds it. Later phases make these player controls. |
| `placeholder` | A fixed or stand-in value with no evidence. The game must show it as a gap. |
| `not_modelled` | The engine has no value. The value is null. It is never guessed. |

The status comes from a fixed field table in `src/farm_day_snapshot.py`. For a
value with a model basis in the state, a basis that contains `placeholder` gives
`placeholder`, and `scenario_direct_input` gives `scenario_input`.

## Readings in v0

- **site:** `crop_system_type`, `air_temperature_c`
- **water:** `water_temperature_c`, `dissolved_oxygen_mg_L`, `tan_mg_L`, `unionized_nh3_mg_L`, `nitrite_mg_L`, `nitrate_mg_L`, `pH`, `alkalinity_mg_L_as_CaCO3`, `base_dose_g_total`
- **water, per loop (daily pH swing):** `<loop>_loop_pH_daily_min`, `<loop>_loop_pH_daily_max`, `<loop>_loop_pH_swing_low`, `<loop>_loop_pH_swing_high`, `<loop>_loop_co2_daily_max_mg_L`. The loop is `coupled`, or `fish` and `plant` when `system.loop_type` is `decoupled`.
- **water, plant loop (decoupled only):** `plant_loop_nitrate_mg_L`, `plant_loop_pH`, `plant_loop_fish_water_in_l`, `plant_loop_fish_water_n_g`, `plant_loop_salts_n_g`, `plant_loop_fish_water_share_of_n`, `plant_loop_acid_demand_g_CaCO3_eq`. In a decoupled scenario the other water readings are the fish loop.
- **water, water use (src/water_balance.py):** `water_makeup_l` (total), `water_transpiration_l`, `water_evaporation_l`, `water_sludge_l`, `water_flush_l`, `water_exchange_l`, all in L/d at the catalog mid values. Flush is counted only for a decoupled plant loop. Litres per kg are reported by `scripts/configure_system.py`, not per day.
- **fish:** `species_id`, `count`, `mortality_count`, `age_days`, `average_weight_g`, `total_biomass_kg`, `daily_biomass_gain_kg`, `daily_feed_kg`, `fcr_used`, `temperature_factor`, `oxygen_factor`, `ammonia_factor`
- **fish, deaths (scenario block `fish_mortality`, candidate, Batch 043):** `deaths_today`. With the block, `count` and `mortality_count` are `modelled` (src/fish_mortality.py); without it they keep the scenario value.
- **plants:** `species_id`, `plant_count`, `days_since_transplant`, `harvestable_cut_mass_g_per_plant`, `average_biomass_g`, `plant_growth_score`, `nitrate_availability_score`, `density_factor`, `light_factor`
- **equipment:** `daily_energy_kwh`
- **money:** `daily_operating_cost`
- **controls:** `feed_rate_percent_body_weight_per_day`, `water_top_up_l_per_day`, `base_dosing_enabled`, `aerator_hours_per_day`, `heater_hours_per_day`, `lights_hours_per_day`

## Daily pH swing per loop

The daily model holds one pH per day. When the scenario has `water_chemistry.ph_swing`
(and the `carbonate_alkalinity_buffer` model), `src/simulate_day.py` runs the candidate
`diel_co2_ph_swing` model (`src/ph_swing.py`) for each loop. It writes
`derived.ph_swing`. The daily pH, alkalinity and CO2 do not change.

- **Coupled:** one loop, `coupled`, with all the water, feed and nitrification.
- **Decoupled:** the daily water state is the fish loop, `fish`. The plant loop, `plant`,
  takes its `volume_l`, `pH` and `alkalinity_mg_L_as_CaCO3` from the scenario's `plant_loop`
  block (the daily plant-loop state, `src/decoupled_loop.py`), or from
  `water_chemistry.ph_swing.plant_loop` where that is given. A plant loop with no feed has no
  CO2 production, so its pH is held. Its readings have the status `scenario_input`.

## Decoupled plant loop

When `system.loop_type` is `decoupled`, `src/simulate_day.py` keeps a second water loop in
the scenario's top-level `plant_loop` block (`src/decoupled_loop.py`, candidate). Plants take
their N from that loop, not from the fish loop, so the fish loop gets no plant-uptake
alkalinity back. Fish water goes one way to the plant loop and counts as fish-loop water
exchange. Salts top the plant-loop nitrate up to its target, and acid holds its pH. The day
writes `derived.plant_loop`. Example scenario:
`data/simulation/scenarios/basil_raft_decoupled_ph_swing.json`.
- **No swing configured:** the readings are `not_modelled` and stay visible as gaps.

`pH_daily_min` and `pH_daily_max` are the lowest and the highest value over all
sensitivity cases (feeding peak x fish O2 per kg feed). The swing is context. It is not a
fish-safety or aeration-adequacy claim.

Example scenario: `data/simulation/scenarios/basil_raft_crop_cycle_ph_swing.json`.

## How to change the contract

1. Add or change the row in `FIELDS` in `src/farm_day_snapshot.py`.
2. Run `python -m unittest tests.test_farm_day_snapshot`.
3. Change the version string only when a reading is removed or renamed.

## Next steps (not in v0)

- Player actions as daily inputs: change a control, then step one day.
- Nitrite as a modelled two-step path.
- Site models (heat, light, oxygen balance) and catalog costs in the snapshot.
- Events beyond harvest: power cut, pump failure, heat wave.
