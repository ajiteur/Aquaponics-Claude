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

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT_DIR = PROJECT_ROOT / "data" / "simulation" / "results" / "local_runs" / "snapshots"
SNAPSHOT_VERSION = "farm_day_snapshot_v0"
STATUSES = ("modelled", "scenario_input", "placeholder", "not_modelled")
LABEL = "Scenario estimate, not validated."

# Fixed bases for values whose state carries no basis of its own.
NITRITE_BASIS = "nitrite step not modelled: TAN goes straight to nitrate; value fixed at the scenario start"
DO_BASIS = "held at the scenario value; the oxygen balance (src/oxygen_aeration.py) is report-only"
TEMPERATURE_BASIS = "held at the scenario value; the heat model gives demand, not a daily water temperature"
MORTALITY_BASIS = "mortality not modelled; count stays at the scenario value"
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


def build_snapshot(state: dict[str, Any]) -> dict[str, Any]:
    """Turn one day state from simulate_day.py into a farm snapshot."""
    layers: dict[str, dict[str, Any]] = {name: {} for name in LAYERS}
    for layer, name, path, unit, status, basis in FIELDS:
        layers[layer][name] = reading(state, path, unit, status, basis)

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
