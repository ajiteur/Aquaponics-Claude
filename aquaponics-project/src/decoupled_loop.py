"""Plant loop of a decoupled system for the daily simulation (candidate, scenario estimate).

In a decoupled system (scenario system.loop_type = "decoupled") the daily water state is the
fish loop: fish tanks, solids removal and their own biofilter. Water goes one way from the fish
loop to a separate plant loop, which has its own pH and is topped up with salts. This module
keeps the plant-loop state in the scenario's top-level "plant_loop" block and steps it one day:

    N in from fish water  = fish water sent today (L) x fish-loop nitrate-N (mg/L)
    plant N uptake        = the same growth-based uptake as a coupled loop, taken from the plant loop
    salts N               = what tops plant-loop nitrate-N back up to its target
    acid demand           = alkalinity that enters the plant loop and must be neutralised to hold pH:
                            fish water above the plant-loop alkalinity, plus any plant-uptake return

Design inputs (scenario "plant_loop" block; each needs a basis in the scenario):
    volume_l                      plant-loop water volume
    fish_water_in_l_per_day       fish water sent to the plant loop each day. Monsees et al. 2019
                                  (DEC_0001): fish water "fully substituted the required water for the
                                  nutrient solution", so the transfer replaces the plant loop's water loss.
    pH                            held plant-loop pH (acid/base dosing)
    nitrate_mg_L                  plant-loop nitrate-N, updated every day
    nitrate_target_mg_L           optional; null uses the plant profile's nitrate anchor
    alkalinity_mg_L_as_CaCO3      optional; null derives it from the held pH with CO2 at air equilibrium
    temp_c                        optional; null uses the fish-loop water temperature

Held pH, no plant-loop drain or flush, no salt other than N is tracked. All outputs are scenario
estimates, not validated. Not a fish-safety, plant-safety or cost claim.
"""

from __future__ import annotations

import ph_buffer
import ph_swing

LABEL = "Scenario estimate, not validated."
REQUIRED = ("volume_l", "fish_water_in_l_per_day", "pH", "nitrate_mg_L")


def nitrate_anchor(plant_profile: dict) -> float | None:
    nr = plant_profile.get("nutrient_response", {})
    anchor = nr.get("aquaponics_nitrate_minimal_spec_mg_L")
    return nr.get("aquaponics_nitrateN_anchor_mg_L") if anchor is None else anchor


def resolve(scenario: dict, plant_profile: dict, fish_temp_c: float, buffer_model: dict | None = None) -> dict:
    """Check the plant_loop block and fill its optional values. Writes derived values back to the block."""
    loop = scenario.get("plant_loop")
    if not isinstance(loop, dict):
        raise ValueError("A decoupled scenario (system.loop_type = decoupled) needs a top-level plant_loop block.")
    missing = [k for k in REQUIRED if loop.get(k) is None]
    if missing:
        raise ValueError("plant_loop needs " + ", ".join(missing))
    if loop["volume_l"] <= 0 or loop["fish_water_in_l_per_day"] < 0:
        raise ValueError("plant_loop.volume_l must be > 0 and fish_water_in_l_per_day >= 0")
    if loop["fish_water_in_l_per_day"] > scenario["system"]["water_volume_l"]:
        raise ValueError("plant_loop.fish_water_in_l_per_day is more than the fish-loop volume")
    temp_c = fish_temp_c if loop.get("temp_c") is None else float(loop["temp_c"])
    target = loop.get("nitrate_target_mg_L")
    target_basis = "scenario_explicit"
    if target is None:
        target, target_basis = nitrate_anchor(plant_profile), "plant_profile_nitrate_anchor"
    if target is None:
        raise ValueError("plant_loop.nitrate_target_mg_L is null and the plant profile has no nitrate anchor")
    if loop.get("alkalinity_mg_L_as_CaCO3") is None:
        buffer_model = buffer_model or ph_buffer.load_model()
        co2_air = ph_swing.air_equilibrium_co2_mg_l(ph_swing.load_model())
        loop["alkalinity_mg_L_as_CaCO3"] = round(ph_buffer.alkalinity_for_ph(float(loop["pH"]), co2_air, temp_c, buffer_model), 3)
        loop["alkalinity_basis"] = "derived: held pH with CO2 at air equilibrium (carbonate_alkalinity_buffer)"
    return {**loop, "temp_c": temp_c, "nitrate_target_mg_L": float(target), "nitrate_target_basis": target_basis}


def step_day(
    loop: dict,
    *,
    fish_nitrate_mg_l: float,
    fish_alkalinity_mg_l: float | None,
    plant_n_uptake_g: float,
    plant_uptake_return_eq_per_mol_n: float = 0.0,
) -> dict:
    """Advance plant-loop nitrate one day. loop: the output of resolve(). Returns the new state and the flows."""
    vol_l = float(loop["volume_l"])
    transfer_l = float(loop["fish_water_in_l_per_day"])
    fish_n_g = transfer_l * fish_nitrate_mg_l / 1000.0
    start_n_g = float(loop["nitrate_mg_L"]) * vol_l / 1000.0
    uptake_g = min(plant_n_uptake_g, start_n_g + fish_n_g)
    after_g = start_n_g + fish_n_g - uptake_g
    target_g = loop["nitrate_target_mg_L"] * vol_l / 1000.0
    salts_g = max(0.0, target_g - after_g)
    end_n_g = after_g + salts_g
    supplied = fish_n_g + salts_g
    alk = float(loop["alkalinity_mg_L_as_CaCO3"])
    fish_alk_g = 0.0 if fish_alkalinity_mg_l is None else transfer_l * max(0.0, fish_alkalinity_mg_l - alk) / 1000.0
    uptake_return_g = plant_uptake_return_eq_per_mol_n * ph_buffer.G_CACO3_PER_G_N_PER_EQ_MOL * uptake_g
    return {
        "model_basis": "decoupled_plant_loop_candidate",
        "estimate_status": "scenario_estimate",
        "label": LABEL,
        "volume_l": vol_l,
        "pH_held": loop["pH"],
        "temp_c": loop["temp_c"],
        "alkalinity_mg_L_as_CaCO3": alk,
        "fish_water_in_l": transfer_l,
        "nitrate_start_mg_L": round(start_n_g * 1000.0 / vol_l, 3),
        "nitrate_end_mg_L": round(end_n_g * 1000.0 / vol_l, 3),
        "nitrate_target_mg_L": loop["nitrate_target_mg_L"],
        "nitrate_target_basis": loop["nitrate_target_basis"],
        "fish_water_n_g": round(fish_n_g, 3),
        "plant_n_uptake_g": round(uptake_g, 3),
        "salts_n_g": round(salts_g, 3),
        "fish_water_share_of_n_supplied": round(fish_n_g / supplied, 4) if supplied > 0 else None,
        "acid_demand_g_CaCO3_eq": round(fish_alk_g + uptake_return_g, 3),
        "acid_demand_terms_g_CaCO3_eq": {"fish_water_alkalinity": round(fish_alk_g, 3),
                                         "plant_uptake_return": round(uptake_return_g, 3)},
    }
