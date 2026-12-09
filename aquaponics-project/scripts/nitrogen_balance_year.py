"""Nitrogen balance over a year: old feeding default (fixed % body weight) against the feeding plan.

For each unit (a daily-engine scenario), feeding rule (fixed % or plan) and layout (one fish batch and one plant
batch, or staggered tanks and beds) it runs src/nitrogen_balance.py and reports fish and plant cycles per year,
kg per year, the nitrogen balance (TAN made, biofilter load, plant uptake, losses), water readings (TAN, NH3-N,
nitrate), the feed per m2 of plants against the UVI design band, and the problems with their countermeasures.

A unit can be "balanced": its fish tank is resized so the plan's mean feed per m2 (staggered) meets the middle of the
UVI design band (data/catalog/species_sizing_v0.json). The added tank volume is added to the system water.

Money (optional, per test market): only the running costs that change with the feeding rule (feed and fingerlings,
prices from the market's configurator build) and the sale value of fish and plants (prices from canon through
runs/break_even_view.json). Fixed costs, power, labour, transport, land and packaging are not included. Scenario
estimate, not validated; not profit, viability or a quote.

Usage:
    python scripts/nitrogen_balance_year.py runs/nitrogen_balance_year.json [--out result.json]
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import nitrogen_balance as nb  # noqa: E402

_spec = importlib.util.spec_from_file_location("break_even_view", SCRIPT_DIR / "break_even_view.py")
bev = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("break_even_view", bev)
_spec.loader.exec_module(bev)
cs = bev.cs

SCOPE = ("Money counts only feed, fingerlings and the sale value of fish and plants. Fixed costs, power, labour, "
         "transport, land and packaging are not included. Scenario estimate, not validated; not profit or viability.")


def load(path: str | Path) -> dict:
    return json.loads((PROJECT_ROOT / path).read_text(encoding="utf-8"))


def feeding_rule(spec: dict) -> dict:
    return {k: v for k, v in spec.items() if k in ("source", "pct_body_weight")}


def apply_overrides(scenario: dict, overrides: dict | None) -> dict:
    s = copy.deepcopy(scenario)
    for path, value in (overrides or {}).items():
        node = s
        keys = path.split(".")
        for key in keys[:-1]:
            node = node[key]
        node[keys[-1]] = value
    return s


def balanced_scenario(scenario: dict, plan: dict, crop: str, layout: dict, water_temp=None) -> tuple[dict, dict]:
    """Resize the fish tank so the plan's mean feed per m2 meets the middle of the UVI design band."""
    band = nb.feed_ratio_band(crop)
    target = (band["low"] + band["high"]) / 2.0
    probe = nb.run(copy.deepcopy(scenario), plan, tanks=layout["tanks"], beds=layout["beds"], water_temp=water_temp)
    factor = target / probe["feed_ratio"]["mean_g_m2_day"]
    s = copy.deepcopy(scenario)
    old_tank = s["system"]["fish_tank_volume_l"]
    s["system"]["fish_tank_volume_l"] = round(old_tank * factor, -1)
    s["system"]["water_volume_l"] += s["system"]["fish_tank_volume_l"] - old_tank
    return s, {"rule": "fish tank x (UVI design band middle / plan mean feed ratio, staggered)",
               "target_g_m2_day": target, "plan_mean_before_g_m2_day": probe["feed_ratio"]["mean_g_m2_day"],
               "fish_tank_volume_l": s["system"]["fish_tank_volume_l"], "water_volume_l": s["system"]["water_volume_l"]}


def fish_nh3_limits(scenario: dict) -> dict:
    """Free-ammonia warning and critical levels (mg/L NH3) from the scenario fish's own profile."""
    category, filename = nb.simulate_day.species_id_to_filename(scenario["fish_batch"]["species_id"])
    chem = nb.simulate_day.load_json(nb.simulate_day.SPECIES_DIR / category / filename).get("chemistry_response", {})
    return {"warning": chem.get("unionized_nh3_warning_mg_L"), "critical": chem.get("unionized_nh3_critical_mg_L")}


