"""Planting cycles matched to staggered fish tanks: area, planting groups, sowing dates, nursery size, nitrogen check.

For each water temperature case it runs src/planting_schedule.py on the unit in the run file: the fish side
(tanks, stagger, feeding plan), then per crop the grow-bed area by the UVI feed ratio (method A), the planting
groups and nursery lead time, and the nitrogen window from the year-long balance (method B, basil and lettuce).
Carp gets method A only, from the catalog. Scenario estimate, not validated. No money: area, plants and dates only.

Usage:
    python scripts/planting_schedule.py runs/planting_schedule.json [--out result.json]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import planting_schedule as ps  # noqa: E402


def load(path: str | Path) -> dict:
    return json.loads((PROJECT_ROOT / path).read_text(encoding="utf-8"))


def run_spec(spec: dict) -> dict:
    cfg = spec["planting_schedule"]
    model, data = ps.load_model(), ps.catalog()
    unit = cfg["unit"]
    interval = model["planting_interval_days"]["value"]
    feeding, tanks = unit["feeding"], unit["fish_tanks"]
    first_scenario = next(c["scenario"] for c in cfg["crops"] if c.get("scenario"))
    cases = []
    for case in cfg["water_temp_cases"]:
        temp = case["water_temp_c"]
        crops, fish_by_crop = [], {}
        for c in cfg["crops"]:
            scen = ps.unit_scenario(load(c["scenario"] or first_scenario), unit["fish_tank_volume_l"])
            fish = ps.fish_side(scen, feeding, tanks, water_temp=temp)
            fish_by_crop[c["crop"]] = fish
            row = ps.plan_crop(c["crop"], fish, interval, scenario=scen if c.get("scenario") else None,
                               feeding=feeding, tanks=tanks, water_temp=temp, model=model, data=data)
            row["fish"] = fish
            row["calendar"] = ps.calendar(row["schedule"]["low"], fish, cfg.get("calendar_days", 70))
            crops.append(row)
        base = crops[0]["fish"]["feed_g_day"]["mean"]
        mid_area = crops[0]["method_a"]["mid_m2"]
        mixes = [{"id": m["id"], "total_m2": mid_area, "crops": ps.mix(mid_area, m["shares"], interval, model, data)}
                 for m in cfg.get("mixes", [])]
        cases.append({"id": case["id"], "water_temp_c": temp, "mean_feed_g_day": base, "crops": crops, "mixes": mixes})
    carp = None
    if cfg.get("carp"):
        cf = ps.carp_side(cfg["carp"]["fish_tank_volume_l"], data)
        carp = {"fish": cf, "crops": {c["crop"]: ps.area_by_ratio(cf["feed_g_day"]["mean"], c["crop"], data)
                                      for c in cfg["crops"]}}
    return {"estimate_status": "scenario_estimate", "label": ps.LABEL, "model_id": model["model_id"],
            "planting_interval_days": interval, "unit": unit, "cases": cases, "carp": carp,
            "limits": model["limits"]}


def summary_lines(result: dict) -> list[str]:
    lines = [f"Planting schedule matched to the fish ({result['label']}). Planting every "
             f"{result['planting_interval_days']} days.", ""]
    for case in result["cases"]:
        lines.append(f"{case['id']} (water {case['water_temp_c']} C): mean feed {case['mean_feed_g_day']} g/day")
        for r in case["crops"]:
            a, lo, hi, f = r["method_a"], r["schedule"]["low"], r["schedule"]["high"], r["fish"]
            lines.append(f"  {r['crop']:<9} area {a['small_m2']}-{a['large_m2']} m2 (mid {a['mid_m2']}); "
                         f"{lo['groups']}-{hi['groups']} groups of {hi['plants_per_group']}-{lo['plants_per_group']} plants; harvest every {lo['harvest_every_days']} d; "
                         f"sow every {lo['sow_every_days']} d, {lo['nursery']['lead_time_days']:.0f}-{hi['nursery']['lead_time_days']:.0f} d "
                         f"before transplant; fish harvest every {f['harvest_interval_days']} d")
            for basis, b in r["method_b"].items():
                if isinstance(b, dict):
                    lines.append(f"      N window ({basis}): {b['bottom_m2']}-{b['top_m2']} m2; "
                                 f"nitrate score at mid {b['reading_at_method_a_mid']['mean_nitrate_score']}; "
                                 f"agrees with A: {b['agree_within_20pct']}")
        for m in case["mixes"]:
            lines.append(f"  mix {m['id']}: " + "; ".join(f"{k} {v['area_m2']} m2 / {v['plants_in_beds']} plants"
                                                         for k, v in m["crops"].items()))
        lines.append("")
    if result.get("carp"):
        c = result["carp"]
        lines.append(f"carp (catalog): feed {c['fish']['feed_g_day']['min']}-{c['fish']['feed_g_day']['max']} g/day; "
                     + "; ".join(f"{k} {v['small_m2']}-{v['large_m2']} m2" for k, v in c["crops"].items()))
    return lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("spec")
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    result = run_spec(load(args.spec))
    if args.out:
        Path(args.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
