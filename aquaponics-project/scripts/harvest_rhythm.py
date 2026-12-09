"""Fish harvest rhythm: how the unit keeps running through each fish harvest, with purge days, empty-tank days and
sequential rearing (several age groups in one tank).

For each case in the run file it runs the year-long nitrogen balance (src/nitrogen_balance.py) on the starter unit
with its basil bed sized by the UVI feed ratio (method A of src/planting_schedule.py, middle of the band), weekly
plant groups and the UVI water exchange per m2. It reports the fish harvest interval, fish and plant kg per year,
the feed dip on purge days and the nitrate score of the plants. For each case it also lists the parts the restock pattern
needs (data/knowledge/models/restock_parts_models.json), sizes the backup air to the largest fish load, gives the
power-cut minutes in the densest tank, and prices the parts per region from the catalog. A 5th tank that takes the purge
is compared with purging in place. Harvest options and parts are candidates (Approval Batch 061).
Scenario estimate, not validated. Not fish safety. No money.

Usage:
    python scripts/harvest_rhythm.py runs/harvest_rhythm.json [--out result.json]
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import motor_control  # noqa: E402
import nitrogen_balance as nb  # noqa: E402
import oxygen_aeration as oa  # noqa: E402
import planting_schedule as ps  # noqa: E402
import power_cut  # noqa: E402

PARTS_MODEL = PROJECT_ROOT / "data" / "knowledge" / "models" / "restock_parts_models.json"
CANDIDATES = PROJECT_ROOT / "data" / "catalog" / "candidates_batch_061_v0.jsonl"
COMPONENTS = PROJECT_ROOT / "data" / "catalog" / "components_v0.json"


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


def prices() -> dict:
    """Catalog prices by id: components (capex_per_unit) and Batch 061 candidates (with and without VAT/GST)."""
    out = {}
    for c in json.loads(COMPONENTS.read_text(encoding="utf-8"))["components"]:
        cap = c.get("capex_per_unit") or {}
        out[c["component_id"]] = {"currency_code": c.get("currency_code"), "low": cap.get("low"), "high": cap.get("high"),
                                  "basis": cap.get("price_basis"), "name": c.get("name")}
    for line in CANDIDATES.read_text(encoding="utf-8").splitlines():
        i = json.loads(line)
        out[i["item_id"]] = {"currency_code": i["currency_code"], "low": i["price_low"], "high": i["price_high"],
                             "ex_vat": i["price_ex_vat"], "incl_vat": i["price_incl_vat"], "name": i["name"],
                             "status": i["status"]}
    return out


def air_and_power_cut(scenario: dict, peak: dict, temp_c: float) -> dict | None:
    """Backup air (rated W) for the largest fish load at rest, and power-cut minutes in the densest tank."""
    models = motor_control.load_models()
    species = scenario["fish_batch"]["species_id"]
    fish = motor_control.fish_o2_kg_day(species, peak["cohorts"], temp_c, models)
    if not fish:
        return None
    hold = float(power_cut.load_model()["backup_air_supply"]["inputs"]["hold_do_mg_L"]["value"])
    p_atm = oa.pressure_atm_from_elevation(0.0, models["oxygen"])
    tanks = {}
    for c in peak["cohorts"]:
        t = tanks.setdefault(c["tank"], {"kg": 0.0, "fish": 0, "vol": c["tank_volume_l"]})
        t["kg"] += c["total_biomass_kg"]
        t["fish"] += c["count"]
    tank, t = max(tanks.items(), key=lambda kv: kv[1]["kg"] / kv[1]["vol"])
    do0 = float(scenario["water_state"]["dissolved_oxygen_mg_L"])
    check = power_cut.tank_check(species.removeprefix("fish_"), t["kg"] * 1000.0 / t["fish"], t["kg"] / t["vol"] * 1000.0,
                                 temp_c, do0, models)
    return {"largest_fish_load_kg": peak["biomass_kg"], "fish_o2_kg_h_rest": round(fish["kg_day"] / 24.0, 4),
            "backup_air_rated_w": power_cut.min_air_w(fish["kg_day"] / 24.0, temp_c, p_atm, hold, models),
            "hold_do_mg_L": hold, "densest_tank": tank,
            "densest_tank_kg_m3": round(t["kg"] / t["vol"] * 1000.0, 1),
            "power_cut_minutes_from_do": do0,
            "power_cut_minutes": {case: check["cases"][case]["minutes_to"] for case in check["cases"]} if check else None}


def parts(res: dict, pattern: str, tank_l: float, price_book: dict, model: dict) -> list[dict]:
    """The parts the pattern needs, sized from the run, with catalog prices per region (low-high, list basis)."""
    fish = res["fish"]
    per_cohort, market_g = res["inputs"]["fish_per_tank"], res["inputs"]["market_g"]
    limit = res["inputs"]["density_limit_kg_m3"]
    sizes = {"holding_tank": tank_l, "purge_tank": per_cohort * market_g / limit, "quarantine_tank": None}
    out = []
    for p in model["parts"]:
        if pattern not in p["needed_for"]:
            continue
        row = {"part_id": p["part_id"], "need": p["need"], "sizing": p["sizing"], "fact_ids": p["fact_ids"]}
        if p["part_id"] == "fingerling_supply":
            row["fish_per_restock"] = per_cohort
            row["fish_per_year"] = fish["fingerlings_per_year"]
        litres = sizes.get(p["part_id"])
        if litres:
            row["volume_l"] = round(litres)
        row["prices"] = {}
        for region, ids in (p.get("price_component_ids") or p.get("price_item_ids") or {}).items():
            for pid in ids:
                pr = price_book[pid]
                unit_l = (p.get("price_unit_l") or {}).get(pid)
                n = max(1, math.ceil(litres / unit_l)) if (litres and unit_l) else int(p.get("units") or 1)
                row["prices"][region] = {"item": pid, "units": n, "currency_code": pr["currency_code"],
                                         "low": round(n * pr["low"], 2), "high": round(n * pr["high"], 2),
                                         "status": pr.get("status", "catalog")}
        if p.get("price_gap"):
            row["price_gap"] = p["price_gap"]
        out.append(row)
    return out


def run_case(scenario: dict, u: dict, case: dict, price_book: dict | None = None, model: dict | None = None) -> dict:
    res = nb.run(copy.deepcopy(scenario), u["feeding"], tanks=case.get("fish_tanks", u["fish_tanks"]),
                 beds=u["plant_groups"], water_temp=u["water_temp_c"], harvest=case.get("harvest"))
    daily = res["daily"]
    zero_feed_days = sum(1 for x in daily if x["feed_g"] == 0)
    mean_feed = sum(x["feed_g"] for x in daily) / len(daily)
    hopt = res["inputs"]["harvest_options"]
    pattern = "sequential" if hopt["cohorts_per_tank"] > 1 else "whole_tank"
    tank_l = res["inputs"]["fish_tank_volume_l"] / res["inputs"]["fish_tanks"]
    return {
        "id": case["id"], "text": case["text"], "harvest_options": hopt, "pattern": pattern,
        "fish_tank_volume_l_each": round(tank_l, 1),
        "air_and_power_cut": air_and_power_cut(scenario, res["fish"]["peak_load"], u["water_temp_c"]),
        "parts": parts(res, pattern, tank_l, price_book or prices(), model or load(PARTS_MODEL)),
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
    price_book, model = prices(), load(PARTS_MODEL)
    cases = [run_case(scenario, cfg["unit"], c, price_book, model) for c in cfg["cases"]]
    base = cases[0]
    for c in cases:
        c["vs_first_case"] = {
            "fish_harvest_kg_per_year_pct": round(100 * (c["fish_harvest_kg_per_year"] / base["fish_harvest_kg_per_year"] - 1), 1),
            "plant_harvest_kg_per_year_pct": round(100 * (c["plant_harvest_kg_per_year"] / base["plant_harvest_kg_per_year"] - 1), 1),
        }
    return {"estimate_status": "scenario_estimate", "label": nb.LABEL + " Candidate harvest options, Approval Batch 061.",
            "unit": cfg["unit"], "setup": setup, "cases": cases,
            "fifth_tank": fifth_tank(cases, cfg.get("fifth_tank"), price_book), "parts_model": model["model_id"]}


def fifth_tank(cases: list[dict], cfg: dict | None, price_book: dict) -> dict | None:
    """A 5th tank that takes each purge (and quarantine between purges): the grow tank is restocked on the day the
    fish reach market size, so the purge costs no grow days. Gain = no-purge case - purge-in-place case (kg a year)."""
    if not cfg:
        return None
    by_id = {c["id"]: c for c in cases}
    base, purged = by_id[cfg["without_purge_case"]], by_id[cfg["purge_in_place_case"]]
    tank_l = base["fish_tank_volume_l_each"]
    rows = {}
    for region, pid in cfg["tank_component_ids"].items():
        pr, unit_l = price_book[pid], cfg["tank_unit_l"][pid]
        n = max(1, math.ceil(tank_l / unit_l))
        rows[region] = {"item": pid, "units": n, "currency_code": pr["currency_code"],
                        "low": round(n * pr["low"], 2), "high": round(n * pr["high"], 2)}
    return {"text": "5th tank of grow-tank size takes each purge; quarantine uses it between purges (our reading).",
            "fish_kg_per_year_recovered": round(base["fish_harvest_kg_per_year"] - purged["fish_harvest_kg_per_year"], 1),
            "plant_kg_per_year_recovered": round(base["plant_harvest_kg_per_year"] - purged["plant_harvest_kg_per_year"], 1),
            "tank_volume_l": tank_l, "tank_price": rows,
            "limits": "The purge tank needs its own aeration and water; its water cost and pump are not priced. "
                      "Quarantine and purge cannot overlap in one tank."}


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
        a = c["air_and_power_cut"]
        if a:
            m = (a["power_cut_minutes"] or {}).get("rest") or {}
            lines.append(f"{'':<24} parts: {', '.join(p['part_id'] for p in c['parts'])}; backup air {a['backup_air_rated_w']} W "
                         f"for {a['largest_fish_load_kg']} kg fish; power cut to 3.5 mg/L in {m.get('fish_chronic_growth_limit')} min (rest)")
    f = result.get("fifth_tank")
    if f:
        lines.append(f"5th purge tank: recovers {f['fish_kg_per_year_recovered']} kg fish and {f['plant_kg_per_year_recovered']} kg "
                     f"plants a year; tank " + "; ".join(f"{r}: {v['low']}-{v['high']} {v['currency_code']}" for r, v in f["tank_price"].items()))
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