def problems(res: dict, model: dict, nh3_limits: dict | None = None) -> list[dict[str, Any]]:
    """Problems with short, medium and long countermeasures, from the run's readings."""
    out = []
    warn = (nh3_limits or {}).get("warning")
    if warn is not None and res["water"]["max_nh3_mg_L"] > warn:
        out.append({"problem": "nh3_above_warning", "text": "Free ammonia (NH3) rises above the fish profile's warning level.",
                    "reading": f"NH3 up to {res['water']['max_nh3_mg_L']} mg/L vs warning {warn} mg/L "
                               f"(critical {(nh3_limits or {}).get('critical')})",
                    "countermeasures": {
                        "short": "Feed a half ration or skip a meal on those days.",
                        "medium": "Hold pH lower in the fish range: less of the TAN is free NH3.",
                        "long": "Stagger the fish tanks, or add biofilter surface."}})
    rules = model["problem_rules"]
    fr = res["feed_ratio"]
    band = fr["uvi_design_band"] or {}
    if res["plants"]["share_of_days_nitrate_below_anchor"] and res["plants"]["mean_nitrate_score"] < 0.9:
        out.append({"problem": "nitrate_short", "text": rules["nitrate_short"]["text"],
                    "reading": f"mean nitrate score {res['plants']['mean_nitrate_score']:.2f} of the anchor; "
                               f"feed {fr['mean_g_m2_day']} g/m2/day vs UVI {band.get('low')}-{band.get('high')}",
                    "countermeasures": {
                        "short": "Feed the plan ration, not a fixed low %, so the fish eat and grow at full appetite.",
                        "medium": "Stock more fish or use more tank volume (with aeration, a higher density limit) "
                                  "until the mean feed reaches the UVI design band.",
                        "long": "Size the plant area to the feed: area = mean daily feed / 60-100 g per m2."}})
    if res["water"]["share_of_days_load_over_capacity"]:
        out.append({"problem": "tan_over_biofilter", "text": rules["tan_over_biofilter"]["text"],
                    "reading": f"load up to {res['water']['max_load_to_capacity']:.2f} x capacity; TAN up to "
                               f"{res['water']['max_tan_mg_L']} mg/L, NH3-N up to {res['water']['max_nh3_n_mg_L']} mg/L",
                    "countermeasures": {
                        "short": "Cut the ration on high-TAN days and test TAN daily.",
                        "medium": "Harvest part of the batch early, or add biofilter media.",
                        "long": "Stagger the fish: 3-4 tanks stocked an equal part of a cycle apart, harvested in turn."}})
    if fr["min_g_m2_day"] and fr["max_g_m2_day"] / fr["min_g_m2_day"] > 2.0:
        out.append({"problem": "feed_swing", "text": rules["feed_swing"]["text"],
                    "reading": f"feed {fr['min_g_m2_day']}-{fr['max_g_m2_day']} g/m2/day "
                               f"({fr['max_g_m2_day'] / fr['min_g_m2_day']:.1f}x)",
                    "countermeasures": {
                        "short": "Time plant harvests so the beds are full when the fish are big.",
                        "medium": "Split the fish into two tanks half a cycle apart.",
                        "long": "Stagger 3-4 fish tanks and the plant beds (UVI harvests a tank every 6 weeks)."}})
    return out


def prices(market_id: str, market: dict, crop: str, fish: str) -> dict:
    """Feed and fingerling prices (configurator build, low/high cost case) and sale price bands (canon)."""
    catalog = cs.load_json(cs.DEFAULT_COMPONENTS)
    locations = cs.load_json(cs.DEFAULT_LOCATIONS).get("locations", {})
    build = bev.lv.load_base({"build_file": market["builds"][crop]})
    build["fish"] = fish
    res = cs.build_result(build, run_simulation=False)
    inputs = {}
    for case in ("low_cost", "high_cost"):
        for line in res["cases"][case]["running"]:
            if line["line_id"] in ("feed", "fingerlings"):
                inputs.setdefault(line["line_id"], {})[case] = line["unit_price"]
    spec = market["prices"]
    sale = {k: bev.resolve_price(spec.get(k, {"gap": f"no price entry for {k}"}), build.get("region"), catalog,
                                 locations, catalog.get("tax_rules", {}), market_id) for k in (crop, fish)}
    return {"currency_code": res["currency_code"], "feed_per_kg": inputs.get("feed"),
            "fingerling_each": inputs.get("fingerlings"), "plant_sale": sale[crop], "fish_sale": sale[fish]}


def money(res: dict, p: dict) -> dict:
    feed, fing = p["feed_per_kg"] or {}, p["fingerling_each"] or {}
    fish_kg, plant_kg = res["fish"]["harvest_kg_per_year"], res["plants"]["harvest_kg_per_year"]
    cost = {c: res["fish"]["feed_kg_per_year"] * feed.get(c, 0) + res["fish"]["fingerlings_per_year"] * fing.get(c, 0)
            for c in ("low_cost", "high_cost")}
    out = {"feed_and_fingerling_cost_per_year": {k: round(v) for k, v in cost.items()},
           "feed_and_fingerling_cost_per_kg_fish": {k: round(v / fish_kg, 1) for k, v in cost.items()} if fish_kg else None}
    ps, fs = p["plant_sale"], p["fish_sale"]
    if "gap" in ps or "gap" in fs:
        out["sales_minus_feed_and_fingerlings"] = None
        out["price_gap"] = ps.get("gap") or fs.get("gap")
        return out
    low = plant_kg * ps["low"] + fish_kg * fs["low"] - cost["high_cost"]
    high = plant_kg * ps["high"] + fish_kg * fs["high"] - cost["low_cost"]
    out["sales_minus_feed_and_fingerlings"] = {"low": round(low), "high": round(high)}
    return out


