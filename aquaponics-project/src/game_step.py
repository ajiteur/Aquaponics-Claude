"""Farm game step: apply the player's actions, step one day on the daily engine, and find problems.

The browser game runs this file in Pyodide, with the same engine modules and data files, so a
player's action changes the real model state. The page does no model maths. Game content (starts,
actions, problem rules and countermeasures) lives in data/game/farm_game_v0.json.

    start(start_id)            the start scenario, with a "game" block for the player's settings
    play_day(scenario, acts)   apply acts, run src/simulate_day.step_day, build the day snapshot
                               (src/farm_day_snapshot.py), and check the problem rules

A problem threshold comes from the species profile of the scenario's own fish or plant (or is a
model definition), so a new species brings its own ranges. Problems are context for play, not a
fish-safety or crop-safety claim. Scenario estimate, not validated.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

import farm_day_snapshot as fds
import nitrogen_balance
import nursery
import power_cut  # noqa: F401  motor_control loads it on a power-cut night; imported here so the game pack ships it
import simulate_day

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "data" / "game" / "farm_game_v0.json"
SPECIES_SIZING_PATH = PROJECT_ROOT / "data" / "catalog" / "species_sizing_v0.json"
NURSERY_CONDITIONS_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "nursery_condition_models.json"


def load_config(path: Path = CONFIG_PATH) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def get_path(data: Any, dotted: str) -> Any:
    for key in dotted.split("."):
        if not isinstance(data, dict) or key not in data:
            return None
        data = data[key]
    return data


def start(start_id: str, config: dict | None = None, site: str | None = None) -> dict[str, Any]:
    """The start scenario. site (for example karnataka) picks the catalog region for the pump and aerator."""
    config = config or load_config()
    entry = next((s for s in config["starts"] if s["start_id"] == start_id), None)
    if entry is None:
        raise ValueError(f"unknown start: {start_id}")
    scenario = json.loads((PROJECT_ROOT / entry["scenario"]).read_text(encoding="utf-8"))
    scenario["game"] = {
        "start_id": start_id, "unit": entry["unit"], "scenario": entry["scenario"],
        "base_feed_rate_percent": scenario["feeding"]["feed_rate_percent_body_weight_per_day"],
        "feed": 1, "active_problems": [], "harvests": [], "fish_harvests": [], "site": site,
    }
    unit = config.get("starter_unit")
    if unit:
        # Approval Batch 041 C1, C3, C4: feed by the plan, a bigger fish tank split into staggered tanks.
        system, fb = scenario["system"], scenario["fish_batch"]
        system["water_volume_l"] += unit["fish_tank_volume_l"] - system["fish_tank_volume_l"]
        system["fish_tank_volume_l"] = unit["fish_tank_volume_l"]
        rule = ({"source": "feeding_schedule"} if unit["feed"] == "plan" else
                {"source": "fixed_pct", "pct_body_weight": scenario["game"]["base_feed_rate_percent"] * unit["feed"]})
        fb["cohorts"] = nitrogen_balance.staggered_cohorts(scenario, rule, unit["fish_tanks"])
        fb["count"] = sum(c["count"] for c in fb["cohorts"])
        fb["total_biomass_kg"] = round(sum(c["total_biomass_kg"] for c in fb["cohorts"]), 3)
        fb["average_weight_g"] = round(fb["total_biomass_kg"] * 1000.0 / fb["count"], 2)
        scenario["game"]["feed"] = unit["feed"]
        apply_actions(scenario, None)
    mortality = config.get("fish_mortality")
    if mortality:
        scenario["fish_mortality"] = copy.deepcopy(mortality["block"])  # candidate, Batch 043
    motors = config.get("motor_control")
    if motors:
        region = motors["site_regions"].get(site, motors["default_region"])
        scenario["motor_control"] = {**copy.deepcopy(motors["block"]), "region": region}
    return scenario


def profile(scenario: dict, which: str) -> dict:
    species_id = scenario["fish_batch" if which == "fish" else "plant_crop"]["species_id"]
    category, filename = simulate_day.species_id_to_filename(species_id)
    return simulate_day.load_json(simulate_day.SPECIES_DIR / category / filename)


def thresholds(rule: dict, scenario: dict) -> tuple[float | None, float | None, list[str], str]:
    """(low, high, source ids, basis) for a rule. compare 'below' uses low, 'above' uses high."""
    if "threshold_value" in rule:
        v = rule["threshold_value"]
        return v, v, [], rule.get("threshold_basis", "")
    prof = profile(scenario, rule["profile"])
    paths = rule["threshold_path"] if isinstance(rule["threshold_path"], list) else [rule["threshold_path"]] * 2
    low, high = get_path(prof, paths[0]), get_path(prof, paths[1])
    sources = [e.get("source_id") for e in prof.get("evidence") or [] if isinstance(e, dict) and e.get("source_id")]
    basis = f"{prof.get('species_id')} profile: {' / '.join(dict.fromkeys(paths))}"
    return low, high, sources, basis


def check_problems(scenario: dict, snapshot: dict, config: dict) -> list[dict[str, Any]]:
    unit = scenario["game"]["unit"]
    species = {scenario["fish_batch"]["species_id"], scenario["plant_crop"]["species_id"]}
    found = []
    for rule in config["problems"]:
        if rule.get("applies_to_unit") and rule["applies_to_unit"] != unit:
            continue
        layer, key = rule["reading"].split(".", 1)
        reading = (snapshot["layers"].get(layer) or {}).get(key) or {}
        value = reading.get("value")
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            continue
        low, high, sources, basis = thresholds(rule, scenario)
        cmp = rule["compare"]
        hit = ((cmp in ("below", "outside") and low is not None and value < low)
               or (cmp in ("above", "outside") and high is not None and value > high))
        if not hit:
            continue
        found.append({
            "rule_id": rule["rule_id"], "title": rule["title"], "severity": rule["severity"], "at_risk": rule.get("at_risk"),
            "reading": rule["reading"], "value": value, "unit": reading.get("unit"), "status": reading.get("status"),
            "range": {"low": low if cmp != "above" else None, "high": high if cmp != "below" else None},
            "threshold_basis": basis, "sources": sources,
            "countermeasures": [c for c in rule["countermeasures"] if c.get("species") in (None, *species)],
        })
    return found


def prioritise(problems: list[dict], config: dict) -> list[dict]:
    """Order problems by what is at risk, then by severity, and give each one recommended fix.

    The fix is the first countermeasure with an action that does not undo a fix chosen for a problem
    above it; a countermeasure that would undo one is listed in held_back. With no such action, the
    fix is the first countermeasure with no action (advice only)."""
    pr = config.get("priority") or {}
    sev, risk = pr.get("severity_order", []), pr.get("at_risk_order", [])
    rank = lambda p: (risk.index(p.get("at_risk")) if p.get("at_risk") in risk else len(risk),
                      sev.index(p["severity"]) if p["severity"] in sev else len(sev))
    chosen: dict[str, tuple[Any, str]] = {}
    ordered = sorted(problems, key=rank)
    for n, p in enumerate(ordered, 1):
        p["priority"], p["fix"], p["held_back"] = n, None, []
        for c in p["countermeasures"]:
            act = c.get("action") or {}
            clash = next((chosen[k][1] for k, v in act.items() if k in chosen and chosen[k][0] != v), None)
            if clash:
                p["held_back"].append({"text": c["text"], "conflicts_with": clash})
            elif act and p["fix"] is None:
                p["fix"] = c
        if p["fix"] is None:
            p["fix"] = next((c for c in p["countermeasures"] if not c.get("action")), None)
        for k, v in ((p["fix"] or {}).get("action") or {}).items():
            chosen.setdefault(k, (v, p["rule_id"]))
    return ordered


def nursery_conditions(key: str, air_c: float | None) -> dict[str, Any] | None:
    """The crop's nursery targets (data/knowledge/models/nursery_condition_models.json, candidate, Batch 039),
    and whether today's air temperature is inside the germination range."""
    model = json.loads(NURSERY_CONDITIONS_PATH.read_text(encoding="utf-8"))
    crop = model["crops"].get(key)
    if crop is None:
        return None
    germ = crop["germination_temp_c"]
    check = None
    if isinstance(air_c, (int, float)):
        check = "too_cool" if air_c < germ["low"] else ("too_warm" if air_c > germ["high"] else "in_range")
    return {"targets": crop, "common": model["common"], "air_temperature_c": air_c, "germination_air_check": check,
            "note": "Nursery targets from published hydroponic and greenhouse practice (candidates, Batch 039). The "
                    "check compares the site air with the germination range; a heat mat, shade or a cool room changes it."}


