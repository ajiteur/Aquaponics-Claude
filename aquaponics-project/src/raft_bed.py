"""DWC floating raft bed: troughs, rafts, holes per crop, a lift check, spare rafts and a cleaning schedule.

    rafts      ceil(bed area / raft area); troughs from the trough width and length
    holes      plants per m2 (catalog) x raft area; spacing = 100 / sqrt(plants per m2) cm
    load       harvested fresh mass per m2 at harvest (catalog yield, see load_rule)
    lift       raft thickness x 1000 kg/m3 against raft + absorbed water + load; draft and freeboard
    spares     ceil(hold days / planting interval) sets of one planting group's rafts

Crop values come from data/catalog/species_sizing_v0.json and raft rules from
data/knowledge/models/raft_bed_models.json, so a new crop or raft material needs no code change.
Location-agnostic. Scenario estimate, not validated.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "data" / "knowledge" / "models" / "raft_bed_models.json"
SIZING_PATH = ROOT / "data" / "catalog" / "species_sizing_v0.json"
COMPONENTS_PATH = ROOT / "data" / "catalog" / "components_v0.json"
LABEL = "scenario estimate, not validated"
WATER_KG_M3 = 1000.0


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def crop_sizing(crop: str, data: dict | None = None) -> dict:
    data = data or load_json(SIZING_PATH)
    entry = next((x for x in data["plants"] if x["species_key"] == crop), None)
    if entry is None:
        raise KeyError(f"{crop}: not in the species sizing catalog (plants)")
    return entry["sizing"]


def rng(entry: dict | None) -> tuple[float, float] | None:
    if not entry or entry.get("low") is None:
        return None
    return float(entry["low"]), float(entry["high"])


def load_kg_m2(sz: dict) -> dict:
    """Harvested fresh mass per m2 at harvest (model load_rule)."""
    y = rng(sz.get("yield_kg_per_m2_yr"))
    heads = rng(sz.get("heads_per_m2_yr"))
    density = float(sz["planting_density_plants_per_m2"]["low"])
    if y is None:
        return {"low": None, "high": None, "basis": "gap: no yield in the catalog"}
    if heads:
        per_plant = sorted((y[0] / heads[0], y[1] / heads[1]))
        return {"low": round(density * per_plant[0], 2), "high": round(density * per_plant[1], 2),
                "basis": "plants per m2 x yield per head (catalog yield / heads per year)"}
    cyc = rng(sz.get("cycle_days"))
    lo, hi = y[0] * cyc[0] / 365.0, y[1] * cyc[1] / 365.0
    return {"low": round(lo, 2), "high": round(hi, 2), "basis": "yield per year x days between cuts / 365"}


def lift(material: dict, thickness_m: float, load: dict, min_freeboard_share: float) -> dict:
    """Lift and freeboard per m2 for the data-sheet case and, where the model has one, the wet (waterlogged) case."""
    if thickness_m <= 0:
        raise ValueError("raft thickness must be > 0 m")
    dens = material["density_kg_m3"]["high"]
    dry = thickness_m * dens
    cases = {}
    wl = material["water_uptake_vol_fraction"]["high"]
    if wl is not None:
        cases["data_sheet"] = thickness_m * wl * WATER_KG_M3
    if material.get("wet_case_mass_gain_of_dry"):
        cases["wet_home_cut"] = dry * material["wet_case_mass_gain_of_dry"]
    if not cases:
        cases["no_uptake_data"] = 0.0
    out = {"raft_dry_kg_m2": round(dry, 2), "lift_when_sunk_kg_m2": round(thickness_m * WATER_KG_M3, 1), "cases": {}}
    worst_load = load["high"] or 0.0
    for name, water in cases.items():
        mass = dry + water + worst_load
        draft = mass / WATER_KG_M3
        free = thickness_m - draft
        out["cases"][name] = {
            "absorbed_water_kg_m2": round(water, 2), "mass_carried_kg_m2": round(mass, 2),
            "draft_mm": round(draft * 1000, 1), "freeboard_mm": round(free * 1000, 1),
            "floats": free > 0, "flag_low_freeboard": free < min_freeboard_share * thickness_m,
            "reserve_kg_m2": round(thickness_m * WATER_KG_M3 - mass, 1),
        }
    return out


def plan(crop: str, area_m2: float, raft_size: str = "small_2x4ft", material: str = "eps_board",
         thickness_m: float = 0.04, trough_width_m: float | None = None, trough_length_m: float | None = None,
         water_depth_m: float | None = None, planting_interval_days: int = 7, wash: str = "rinse_wet",
         cycle_case: str = "low", model: dict | None = None, sizing: dict | None = None) -> dict:
    model = model or load_json(MODEL_PATH)
    sz = sizing or crop_sizing(crop)
    if area_m2 <= 0:
        raise ValueError("bed area must be > 0 m2")
    if planting_interval_days < 1:
        raise ValueError("planting interval must be >= 1 day")
    if raft_size not in model["raft_sizes"]:
        raise KeyError(f"{raft_size}: not in raft_sizes")
    if material not in model["materials"]:
        raise KeyError(f"{material}: not in materials")
    if wash not in model["spare_rule"]["hold_days"]:
        raise KeyError(f"{wash}: not in spare_rule.hold_days")
    raft = model["raft_sizes"][raft_size]
    raft_area = raft["length_m"] * raft["width_m"]
    if water_depth_m is None:
        water_depth_m = load_json(COMPONENTS_PATH)["design_rules"]["raft_water_depth_m"]["low"]
    trough_width_m = trough_width_m or raft["width_m"]
    across = math.floor(trough_width_m / raft["width_m"] + 1e-9)
    if across < 1:
        raise ValueError("trough is narrower than one raft")

    rafts = math.ceil(area_m2 / raft_area - 1e-9)
    rows = math.ceil(rafts / across)
    if trough_length_m:
        along = math.floor(trough_length_m / raft["length_m"] + 1e-9)
        if along < 1:
            raise ValueError("trough is shorter than one raft")
        troughs = math.ceil(rows / along)
    else:
        along, troughs = rows, 1
        trough_length_m = rows * raft["length_m"]
    bed_m2 = troughs * trough_width_m * trough_length_m

    density = float(sz["planting_density_plants_per_m2"]["low"])
    holes = round(density * raft_area)
    cycle = float(sz["cycle_days"][cycle_case])
    cuts = int(sz.get("harvests_per_planting", {}).get("low", 1) or 1)
    groups = math.ceil(cycle / planting_interval_days)
    rafts_per_group = math.ceil(rafts / groups)
    hold = model["spare_rule"]["hold_days"][wash]["value"]
    spare_sets = math.ceil(hold / planting_interval_days)
    replant_days = cycle * cuts
    load = load_kg_m2(sz)
    lf = lift(model["materials"][material], thickness_m, load, model["lift_rule"]["min_freeboard_share"]["value"])
    worst = max(c["mass_carried_kg_m2"] for c in lf["cases"].values())

    return {
        "estimate_status": "scenario_estimate", "label": LABEL, "model_id": model["model_id"],
        "crop": crop, "area_m2_asked": area_m2,
        "raft": {"size": raft_size, "length_m": raft["length_m"], "width_m": raft["width_m"],
                 "area_m2": round(raft_area, 3), "material": material, "thickness_m": thickness_m},
        "layout": {"rafts_in_beds": rafts, "rafts_across": across, "rafts_along": along, "troughs": troughs,
                   "trough_width_m": trough_width_m, "trough_length_m": round(trough_length_m, 2),
                   "bed_area_m2": round(bed_m2, 2), "raft_cover_m2": round(rafts * raft_area, 2),
                   "water_depth_m": water_depth_m, "trough_water_m3": round(bed_m2 * water_depth_m, 2)},
        "holes": {"plants_per_m2": density, "holes_per_raft": holes, "spacing_cm": round(100 / math.sqrt(density), 1),
                  "plants_in_beds": holes * rafts},
        "rotation": {"cycle_days": cycle, "cuts_per_planting": cuts, "planting_interval_days": planting_interval_days,
                     "groups": groups, "rafts_per_group": rafts_per_group, "raft_wash_every_days": replant_days,
                     "net_pots_and_plugs_per_year": round(holes * rafts * 365 / replant_days)},
        "spares": {"wash": wash, "hold_days": hold, "spare_sets": spare_sets,
                   "spare_rafts": spare_sets * rafts_per_group, "rafts_to_buy": rafts + spare_sets * rafts_per_group,
                   "breakage_reserve": "gap"},
        "load_kg_m2": load, "lift": lf,
        "harvest_mass_per_raft_kg": round(worst * raft_area, 1),
        "strength_context": {"home_eps_break_load_kg": model["strength_context"]["home_eps_break_load_kg"],
                             "note": model["strength_context"]["basis"]},
        "maintenance": model["maintenance_tasks"],
        "limits": model["limits"],
    }