def run_spec(spec: dict) -> dict:
    model = nb.load_model()
    cfg = spec["nitrogen_balance_year"]
    market_cfg = cfg.get("money")
    bev_spec = load(market_cfg["break_even_view"])["break_even_view"]["markets"][market_cfg["market"]] if market_cfg else None
    plan = next(feeding_rule(f) for f in cfg["feeding_rules"] if f["source"] == "feeding_schedule")
    units = []
    for unit in cfg["units"]:
        base = apply_overrides(load(unit["scenario"]), unit.get("scenario_overrides"))
        nh3_limits = fish_nh3_limits(base)
        crop = unit["crop"]
        water = None
        if unit.get("water_temperature"):
            # Monthly water from site climate (src/water_temperature.py, candidate Batch 057).
            wt = unit["water_temperature"]
            water = {"monthly_c": nb.water_temperature.monthly_water_c(wt["site_climate"], wt.get("structure_offset_c")),
                     "start_day_of_year": wt.get("start_day_of_year", 0)}
        scenario, balance_note = base, None
        if unit.get("balance_to_design_ratio"):
            stag = next(lay for lay in cfg["layouts"] if lay["tanks"] > 1)
            scenario, balance_note = balanced_scenario(base, plan, crop, stag, water)
        p = prices(market_cfg["market"], bev_spec, crop, nb.fish_key(scenario)) if market_cfg else None
        rows = []
        for f in cfg["feeding_rules"]:
            for lay in cfg["layouts"]:
                for shape in cfg.get("uptake_shapes", ["even"]):
                    if shape != "even" and crop not in model["plant_uptake_shape"]["crops"]:
                        continue  # no sourced uptake shape for this crop (gap): run it with the even shape only
                    res = nb.run(copy.deepcopy(scenario), feeding_rule(f), tanks=lay["tanks"], beds=lay["beds"],
                                 uptake_shape=shape, water_temp=water)
                    res.pop("daily")
                    res["fish"].pop("harvests")
                    row = {"feeding": f["id"], "layout": lay["id"], "uptake_shape": shape,
                           "fish": res["fish"], "plants": res["plants"], "water": res["water"],
                           "feed_ratio": res["feed_ratio"], "nitrogen_g_per_year": res["nitrogen_g_per_year"],
                           "plant_uptake_share_of_tan": res["plant_uptake_share_of_tan"],
                           "problems": problems(res, model, nh3_limits)}
                    if p:
                        row["money"] = money(res, p)
                    rows.append(row)
        units.append({"unit": unit["id"], "label": unit.get("label"), "crop": crop, "scenario": unit["scenario"],
                      "water_temperature_c_by_month": (water or {}).get("monthly_c"),
                      "scenario_overrides": unit.get("scenario_overrides"), "fish_nh3_limits_mg_L": nh3_limits,
                      "balanced": balance_note, "inputs": res["inputs"], "prices": p, "rows": rows})
    return {"estimate_status": "scenario_estimate", "label": nb.LABEL, "generated_by": "scripts/nitrogen_balance_year.py",
            "money_scope": SCOPE, "units": units}


def summary_lines(result: dict) -> list[str]:
    lines = [f"Nitrogen balance over a year. {result['label']}", result["money_scope"], ""]
    for u in result["units"]:
        i = u["inputs"]
        lines.append(f"{u['unit']} ({u['crop']}): fish tank {i['fish_tank_volume_l']:.0f} L, water {i['water_volume_l']:.0f} L, "
                     f"raft {i['raft_area_m2']} m2, biofilter {i['biofilter_capacity_g_tan_day']} g TAN/day")
        cur = (u.get("prices") or {}).get("currency_code", "")
        for r in u["rows"]:
            f, pl, w, fr = r["fish"], r["plants"], r["water"], r["feed_ratio"]
            m = r.get("money") or {}
            smf = m.get("sales_minus_feed_and_fingerlings")
            lines.append(
                f"  {r['feeding']:<7} {r['layout']:<10} {r['uptake_shape']:<11} fish {f['cycle_days_stock_to_market']} d/cycle, "
                f"{f['harvest_kg_per_year']} kg/yr, FCR {f['feed_per_kg_gain']}, deaths {f['deaths_per_year']}/yr | plants {pl['harvest_kg_per_year']} kg/yr "
                f"(N score {pl['mean_nitrate_score']}) | feed {fr['min_g_m2_day']}-{fr['max_g_m2_day']} g/m2/d | "
                f"TAN max {w['max_tan_mg_L']}, NH3 max {w['max_nh3_mg_L']}, NO3-N {w['min_nitrate_n_mg_L']}-"
                f"{w['max_nitrate_n_mg_L']} | load max {w['max_load_to_capacity']}"
                + (f" | sales - feed - fingerlings {cur} {smf['low']}..{smf['high']}/yr" if smf else ""))
            for pr in r["problems"]:
                lines.append(f"      problem {pr['problem']}: {pr['reading']}")
        lines.append("")
    return lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run_file")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    result = run_spec(load(a.run_file))
    if a.out:
        Path(a.out).write_text(json.dumps(result, indent=1), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
