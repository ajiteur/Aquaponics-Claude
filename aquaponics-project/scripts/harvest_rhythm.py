"""Fish harvest rhythm: how the unit keeps running through each fish harvest, with purge days, empty-tank days and
sequential rearing (several age groups in one tank).

For each case in the run file it runs the year-long nitrogen balance (src/nitrogen_balance.py) on the starter unit
with its basil bed sized by the UVI feed ratio (method A of src/planting_schedule.py, middle of the band), weekly
plant groups and the UVI water exchange per m2. It reports the fish harvest interval, fish and plant kg per year,
the feed dip on purge days and the nitrate score of the plants. Harvest options are candidates (Approval Batch 061).
Scenario estimate, not validated. Not fish safety. No money.

Usage:
    python scripts/harvest_rhythm.py runs/harvest_rhythm.json [--out result.json]
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import nitrogen_balance as nb  # noqa: E402
import planting_schedule as ps  # noqa: E402


def load(path: str | Path) -> dict:
    return json.loads((PROJECT_ROOT / path).read_text(encoding="utf-8"))


def unit(cfg: dict) -> tuple[dict, dict]:
    """Starter unit scenario with the basil bed at the middle UVI feed-ratio area and the UVI exchange per m2."""
    u = cfg["unit"]
    scen = ps.unit_scenario(load(u["scenario"]), u["fish_tank_volume_l"])
    fish = ps.fish_side(scen, u["feeding"], u["fish_tanks"], water_temp=u["water_temp_c"])
    area = ps.area_by_ratio(fish["feed_g_day"]["mean"], u["crop"])["mid_m2"]
    density = scen["plant_crop"]["plant_count"] / scen["system"]["nitrification_surfaces"]["raft_grow_area_m2"]
    s = copy.deepcopy(scen)
    s["system"].setdefault("nitrate_sinks", {})["water_exchange_fraction_per_day"] = (
        ps.uvi_exchange_l_per_m2_day() * area / s["system"]["water_volume_l"])
    s["system"]["nitrification_surfaces"]["raft_grow_area_m2"] = area
    s["plant_crop"]["plant_count"] = max(1, round(area * density))
    return s, {"grow_area_m2": area, "plants": s["plant_crop"]["plant_count"], "mean_feed_g_day": fish["feed_g_day"]["mean"]}


def run_case(scenario: dict, u: dict, case: dict) -> dict:
    res = nb.run(copy.deepcopy(scenario), u["feeding"], tanks=case.get("fish_tanks", u["fish_tanks"]),
                 beds=u["plant_groups"], water_temp=u["water_temp_c"], harvest=case.get("harvest"))
    daily = res["daily"]
    zero_feed_days = sum(1 for x in daily if x["feed_g"] == 0)
    mean_feed = sum(x["feed_g"] for x in daily) / len(daily)
    return {
        "id": case["id"], "text": case["text"], "harvest_options": res["inputs"]["harvest_options"],
        "fish_tanks": res["inputs"]["fish_tanks"], "fish_per_cohort": res["inputs"]["fish_per_tank"],
        "fish_cycle_days": res["fish"]["full_cycle_days"],
        "fish_harvest_every_days": res["fish"]["harvest_interval_days"],
        "fish_harvests_in_report": len(res["fish"]["harvests"]),
        "fish_harvest_kg_per_year": res["fish"]["harvest_kg_per_year"],
        "fingerlings_per_year": res["fish"]["fingerlings_per_year"],
        "feed_kg_per_year": res["fish"]["feed_kg_per_year"],
        "max_density_share_of_limit": res["fish"]["max_density_share_of_limit"],
        "feed_g_m2_day": {k: res["feed_ratio"][k] for k in ("min_g_m2_day", "mean_g_m2_day", "max_g_m2_day")},
        "days_with_no_feed": zero_feed_days,
        "mean_feed_g_day": round(mean_feed, 1),
        "grow_area_for_this_feed_m2": ps.area_by_ratio(mean_feed, u["crop"]),
        "plant_harvest_kg_per_year": res["plants"]["harvest_kg_per_year"],
        "mean_nitrate_score": res["plants"]["mean_nitrate_score"],
        "min_nitrate_n_mg_L": res["water"]["min_nitrate_n_mg_L"],
        "max_tan_mg_L": res["water"]["max_tan_mg_L"], "max_nh3_mg_L": res["water"]["max_nh3_mg_L"],
    }


def run_spec(spec: dict) -> dict:
    cfg = spec["harvest_rhythm"]
    scenario, setup = unit(cfg)
    cases = [run_case(scenario, cfg["unit"], c) for c in cfg["cases"]]
    base = cases[0]
    for c in cases:
        c["vs_first_case"] = {
            "fish_harvest_kg_per_year_pct": round(100 * (c["fish_harvest_kg_per_year"] / base["fish_harvest_kg_per_year"] - 1), 1),
            "plant_harvest_kg_per_year_pct": round(100 * (c["plant_harvest_kg_per_year"] / base["plant_harvest_kg_per_year"] - 1), 1),
        }
    return {"estimate_status": "scenario_estimate", "label": nb.LABEL + " Candidate harvest options, Approval Batch 061.",
            "unit": cfg["unit"], "setup": setup, "cases": cases}


def summary_lines(result: dict) -> list[str]:
    s = result["setup"]
    lines = [f"Fish harvest rhythm ({result['label']})",
             f"Starter unit, basil bed {s['grow_area_m2']} m2, {s['plants']} plants, mean feed {s['mean_feed_g_day']} g/day.", ""]
    for c in result["cases"]:
        f = c["feed_g_m2_day"]
        lines.append(f"{c['id']:<24} fish every {c['fish_harvest_every_days']} d; fish {c['fish_harvest_kg_per_year']} kg/yr "
                     f"({c['vs_first_case']['fish_harvest_kg_per_year_pct']:+}%); basil {c['plant_harvest_kg_per_year']} kg/yr "
                     f"({c['vs_first_case']['plant_harvest_kg_per_year_pct']:+}%); feed {f['min_g_m2_day']}-{f['max_g_m2_day']} g/m2/d; "
                     f"nitrate score {c['mean_nitrate_score']}; TAN max {c['max_tan_mg_L']}; "
                     f"bed this feed needs {c['grow_area_for_this_feed_m2']['mid_m2']} m2")
    return lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run_file")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    result = run_spec(load(a.run_file))
    if a.out:
        Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
