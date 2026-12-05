#!/usr/bin/env python3
"""Build one farm snapshot per simulated day: every layer, every value, with a trust mark.

This is step 0 of the game design (knowledge-vault/Project/Game Design Proposal.md)
and the contract in docs/farm_day_snapshot_contract.md. A snapshot reorganises the
day state that src/simulate_day.py already writes. It does not change any model
and it adds no number of its own.

Each reading is {value, unit, status, basis}. The status says how far the value
can be trusted in play:

    modelled        a model updates it every day (the model can still be a candidate)
    scenario_input  set in the scenario file and held; a player control later
    placeholder     a fixed or stand-in value with no evidence behind it
    not_modelled    the engine has no value; shown as a gap, never guessed

Usage (from the aquaponics-project folder):
    python src/farm_day_snapshot.py <scenario_path> <num_days> [--out <path.jsonl>]

The output is JSON Lines: one snapshot per line, day 1 first. Default path:
data/simulation/results/local_runs/snapshots/<scenario_id>_<N>d.jsonl. Only the Python
standard library is used.
"""

from __future__ import annotations

import argparse
import json
import shutil
import tempfile
from pathlib import Path
from typing import Any

import feeding_schedule
import fish_stages
import water_balance

PROJECT_ROOT = Path(__file__).resolve().parent.parent
COMPONENTS_CATALOG = PROJECT_ROOT / "data" / "catalog" / "components_v0.json"
SPECIES_CATALOG = PROJECT_ROOT / "data" / "catalog" / "species_sizing_v0.json"
SNAPSHOT_DIR = PROJECT_ROOT / "data" / "simulation" / "results" / "local_runs" / "snapshots"
SNAPSHOT_VERSION = "farm_day_snapshot_v0"
STATUSES = ("modelled", "scenario_input", "placeholder", "not_modelled")
LABEL = "Scenario estimate, not validated."

# Fixed bases for values whose state carries no basis of its own.
NITRITE_BASIS = "nitrite step not modelled: TAN goes straight to nitrate; value fixed at the scenario start"
DO_BASIS = "held at the scenario value; the oxygen balance (src/oxygen_aeration.py) is report-only"
TEMPERATURE_BASIS = "held at the scenario value; the heat model gives demand, not a daily water temperature"
MORTALITY_BASIS = "mortality not modelled (no fish_mortality block in the scenario); count stays at the scenario value"
MORTALITY_MODEL_BASIS = ("fish_mortality_v0_candidate ({case} case): daily background rate from cycle survival plus "
                         "lethal-limit events (src/fish_mortality.py, Batch 043)")
STANDING_BIOMASS_BASIS = "fixed 4 g per plant per day placeholder; only harvestable mass is calibrated"
EQUIPMENT_BASIS = "fixture equipment block (power x hours), not the component catalog"
MONEY_BASIS = (
    "fixture feed and electricity prices, not approved prices; cost per kg comes from "
    "scripts/configure_system.py"
)

