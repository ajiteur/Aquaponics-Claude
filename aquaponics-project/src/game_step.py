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
import simulate_day

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "data" / "game" / "farm_game_v0.json"


def load_config(path: Path = CONFIG_PATH) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def get_path(data: Any, dotted: str) -> Any:
    for key in dotted.split("."):
        if not isinstance(data, dict) or key not in data:
            return None
        data = data[key]
    return data


def start(start_id: str, config: dict | None = None) -> dict[str, Any]:
    config = config or load_config()
    entry = next((s for s in config["starts"] if s["start_id"] == start_id), None)
    if entry is None:
        raise ValueError(f"unknown start: {start_id}")
    scenario = json.loads((PROJECT_ROOT / entry["scenario"]).read_text(encoding="utf-8"))
    scenario["game"] = {
        "start_id": start_id, "unit": entry["unit"], "scenario": entry["scenario"],
        "base_feed_rate_percent": scenario["feeding"]["feed_rate_percent_body_weight_per_day"],
        "feed": 1, "active_problems": [], "harvests": [],
    }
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
            "rule_id": rule["rule_id"], "title": rule["title"], "severity": rule["severity"],
            "reading": rule["reading"], "value": value, "unit": reading.get("unit"), "status": reading.get("status"),
            "range": {"low": low if cmp != "above" else None, "high": high if cmp != "below" else None},
            "threshold_basis": basis, "sources": sources,
            "countermeasures": [c for c in rule["countermeasures"] if c.get("species") in (None, *species)],
        })
    return found


def apply_actions(scenario: dict, actions: dict | None) -> None:
    game = scenario["game"]
    for key, value in (actions or {}).items():
        if key == "feed":
            game["feed"] = float(value)
        elif key == "base_dosing":
            scenario["operations_policy"]["base_dosing_enabled"] = bool(value)
        else:
            raise ValueError(f"unknown action: {key}")
    scenario["feeding"]["feed_rate_percent_body_weight_per_day"] = game["base_feed_rate_percent"] * game["feed"]


def play_day(scenario: dict, actions: dict | None = None, config: dict | None = None) -> dict[str, Any]:
    """Advance one day in place. Returns the snapshot, the active problems and what is new today."""
    config = config or load_config()
    apply_actions(scenario, actions)
    simulate_day.step_day(scenario)
    snapshot = fds.build_snapshot(scenario)
    problems = check_problems(scenario, snapshot, config)
    before = set(scenario["game"]["active_problems"])
    scenario["game"]["active_problems"] = [p["rule_id"] for p in problems]
    harvest = (scenario.get("derived") or {}).get("harvest_event_today")
    if harvest:
        scenario["game"]["harvests"].append({k: harvest.get(k) for k in ("day", "crop_cycle_number", "harvested_mass_kg")})
    return {
        "day": scenario["time"]["day"],
        "snapshot": snapshot,
        "problems": problems,
        "new_problems": [p["rule_id"] for p in problems if p["rule_id"] not in before],
        "harvest": copy.deepcopy(harvest),
        "settings": {"feed": scenario["game"]["feed"],
                     "base_dosing": scenario["operations_policy"].get("base_dosing_enabled")},
    }
