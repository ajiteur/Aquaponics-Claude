"""Work hours per farm task for one aquaponic unit (hours only, not costed).

Each task in data/knowledge/models/labour_task_models.json has a driver:

    per_day          minutes each day
    per_event        minutes each time x events (events_per_day, or one every every_days)
    per_m2_week      hours per m2 of grow bed per week
    per_seedling     hours per seedling sown
    per_transplant   hours per plant moved into the rafts
    per_kg           hours per kg harvested, by crop
    per_fish_batch   hours per tank stocked

The unit inputs (crop, area, plants, kg, fish batches) come from the planting schedule and the run file, so the
same rules work for any unit size, crop or place. Scenario estimate, not validated. Cost per kg still leaves out
own labour, transport, land and packaging until the logistics layer.
"""
from __future__ import annotations

import json
from pathlib import Path

import planting_schedule as ps

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "data" / "knowledge" / "models" / "labour_task_models.json"
LABEL = "scenario estimate, not validated"
CASES = ("low", "mid", "high")


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _band(entry: dict) -> dict:
    return {"low": entry["low"], "high": entry["high"], "mid": (entry["low"] + entry["high"]) / 2.0}


def unit_inputs(crop: str, area_m2: float, *, fish_batches_per_yr: float | None, interval_days: int = 7,
                yield_case: str = "mid") -> dict:
    """Weekly plants and yearly kg for one crop on area_m2, from the planting schedule and the species catalog."""
    s = ps.schedule(crop, area_m2, interval_days)
    per_week = 7.0 / s["sow_every_days"]
    kg_m2 = ps.pick(ps.sizing("plants", crop).get("yield_kg_per_m2_yr"), yield_case)
    return {"crop": crop, "area_m2": area_m2,
            "seedlings_per_week": round(s["nursery"]["seedlings_per_sowing"] * per_week, 1),
            "transplants_per_week": round(s["plants_per_group"] * per_week, 1),
            "plant_kg_per_yr": round(kg_m2 * area_m2, 1) if kg_m2 is not None else None,
            "fish_batches_per_yr": fish_batches_per_yr}


def task_hours_per_week(task: dict, unit: dict, case: str) -> float | None:
    """Hours per week for one task in one case; None when the task's driver input is missing."""
    d = task["driver"]
    if d == "per_day":
        return _band(task["minutes"])[case] * 7.0 / 60.0
    if d == "per_event":
        mins = _band(task["minutes"])[case]
        if "events_per_day" in task:
            return mins * _band(task["events_per_day"])[case] * 7.0 / 60.0
        every = task["every_days"]
        # low = the rarer end, high = the more frequent end; the middle is the mean rate, not the mean interval.
        rate = {"low": 1.0 / every["low"], "high": 1.0 / every["high"]}
        rate["mid"] = (rate["low"] + rate["high"]) / 2.0
        return mins * rate[case] * 7.0 / 60.0
    if d == "per_m2_week":
        return _band(task["hours"])[case] * unit["area_m2"]
    if d == "per_seedling":
        return _band(task["hours"])[case] * unit["seedlings_per_week"]
    if d == "per_transplant":
        return _band(task["hours"])[case] * unit["transplants_per_week"]
    if d == "per_kg":
        rate = task["hours_by_crop"].get(unit["crop"])
        if rate is None or unit.get("plant_kg_per_yr") is None:
            return None
        return _band(rate)[case] * unit["plant_kg_per_yr"] / 52.14
    if d == "per_fish_batch":
        if unit.get("fish_batches_per_yr") is None:
            return None
        return _band(task["hours"])[case] * unit["fish_batches_per_yr"] / 52.14
    raise ValueError(f"unknown driver '{d}' in task {task['task_id']}")


def unit_hours(unit: dict, model: dict | None = None) -> dict:
    """Hours per week, per day and per year by task and by group, low / mid / high."""
    model = model or load_model()
    weeks = model["weeks_per_year"]
    rows, gaps = [], [dict(g) for g in model["gaps"]]
    totals = {c: 0.0 for c in CASES}
    groups: dict[str, dict] = {}
    for task in model["tasks"]:
        vals = {c: task_hours_per_week(task, unit, c) for c in CASES}
        if vals["mid"] is None:
            gaps.append({"task_id": task["task_id"], "label": task["label"],
                         "note": f"No rate or input for {unit['crop']}: not counted."})
            continue
        rows.append({"task_id": task["task_id"], "group": task["group"], "label": task["label"],
                     "hours_per_week": {c: round(v, 3) for c, v in vals.items()},
                     "truths": task["truths"], "confidence": task["confidence"]})
        g = groups.setdefault(task["group"], {c: 0.0 for c in CASES})
        for c in CASES:
            totals[c] += vals[c]
            g[c] += vals[c]
    for row in rows:
        row["share_of_mid"] = round(row["hours_per_week"]["mid"] / totals["mid"], 3) if totals["mid"] else None
    rows.sort(key=lambda r: -r["hours_per_week"]["mid"])
    area = unit["area_m2"]
    return {
        "estimate_status": "scenario_estimate", "label": LABEL, "model_id": model["model_id"],
        "costed": False, "scope_note": model["scope_note"], "unit": unit,
        "hours_per_week": {c: round(v, 2) for c, v in totals.items()},
        "minutes_per_day": {c: round(v * 60.0 / 7.0, 1) for c, v in totals.items()},
        "hours_per_year": {c: round(v * weeks, 0) for c, v in totals.items()},
        "hours_per_m2_yr": {c: round(v * weeks / area, 1) for c, v in totals.items()} if area else None,
        "by_group_hours_per_week": {k: {c: round(v, 2) for c, v in g.items()} for k, g in groups.items()},
        "tasks": rows, "gaps": gaps, "cross_checks": model["cross_checks"], "limits": model["limits"],
    }