# (layer, name, path in the day state, unit, status, basis or path to a basis)
# A status of "auto" means: "modelled", unless the basis says "placeholder" or
# "scenario_direct_input". A basis that starts with "@" is a path in the state.
FIELDS: tuple[tuple[str, str, str, str | None, str, str | None], ...] = (
    ("site", "crop_system_type", "crop_system_type", None, "scenario_input", "context only"),
    ("site", "air_temperature_c", "water_state.air_temperature_c", "degC", "scenario_input", TEMPERATURE_BASIS),
    ("water", "water_temperature_c", "water_state.water_temperature_c", "degC", "scenario_input", TEMPERATURE_BASIS),
    ("water", "dissolved_oxygen_mg_L", "water_state.dissolved_oxygen_mg_L", "mg/L", "scenario_input", DO_BASIS),
    ("water", "tan_mg_L", "water_state.tan_mg_L", "mg/L TAN-N", "auto", "@derived.nitrification.model_basis"),
    ("water", "unionized_nh3_mg_L", "water_state.unionized_nh3_mg_L", "mg/L NH3", "auto", "@derived.nitrification.model_basis"),
    ("water", "nitrite_mg_L", "water_state.nitrite_mg_L", "mg/L", "placeholder", NITRITE_BASIS),
    ("water", "nitrate_mg_L", "water_state.nitrate_mg_L", "mg/L", "auto", "@derived.nitrate_sinks.model_basis"),
    ("water", "pH", "water_state.pH", None, "auto", "@derived.ph_buffer.model_basis"),
    ("water", "alkalinity_mg_L_as_CaCO3", "water_state.alkalinity_mg_L_as_CaCO3", "mg/L as CaCO3", "auto", "@derived.ph_buffer.model_basis"),
    ("water", "base_dose_g_total", "derived.ph_buffer.base_dose_g_total", "g", "auto", "@derived.ph_buffer.model_basis"),
    ("fish", "species_id", "fish_batch.species_id", None, "scenario_input", None),
    ("fish", "count", "fish_batch.count", "fish", "scenario_input", MORTALITY_BASIS),
    ("fish", "mortality_count", "fish_batch.mortality_count", "fish", "placeholder", MORTALITY_BASIS),
    ("fish", "age_days", "fish_batch.age_days", "d", "modelled", "one day added per step"),
    ("fish", "average_weight_g", "fish_batch.average_weight_g", "g", "auto", "@derived.fish_growth_basis"),
    ("fish", "total_biomass_kg", "fish_batch.total_biomass_kg", "kg", "auto", "@derived.fish_growth_basis"),
    ("fish", "daily_biomass_gain_kg", "derived.daily_fish_biomass_gain_kg", "kg/d", "auto", "@derived.fish_growth_basis"),
    ("fish", "daily_feed_kg", "derived.daily_feed_kg", "kg/d", "auto", "@derived.fish_feed_rate_basis"),
    ("fish", "fcr_used", "derived.fish_fcr_used", "kg feed/kg gain", "auto", "@derived.fish_growth_basis"),
    ("fish", "temperature_factor", "derived.fish_temperature_factor", "0-1", "auto", "@derived.fish_growth_basis"),
    ("fish", "oxygen_factor", "derived.fish_oxygen_factor", "0-1", "auto", "@derived.fish_growth_basis"),
    ("fish", "ammonia_factor", "derived.fish_ammonia_factor", "0-1", "auto", "@derived.fish_growth_basis"),
    ("plants", "species_id", "plant_crop.species_id", None, "scenario_input", None),
    ("plants", "plant_count", "plant_crop.plant_count", "plants", "scenario_input", None),
    ("plants", "days_since_transplant", "plant_crop.days_since_transplant", "d", "modelled", "one day added per step; reset at harvest"),
    ("plants", "harvestable_cut_mass_g_per_plant", "plant_crop.harvestable_cut_mass_g_per_plant", "g/plant", "auto", "@plant_crop.harvest_calibration.basis"),
    ("plants", "average_biomass_g", "plant_crop.average_biomass_g", "g/plant", "placeholder", STANDING_BIOMASS_BASIS),
    ("plants", "plant_growth_score", "derived.plant_growth_score", "0-1", "modelled", "species profile scores for water, pH, temperature and nitrate"),
    ("plants", "nitrate_availability_score", "derived.nitrate_availability_score", "0-1", "auto", "@derived.nitrate_uptake_basis"),
    ("plants", "density_factor", "plant_crop.yield_response_factors.density_factor", "factor", "auto", "@plant_crop.yield_response_factors.basis"),
    ("plants", "light_factor", "plant_crop.yield_response_factors.light_factor", "factor", "auto", "@plant_crop.yield_response_factors.basis"),
    ("equipment", "daily_energy_kwh", "derived.daily_energy_kwh", "kWh/d", "placeholder", EQUIPMENT_BASIS),
    ("money", "daily_operating_cost", "derived.daily_operating_cost", "scenario currency/d", "placeholder", MONEY_BASIS),
    ("controls", "feed_rate_percent_body_weight_per_day", "feeding.feed_rate_percent_body_weight_per_day", "%BW/d", "scenario_input", "player control in a later phase"),
    ("controls", "water_top_up_l_per_day", "operations_policy.water_top_up_l_per_day", "L/d", "scenario_input", "player control in a later phase"),
    ("controls", "base_dosing_enabled", "operations_policy.base_dosing_enabled", None, "scenario_input", "player control in a later phase"),
    ("controls", "aerator_hours_per_day", "equipment.aerator_hours_per_day", "h/d", "scenario_input", "player control in a later phase"),
    ("controls", "heater_hours_per_day", "equipment.heater_hours_per_day", "h/d", "scenario_input", "player control in a later phase"),
    ("controls", "lights_hours_per_day", "equipment.lights_hours_per_day", "h/d", "scenario_input", "player control in a later phase"),
)