def nursery_status(scenario: dict) -> dict[str, Any] | None:
    """The nursery tray for the next replant: when to sow it and the transplant checks (src/nursery.py).

    The batch is taken as sown on time, so the next replant day finds it at the mid nursery days. Plug age is
    the only check the game can measure; leaf count and roots are shown as targets to check by eye."""
    crop = scenario["plant_crop"]
    key = crop["species_id"].removeprefix("plant_")
    sizing = json.loads(SPECIES_SIZING_PATH.read_text(encoding="utf-8"))
    entry = next((p["sizing"] for p in sizing["plants"] if p["species_key"] == key), None)
    period = (crop.get("harvest_calibration") or {}).get("growing_period_days")
    sow = (entry or {}).get("sow_to_transplant_days")
    if entry is None or sow is None or not period:
        return None
    mid = (sow["low"] + sow["high"]) / 2
    days_to_replant = period - crop["days_since_transplant"]
    plug_age = mid - days_to_replant
    return {
        "species_key": key,
        "sow_to_transplant_days": {"low": sow["low"], "high": sow["high"]},
        "days_to_replant": days_to_replant,
        "sow_in_days": max(0.0, -plug_age),
        "plug_age_days": max(0.0, plug_age) if plug_age >= 0 else None,
        "checks": nursery.readiness(entry.get("transplant_readiness"), sow, max(0.0, plug_age)) if plug_age >= 0 else [],
        "note": "Nursery days from data/catalog/species_sizing_v0.json (candidate, Batch 038). The bed is replanted "
                "on harvest day, so the nursery does not change bed cycles. Scenario estimate, not validated.",
    }