LAYERS = ("site", "water", "fish", "plants", "equipment", "money", "controls")

# Daily pH swing readings, one set per water loop (src/ph_swing.py): (name, key in the loop summary, unit).
# Loops: "coupled", or "fish" and "plant" in a decoupled system. Reading names: <loop>_loop_<name>.
PH_SWING_READINGS = (
    ("pH_daily_min", "pH_min", None),
    ("pH_daily_max", "pH_max", None),
    ("pH_swing_low", "pH_swing_low", "pH units"),
    ("pH_swing_high", "pH_swing_high", "pH units"),
    ("co2_daily_max_mg_L", "co2_max_mg_L", "mg/L CO2"),
)
PH_SWING_BASIS = (
    "diel_co2_ph_swing_candidate: lowest and highest value over {n} sensitivity cases "
    "(feeding peak x fish O2 per kg feed); context, not a fish-safety claim"
)
PH_HELD_BASIS = "pH held at the scenario value: no feed or CO2 production in this loop, so no swing is modelled"
PH_SWING_MISSING = "no water_chemistry.ph_swing in the scenario (it needs the carbonate_alkalinity_buffer model)"

# Plant loop of a decoupled system (src/decoupled_loop.py): (name, key in derived.plant_loop, unit, status).
# Shown only when system.loop_type is "decoupled"; the water readings above are then the fish loop.
PLANT_LOOP_READINGS = (
    ("plant_loop_nitrate_mg_L", "nitrate_end_mg_L", "mg/L NO3-N", "modelled"),
    ("plant_loop_pH", "pH_held", None, "scenario_input"),
    ("plant_loop_fish_water_in_l", "fish_water_in_l", "L/d", "scenario_input"),
    ("plant_loop_fish_water_n_g", "fish_water_n_g", "g N/d", "modelled"),
    ("plant_loop_salts_n_g", "salts_n_g", "g N/d", "modelled"),
    ("plant_loop_fish_water_share_of_n", "fish_water_share_of_n_supplied", "0-1", "modelled"),
    ("plant_loop_acid_demand_g_CaCO3_eq", "acid_demand_g_CaCO3_eq", "g CaCO3 eq/d", "modelled"),
)
PLANT_LOOP_BASIS = ("decoupled_plant_loop_candidate: fish water in, growth-based plant N uptake, salts top up "
                    "nitrate to its target; pH held by dosing")
PLANT_LOOP_MISSING = "decoupled scenario, but the day state has no plant-loop result"


def get_path(state: dict[str, Any], path: str) -> Any:
    """Return the value at a dotted path, or None when any step is missing."""
    node: Any = state
    for key in path.split("."):
        if not isinstance(node, dict) or key not in node:
            return None
        node = node[key]
    return node


def resolve_status(status: str, basis: str | None) -> str:
    if status != "auto":
        return status
    text = (basis or "").lower()
    if "placeholder" in text:
        return "placeholder"
    if "scenario_direct_input" in text:
        return "scenario_input"
    return "modelled"


def reading(state: dict[str, Any], path: str, unit: str | None, status: str, basis: str | None) -> dict[str, Any]:
    value = get_path(state, path)
    if basis and basis.startswith("@"):
        basis = get_path(state, basis[1:])
        basis = str(basis) if basis is not None else None
    if value is None:
        return {"value": None, "unit": unit, "status": "not_modelled", "basis": basis or "no value in the day state"}
    return {"value": value, "unit": unit, "status": resolve_status(status, basis), "basis": basis}