def apply_actions(scenario: dict, actions: dict | None) -> None:
    game = scenario["game"]
    for key, value in (actions or {}).items():
        if key == "feed":
            game["feed"] = value if value == "plan" else float(value)
        elif key == "base_dosing":
            scenario["operations_policy"]["base_dosing_enabled"] = bool(value)
        elif key in ("pump_mode", "aerator_mode") and "motor_control" in scenario:
            scenario["motor_control"][key] = str(value)
        elif key == "power_cut" and "motor_control" in scenario:
            # Tonight only: play_day clears it after the day (src/power_cut.py, candidate, Batch 050).
            cut = scenario["motor_control"].setdefault("power_cut", {})
            cut["hours"] = float(value)
        elif key == "backup_power" and "motor_control" in scenario:
            scenario["game"]["backup_power"] = str(value)
        else:
            raise ValueError(f"unknown action: {key}")
    feeding = scenario["feeding"]
    if game["feed"] == "plan":
        # Feed the feeding plan's ration (src/feeding_schedule.py, candidate, Batch 039).
        feeding["feed_rate_source"] = "feeding_schedule"
    else:
        if feeding.get("feed_rate_source") == "feeding_schedule":
            del feeding["feed_rate_source"]
        feeding["feed_rate_percent_body_weight_per_day"] = game["base_feed_rate_percent"] * game["feed"]


def play_day(scenario: dict, actions: dict | None = None, config: dict | None = None) -> dict[str, Any]:
    """Advance one day in place. Returns the snapshot, the active problems and what is new today."""
    config = config or load_config()
    apply_actions(scenario, actions)
    cut = (scenario.get("motor_control") or {}).get("power_cut")
    if cut:
        cut["backup"] = scenario["game"].get("backup_power", "none")
    simulate_day.step_day(scenario)
    if cut:
        scenario["motor_control"].pop("power_cut")
    snapshot = fds.build_snapshot(scenario)
    problems = prioritise(check_problems(scenario, snapshot, config), config)
    before = set(scenario["game"]["active_problems"])
    scenario["game"]["active_problems"] = [p["rule_id"] for p in problems]
    harvest = (scenario.get("derived") or {}).get("harvest_event_today")
    if harvest:
        scenario["game"]["harvests"].append({k: harvest.get(k) for k in ("day", "crop_cycle_number", "harvested_mass_kg")})
    fish_harvest = (scenario.get("derived") or {}).get("fish_harvest_today")
    if fish_harvest:
        scenario["game"].setdefault("fish_harvests", []).append(copy.deepcopy(fish_harvest))
    return {
        "day": scenario["time"]["day"],
        "snapshot": snapshot,
        "problems": problems,
        "new_problems": [p["rule_id"] for p in problems if p["rule_id"] not in before],
        "harvest": copy.deepcopy(harvest),
        "fish_harvest": copy.deepcopy(fish_harvest),
        "nursery": nursery_status(scenario),
        "nursery_conditions": nursery_conditions(scenario["plant_crop"]["species_id"].removeprefix("plant_"),
                                                 ((snapshot["layers"].get("site") or {}).get("air_temperature_c") or {}).get("value")),
        "motors": copy.deepcopy((scenario.get("derived") or {}).get("motors")),
        "settings": {"feed": scenario["game"]["feed"],
                     "base_dosing": scenario["operations_policy"].get("base_dosing_enabled"),
                     **{k: (scenario.get("motor_control") or {}).get(k) for k in ("pump_mode", "aerator_mode")},
                     "power_cut": 0, "backup_power": scenario["game"].get("backup_power", "none")},
    }