def ph_swing_loops(state: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    """The loop summaries of the day and the loop ids to show (from the summary, else from loop_type)."""
    loops = get_path(state, "derived.ph_swing.loops") or {}
    if loops:
        return loops, list(loops)
    return {}, ["fish", "plant"] if get_path(state, "system.loop_type") == "decoupled" else ["coupled"]


def ph_swing_readings(loops: dict[str, Any], loop_ids: list[str]) -> dict[str, dict[str, Any]]:
    out = {}
    for loop_id in loop_ids:
        summary = loops.get(loop_id)
        for name, key, unit in PH_SWING_READINGS:
            if summary is None:
                r = {"value": None, "unit": unit, "status": "not_modelled", "basis": PH_SWING_MISSING}
            elif summary["swing_basis"] == "no_co2_production_in_loop_pH_held":
                r = {"value": summary[key], "unit": unit, "status": "scenario_input", "basis": PH_HELD_BASIS}
            else:
                r = {"value": summary[key], "unit": unit, "status": "modelled",
                     "basis": PH_SWING_BASIS.format(n=summary["case_count"])}
            out[f"{loop_id}_loop_{name}"] = r
    return out


def plant_loop_readings(state: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Plant-loop readings of a decoupled system; empty for a coupled one."""
    if get_path(state, "system.loop_type") != "decoupled":
        return {}
    loop = get_path(state, "derived.plant_loop")
    out = {}
    for name, key, unit, status in PLANT_LOOP_READINGS:
        value = None if loop is None else loop.get(key)
        if value is None:
            out[name] = {"value": None, "unit": unit, "status": "not_modelled",
                         "basis": PLANT_LOOP_MISSING if loop is None else "no value in the plant-loop result"}
        else:
            out[name] = {"value": value, "unit": unit, "status": status, "basis": PLANT_LOOP_BASIS}
    return out


# Daily make-up water by cause (src/water_balance.py), at the catalog mid values (Approval Batch 030).
WATER_USE_READINGS = (
    ("water_makeup_l", None),
    ("water_transpiration_l", "transpiration_l"),
    ("water_evaporation_l", "evaporation_l"),
    ("water_sludge_l", "sludge_l"),
    ("water_flush_l", "flush_l"),
    ("water_exchange_l", "exchange_l"),
)
WATER_USE_BASIS = ("water_balance_candidate (Batch 030): today's cut-mass gain x evapotranspiration per kg fresh, "
                   "fish-side water x evaporation fraction, today's feed x sludge water per kg feed, catalog mid "
                   "values; the daily scenario has no site climate table, so the climate-driven transpiration "
                   "of the configurator (Batch 031) is not used here")


def _mid(spec: dict | None) -> float | None:
    if not spec or spec.get("low") is None or spec.get("high") is None:
        return None
    return (float(spec["low"]) + float(spec["high"])) / 2


def water_use_readings(state: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Litres of water bought today, by cause. Not modelled when an input is missing."""
    rules = json.loads(COMPONENTS_CATALOG.read_text(encoding="utf-8"))["design_rules"]
    plants = json.loads(SPECIES_CATALOG.read_text(encoding="utf-8"))["plants"]
    species = get_path(state, "plant_crop.species_id")
    et_spec = next((p["sizing"].get("evapotranspiration_l_per_kg_fresh") for p in plants
                    if species in (p["species_key"], "plant_" + p["species_key"])), None)
    gain_g = get_path(state, "plant_crop.last_daily_cut_gain_g_per_plant")
    count = get_path(state, "plant_crop.plant_count")
    volume_l = get_path(state, "system.water_volume_l") or 0.0
    decoupled = get_path(state, "system.loop_type") == "decoupled"
    if decoupled:  # water_state is the fish loop; the plant loop is its own block
        fish_side_l = volume_l
        system_l = volume_l + (get_path(state, "plant_loop.volume_l") or 0.0)
    else:
        fish_side_l = volume_l - (get_path(state, "system.plant_zone_volume_l") or 0.0)
        system_l = volume_l
    plant_kg_day = gain_g * count / 1000.0 if gain_g is not None and count is not None else None
    wb = water_balance.daily_water_balance(
        plant_kg_yr=plant_kg_day * 365.0 if plant_kg_day is not None else None, fish_kg_yr=None,
        feed_kg_day=get_path(state, "derived.daily_feed_kg"), system_water_m3=system_l / 1000.0,
        fish_side_water_m3=fish_side_l / 1000.0, et_l_per_kg_fresh=_mid(et_spec),
        evaporation_fraction_per_day=_mid(rules.get("fish_side_evaporation_fraction_per_day")),
        sludge_l_per_kg_feed=_mid(rules.get("sludge_water_l_per_kg_feed")),
        flush_fraction=_mid(rules.get("hydroponic_flush_fraction_of_transpiration")) or 0.0 if decoupled else 0.0,
        exchange_fraction_per_day=_mid(rules.get("deliberate_exchange_fraction_per_day")) or 0.0)
    out = {}
    for name, term in WATER_USE_READINGS:
        value = wb["total_l_per_day"] if term is None else wb["terms_l_per_day"][term]
        if value is None:
            out[name] = {"value": None, "unit": "L/d", "status": "not_modelled",
                         "basis": "water balance input missing: " + ", ".join(wb["missing_terms"])}
        else:
            out[name] = {"value": value, "unit": "L/d", "status": "modelled", "basis": WATER_USE_BASIS}
    return out


# Fish life-stage readings (src/fish_stages.py, candidate model, Approval Batch 036): (name, unit).
FISH_STAGE_READINGS = (
    ("life_stage", None),
    ("stocking_density_kg_m3", "kg/m3"),
    ("density_limit_kg_m3", "kg/m3"),
    ("density_share_of_limit", "0-1+"),
    ("respiration_o2_kg_per_day", "kg O2/d"),
)
FISH_STAGE_BASIS = ("fish_stage_models candidate (Batch 036): stage from weight bands (FST_0007); density = fish biomass / "
                    "fish tank volume; limit for the system's density context ({context}, {facts}); respiration from "
                    "the size-by-temperature table (FST_0009), fish only, not total oxygen demand")


def fish_stage_readings(state: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Life stage, tank density against its limit, and fish respiration. Not modelled when data is missing."""
    species = get_path(state, "fish_batch.species_id") or ""
    weight = get_path(state, "fish_batch.average_weight_g")
    biomass = get_path(state, "fish_batch.total_biomass_kg")
    tank_l = get_path(state, "system.fish_tank_volume_l")
    temp = get_path(state, "water_state.water_temperature_c")
    try:
        model = fish_stages.load_model()
        context = fish_stages.density_context(state, model)
        limit = fish_stages.density_limit(species, context, model)
    except KeyError as err:
        return {name: {"value": None, "unit": unit, "status": "not_modelled", "basis": str(err)}
                for name, unit in FISH_STAGE_READINGS}
    basis = FISH_STAGE_BASIS.format(context=context, facts=", ".join(limit["fact_ids"]))
    density = round(biomass / (tank_l / 1000.0), 2) if biomass is not None and tank_l else None
    cohorts = get_path(state, "fish_batch.cohorts")
    if cohorts:
        # Staggered tanks (Batch 041): the fullest tank sets the density.
        density = round(max(c["total_biomass_kg"] / (c["tank_volume_l"] / 1000.0) for c in cohorts), 2)
        basis += "; fullest of the staggered tanks"
    o2 = fish_stages.oxygen_kg_per_day(species, weight, temp, biomass, model) if None not in (weight, temp, biomass) else None
    values = {
        "life_stage": fish_stages.stage_for_weight(species, weight, model) if weight is not None else None,
        "stocking_density_kg_m3": density,
        "density_limit_kg_m3": limit["high"],
        "density_share_of_limit": round(density / limit["high"], 3) if density is not None else None,
        "respiration_o2_kg_per_day": o2,
    }
    out = {}
    for name, unit in FISH_STAGE_READINGS:
        if values[name] is None:
            out[name] = {"value": None, "unit": unit, "status": "not_modelled", "basis": "input missing in the day state"}
        else:
            out[name] = {"value": values[name], "unit": unit, "status": "modelled", "basis": basis}
    return out


# Feeding plan readings (src/feeding_schedule.py, candidate model, Approval Batch 039): (name, plan key, unit).
FEEDING_READINGS = (
    ("feed_plan_kg_per_day", "feed_kg_per_day", "kg/d"),
    ("feed_plan_ration_pct_bw", "ration_pct_bw", "%BW/d"),
    ("appetite_share", "appetite_share", "0-1"),
    ("meals_per_day", "meals_per_day", "meals/d"),
    ("meal_times", "meal_times", None),
    ("pellet_size", "pellet", None),
    ("feeding_status", "status", None),
)


def feeding_readings(state: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """The feeding plan: the day's plan when the engine fed by it, else the plan for the fish as they are now."""
    plan = get_path(state, "derived.feeding_plan")
    note = "the plan the engine fed today"
    if not plan:
        fish = state.get("fish_batch") or {}
        water = state.get("water_state") or {}
        try:
            plan = feeding_schedule.daily_plan(
                fish.get("species_id") or "", fish["average_weight_g"], fish["count"], water["water_temperature_c"],
                water.get("dissolved_oxygen_mg_L"), water.get("unionized_nh3_n_mg_L"),
                (state.get("feeding") or {}).get("feeding_window_h"))
        except (KeyError, TypeError) as err:
            return {name: {"value": None, "unit": unit, "status": "not_modelled", "basis": f"feeding plan: {err}"}
                    for name, _, unit in FEEDING_READINGS}
        note = "plan for the fish as they are now; the engine fed the scenario ration"
    basis = f"{plan['basis']}; {note}; confidence {plan['confidence']}"
    out = {}
    for name, key, unit in FEEDING_READINGS:
        value = plan.get(key)
        if isinstance(value, list):
            value = ", ".join(value) or "none"
        out[name] = ({"value": None, "unit": unit, "status": "not_modelled", "basis": "no sourced value (gap)"}
                     if value is None else {"value": value, "unit": unit, "status": "modelled", "basis": basis})
    return out


MOTOR_BASIS = "motor_control_v0 (candidate): hourly DO balance with the pump and aerator on/off rules (src/motor_control.py)"
MOTOR_READINGS = (
    # (layer, name, key in derived.motors, unit)
    ("water", "dissolved_oxygen_min_mg_L", "mid.do_min_mg_L", "mg/L"),
    ("water", "hours_below_fish_do_floor", "mid.hours_below_mg_L.fish_operating_floor", "h/d"),
    ("water", "dissolved_oxygen_min_high_demand_mg_L", "high_demand.do_min_mg_L", "mg/L"),
    ("equipment", "pump_on_hours", "mid.pump_on_hours", "h/d"),
    ("equipment", "aerator_on_hours", "mid.aerator_on_hours", "h/d"),
    ("equipment", "pump_kwh", "pump_kwh", "kWh/d"),
    ("equipment", "aerator_kwh", "aerator_kwh", "kWh/d"),
)


def motor_readings(state: dict[str, Any], layers: dict[str, dict[str, Any]]) -> list[float]:
    """Pump and aerator readings when the scenario runs motor_control; returns the hourly DO (else [])."""
    motors = get_path(state, "derived.motors")
    if not motors:
        return []
    layers["water"]["dissolved_oxygen_mg_L"].update(status="modelled", basis=MOTOR_BASIS + "; daily mean")
    for layer, name, key, unit in MOTOR_READINGS:
        layers[layer][name] = {"value": get_path(motors, key), "unit": unit, "status": "modelled", "basis": MOTOR_BASIS}
    return motors["mid"]["hourly_do_mg_L"]


def mortality_readings(state: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Fish count and deaths when the fish deaths model ran today (candidate, Batch 043); else no change."""
    summary = get_path(state, "derived.fish_mortality")
    if not summary:
        return {}
    basis = MORTALITY_MODEL_BASIS.format(case=summary["case"])
    return {
        "count": {"value": get_path(state, "fish_batch.count"), "unit": "fish", "status": "modelled", "basis": basis},
        "mortality_count": {"value": get_path(state, "fish_batch.mortality_count"), "unit": "fish",
                            "status": "modelled", "basis": basis},
        "deaths_today": {"value": summary["deaths"], "unit": "fish", "status": "modelled", "basis": basis},
        "lethal_events_today": {"value": len(summary["events"]), "unit": "events", "status": "modelled",
                                "basis": basis + "; events: " + (", ".join(e["event"] for e in summary["events"]) or "none")},
    }


def build_snapshot(state: dict[str, Any]) -> dict[str, Any]:
    """Turn one day state from simulate_day.py into a farm snapshot."""
    layers: dict[str, dict[str, Any]] = {name: {} for name in LAYERS}
    for layer, name, path, unit, status, basis in FIELDS:
        layers[layer][name] = reading(state, path, unit, status, basis)
    loops, loop_ids = ph_swing_loops(state)
    layers["water"].update(ph_swing_readings(loops, loop_ids))
    layers["water"].update(plant_loop_readings(state))
    layers["water"].update(water_use_readings(state))
    layers["fish"].update(fish_stage_readings(state))
    layers["fish"].update(feeding_readings(state))
    layers["fish"].update(mortality_readings(state))
    hourly_do = motor_readings(state, layers)

    counts = {s: 0 for s in STATUSES}
    gaps = []
    for layer in LAYERS:
        for name, r in layers[layer].items():
            counts[r["status"]] += 1
            if r["status"] in ("placeholder", "not_modelled"):
                gaps.append({"reading": f"{layer}.{name}", "status": r["status"], "basis": r["basis"]})

    harvest = get_path(state, "derived.harvest_event_today")
    return {
        "snapshot_version": SNAPSHOT_VERSION,
        "scenario_id": state.get("scenario_id"),
        "day": get_path(state, "time.day"),
        "estimate_status": "scenario_estimate",
        "label": LABEL,
        "layers": layers,
        "events": [{"kind": "harvest", **harvest}] if harvest else [],
        "hourly": {"pH_band": {loop_id: summary["hourly_pH_band"] for loop_id, summary in loops.items()},
                   **({"dissolved_oxygen_mg_L": hourly_do} if hourly_do else {})},
        "trust_summary": {"counts": counts, "gaps": gaps},
    }


def run_snapshots(scenario_path: Path, num_days: int) -> list[dict[str, Any]]:
    """Run the scenario day by day and return one snapshot per day."""
    from simulate_crop_cycle import run_one_day  # same folder; keeps one way to step a day

    snapshots = []
    with tempfile.TemporaryDirectory() as tmp:
        working = Path(tmp) / "working.json"
        shutil.copyfile(scenario_path, working)
        for _ in range(num_days):
            saved = run_one_day(working)
            shutil.move(str(saved), working)
            snapshots.append(build_snapshot(json.loads(working.read_text(encoding="utf-8"))))
    return snapshots


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("scenario_path")
    parser.add_argument("num_days", type=int)
    parser.add_argument("--out", help="JSON Lines path (default data/simulation/results/local_runs/snapshots/<scenario_id>_<N>d.jsonl)")
    args = parser.parse_args()

    scenario_path = Path(args.scenario_path)
    if not scenario_path.is_absolute():
        scenario_path = PROJECT_ROOT / scenario_path
    snapshots = run_snapshots(scenario_path, args.num_days)

    scenario_id = snapshots[0]["scenario_id"] if snapshots else scenario_path.stem
    out = Path(args.out) if args.out else SNAPSHOT_DIR / f"{scenario_id}_{args.num_days}d.jsonl"
    if not out.is_absolute():
        out = PROJECT_ROOT / out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(s) + "\n" for s in snapshots), encoding="utf-8")
    last = snapshots[-1]["trust_summary"]["counts"] if snapshots else {}
    print(json.dumps({"saved_to": str(out), "days": len(snapshots), "trust_counts_last_day": last}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
