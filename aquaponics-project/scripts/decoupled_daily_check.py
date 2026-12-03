"""Decoupled daily check: run the same unit day by day as a coupled loop and as a decoupled system.

The yearly decoupled check (scripts/decoupled_loop_check.py) costs a decoupled unit from catalog rules.
This check runs the daily simulation (src/simulate_day.py) on two scenarios that differ only in the
loop split, and reports what the yearly check assumes:

    harvest       basil harvested in the period, coupled and decoupled
    fish-loop pH  base dose and alkalinity terms; the decoupled fish loop gets no plant-uptake return
    plant N       N from fish water and N from salts in the plant loop; the fish-water share is set
                  against the yearly rule decoupled_fertiliser_saving_fraction (Monsees 2019, 0.628)
    acid          alkalinity that enters the plant loop and must be neutralised to hold its pH

Sensitivity cases change one input at a time: the fish water sent to the plant loop each day
(a design input) and the plant-uptake alkalinity return (0 by default; 0.5 and 1.0 eq/mol N are the
model's sensitivity values). When the run file names a yearly decoupled run, the mid-case cost per
kg of plant is recalculated with the fish-water N share of each case in place of the 0.628 rule.
That share is for N only; the rule covers every salt.

Scenario estimate, not validated. Not fish safety, plant safety, profit or viability.

Usage:
    python scripts/decoupled_daily_check.py runs/decoupled_daily_basil.json [--days N] [--out result.json]
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import simulate_crop_cycle  # noqa: E402

LABEL = "Scenario estimate, not validated."
SCOPE = ("Daily model only; no cost except the yearly cross-check, which leaves out transport, own labour, "
         "land and packaging. Not fish safety, plant safety, profit or viability.")


def _load_decoupled_check():
    spec = importlib.util.spec_from_file_location("decoupled_loop_check", SCRIPT_DIR / "decoupled_loop_check.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault("decoupled_loop_check", mod)
    spec.loader.exec_module(mod)
    return mod


def deep_merge(base: dict, patch: dict) -> dict:
    out = copy.deepcopy(base)
    for key, value in patch.items():
        out[key] = deep_merge(out[key], value) if isinstance(value, dict) and isinstance(out.get(key), dict) else copy.deepcopy(value)
    return out


def project_path(p: str) -> Path:
    path = Path(p)
    return path if path.is_absolute() else PROJECT_ROOT / path


def run_scenario(scenario: dict, days: int) -> dict:
    """Run a scenario dict day by day and summarise the period (plant-loop flows summed when decoupled)."""
    states = []
    flows = {"fish_water_n_g": 0.0, "salts_n_g": 0.0, "plant_n_uptake_g": 0.0, "acid_demand_g_CaCO3_eq": 0.0}
    with tempfile.TemporaryDirectory() as tmp:
        working = Path(tmp) / "working.json"
        working.write_text(json.dumps(scenario), encoding="utf-8")
        for _ in range(days):
            simulate_crop_cycle.run_one_day(working).replace(working)
            states.append(json.loads(working.read_text(encoding="utf-8")))
    final = states[-1]
    base_g: dict[str, float] = {}
    for st in states:
        der = st["derived"]
        for k, v in ((der.get("ph_buffer") or {}).get("base_dose_g_total") or {}).items():
            base_g[k] = base_g.get(k, 0.0) + v
        for k in flows:
            flows[k] += (der.get("plant_loop") or {}).get(k) or 0.0
    water = [st["water_state"] for st in states]
    events = final.get("harvest_events", [])
    out = {
        "loop_type": final["system"].get("loop_type", "coupled"),
        "harvested_kg": round(sum(e["harvested_mass_kg"] for e in events), 3),
        "harvest_count": len(events),
        "mean_plant_growth_score": round(sum(st["derived"]["plant_growth_score"] for st in states) / days, 3),
        "nitrate_availability_min": min(st["derived"]["nitrate_availability_score"] for st in states),
        "fish_loop_nitrate_mg_L_min": min(w["nitrate_mg_L"] for w in water),
        "fish_loop_nitrate_mg_L_max": max(w["nitrate_mg_L"] for w in water),
        "fish_loop_tan_mg_L_max": max(w["tan_mg_L"] for w in water),
        "fish_loop_pH_end": water[-1]["pH"],
        "base_dose_g_total_period": {k: round(v, 1) for k, v in base_g.items()},
        "base_dose_g_total_all_bases": round(sum(base_g.values()), 1),
        "alkalinity_terms_last_day_mg_L": (final["derived"].get("ph_buffer") or {}).get("terms_mg_L_as_CaCO3"),
        "fish_biomass_kg_end": final["fish_batch"]["total_biomass_kg"],
        "feed_kg_period": round(sum(st["derived"]["daily_feed_kg"] for st in states), 3),
    }
    if final["derived"].get("plant_loop") is not None:
        supplied = flows["fish_water_n_g"] + flows["salts_n_g"]
        out["plant_loop_period"] = {**{k: round(v, 2) for k, v in flows.items()},
                                    "fish_water_share_of_n_supplied": round(flows["fish_water_n_g"] / supplied, 4) if supplied else None}
    return out


def run_check(spec: dict, days: int | None = None) -> dict:
    days = int(days or spec.get("days") or 35)
    coupled = json.loads(project_path(spec["coupled_scenario"]).read_text(encoding="utf-8"))
    decoupled = json.loads(project_path(spec["decoupled_scenario"]).read_text(encoding="utf-8"))
    cases = [{"case": "base", "patch": {}}] + list(spec.get("sensitivity_cases") or [])
    for case in cases:
        if case.get("scale_to_build"):
            case["patch"] = deep_merge(build_scaled_patch(spec["yearly_cross_check"]["run_file"], coupled), case.get("patch") or {})

    rows = []
    for case in cases:
        patch = case.get("patch") or {}
        c_res = run_scenario(deep_merge(coupled, patch.get("both", {})), days) if case.get("run_coupled", True) else None
        d_scen = deep_merge(deep_merge(decoupled, patch.get("both", {})), patch.get("decoupled", {}))
        d_res = run_scenario(d_scen, days)
        row = {"case": case["case"], "description": case.get("description", "base scenarios as filed"),
               "patch": patch, "coupled": c_res, "decoupled": d_res}
        if c_res is not None:
            row["decoupled_minus_coupled_base_dose_g"] = round(d_res["base_dose_g_total_all_bases"] - c_res["base_dose_g_total_all_bases"], 1)
            row["decoupled_over_coupled_harvest"] = (round(d_res["harvested_kg"] / c_res["harvested_kg"], 3)
                                                     if c_res["harvested_kg"] else None)
        rows.append(row)

    result = {
        "estimate_status": "scenario_estimate",
        "label": LABEL,
        "generated_by": "scripts/decoupled_daily_check.py",
        "days": days,
        "coupled_scenario": spec["coupled_scenario"],
        "decoupled_scenario": spec["decoupled_scenario"],
        "cases": rows,
        "not_included": SCOPE,
    }

    yearly = spec.get("yearly_cross_check")
    if yearly:
        result["yearly_cross_check"] = yearly_cross_check(yearly, rows)
    return result


def build_mid_sizing(run_file: str) -> tuple[object, dict, dict, dict]:
    dl = _load_decoupled_check()
    run = json.loads(project_path(run_file).read_text(encoding="utf-8"))
    dspec = run.get("decoupled_loop_check", run)
    base = dl.lv.load_base(dspec)
    sizing = dl.cs.build_result(dl.builds(base, dspec)["decoupled"], run_simulation=False)["cases"]["mid"]["sizing"]
    return dl, dspec, base, sizing


def build_scaled_patch(run_file: str, coupled: dict) -> dict:
    """Patch that gives the fixture the yearly build's feed, water and plant-loop volume per m2 of raft.

    Fish biomass is set so the scenario's feed rate gives the build's feed per m2. The fish loop is the
    build's water less its raft troughs; fish water in is the catalog makeup fraction of the plant loop.
    The decoupled biofilter stays as filed. Nitrification surfaces and plants stay as in the fixture.
    """
    dl, _, _, s = build_mid_sizing(run_file)
    area = coupled["system"]["nitrification_surfaces"]["raft_grow_area_m2"]
    per_m2 = area / s["grow_area_m2"]
    feed_kg = s["feed_kg_day"] * per_m2
    rate = coupled["feeding"]["feed_rate_percent_body_weight_per_day"] / 100.0
    biomass = feed_kg / rate
    count = max(1, round(biomass * 1000.0 / coupled["fish_batch"]["average_weight_g"]))
    plant_l = s["hydro_volume_m3"] * per_m2 * 1000.0
    total_l = s["system_water_m3"] * per_m2 * 1000.0
    makeup = dl.cs.load_json(dl.cs.DEFAULT_COMPONENTS)["design_rules"]["makeup_water_fraction_per_day"]["high"]
    return {
        "both": {"fish_batch": {"total_biomass_kg": round(biomass, 2), "count": count},
                 "system": {"water_volume_l": round(total_l, 1)}},
        "decoupled": {"system": {"water_volume_l": round(total_l - plant_l, 1)},
                      "plant_loop": {"volume_l": round(plant_l, 1), "fish_water_in_l_per_day": round(plant_l * makeup, 1)}},
        "basis": f"{run_file} mid sizing per m2: feed {s['feed_kg_day'] / s['grow_area_m2'] * 1000:.1f} g/m2/day, "
                 f"water {s['system_water_m3'] / s['grow_area_m2'] * 1000:.0f} L/m2, raft troughs {s['hydro_volume_m3'] / s['grow_area_m2'] * 1000:.0f} L/m2; "
                 f"fish water in = makeup fraction {makeup} x plant loop",
    }


def yearly_cross_check(cfg: dict, rows: list[dict]) -> dict:
    """Mid-case decoupled cost per kg plant with each case's fish-water N share as the saving fraction."""
    dl, dspec, base, _ = build_mid_sizing(cfg["run_file"])
    comp = dl.cs.load_json(dl.cs.DEFAULT_COMPONENTS)["design_rules"]
    rule = (comp.get("decoupled_fertiliser_saving_fraction") or {}).get("high")

    def mid_cost(saving: float | None) -> tuple[float | None, str | None]:
        extra = None if saving is None else {"design_overrides": {"decoupled_fertiliser_saving_fraction": saving}}
        res = dl.cs.build_result(dl.builds(base, dspec, extra)["decoupled"], run_simulation=False)
        mid = res["cases"]["mid"]
        return mid["cost_per_kg_plant"], res["currency_code"]

    rule_cost, cur = mid_cost(None)
    out = {"run_file": cfg["run_file"], "currency_code": cur, "rule_saving_fraction": rule,
           "decoupled_cost_per_kg_plant_mid_rule": rule_cost, "cases": [],
           "note": "The daily share is for N only; the rule saves the same fraction of every salt. Yield and every "
                   "other input stay as in the yearly check."}
    for row in rows:
        share = row["decoupled"]["plant_loop_period"]["fish_water_share_of_n_supplied"]
        cost, _ = mid_cost(share) if share is not None else (None, None)
        out["cases"].append({"case": row["case"], "fish_water_n_share": share, "decoupled_cost_per_kg_plant_mid": cost,
                             "change_from_rule": round(cost - rule_cost, 2) if cost is not None and rule_cost is not None else None})
    return out


def fmt(v, nd: int = 1) -> str:
    return "n/a" if v is None else f"{v:,.{nd}f}"


def summary_lines(res: dict) -> list[str]:
    lines = [f"DECOUPLED DAILY CHECK  {res['days']} days  [{LABEL}]",
             f"  coupled:   {res['coupled_scenario']}",
             f"  decoupled: {res['decoupled_scenario']}", ""]
    for row in res["cases"]:
        c, d, pl = row["coupled"], row["decoupled"], row["decoupled"]["plant_loop_period"]
        lines.append(f"  CASE {row['case']}: {row['description']}")
        if c is not None:
            lines.append(f"    harvest kg      coupled {fmt(c['harvested_kg'], 2)} | decoupled {fmt(d['harvested_kg'], 2)}"
                         f" | ratio {fmt(row['decoupled_over_coupled_harvest'], 2)}")
            lines.append(f"    base dose g     coupled {fmt(c['base_dose_g_total_all_bases'])} | decoupled {fmt(d['base_dose_g_total_all_bases'])}"
                         f" | change {fmt(row['decoupled_minus_coupled_base_dose_g'])}")
            lines.append(f"    nitrate score   coupled min {fmt(c['nitrate_availability_min'], 2)} | decoupled min {fmt(d['nitrate_availability_min'], 2)}")
        else:
            lines.append(f"    harvest kg      decoupled {fmt(d['harvested_kg'], 2)} | base dose g {fmt(d['base_dose_g_total_all_bases'])}")
        lines.append(f"    fish loop       nitrate-N {fmt(d['fish_loop_nitrate_mg_L_min'])}-{fmt(d['fish_loop_nitrate_mg_L_max'])} mg/L"
                     f" | TAN max {fmt(d['fish_loop_tan_mg_L_max'], 2)} mg/L | plant-uptake return last day "
                     f"{fmt((d['alkalinity_terms_last_day_mg_L'] or {}).get('plant_uptake_return'), 3)} mg/L")
        lines.append(f"    plant loop N g  fish water {fmt(pl['fish_water_n_g'])} | salts {fmt(pl['salts_n_g'])} | uptake {fmt(pl['plant_n_uptake_g'])}"
                     f" | fish-water share {fmt(pl['fish_water_share_of_n_supplied'], 3)} | acid demand {fmt(pl['acid_demand_g_CaCO3_eq'])} g CaCO3 eq")
        lines.append("")
    y = res.get("yearly_cross_check")
    if y:
        cur = y["currency_code"] or ""
        lines.append(f"  YEARLY CROSS-CHECK ({y['run_file']}, mid case, {cur}/kg plant)")
        lines.append(f"    rule saving {fmt(y['rule_saving_fraction'], 3)}: {fmt(y['decoupled_cost_per_kg_plant_mid_rule'], 2)}")
        for c in y["cases"]:
            lines.append(f"    {c['case']:<28} N share {fmt(c['fish_water_n_share'], 3)}: {fmt(c['decoupled_cost_per_kg_plant_mid'], 2)}"
                         f" (change {fmt(c['change_from_rule'], 2)})")
        lines.append(f"    {y['note']}")
        lines.append("")
    lines.append(f"  Not included: {res['not_included']}")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_file", help="run JSON with a decoupled_daily_check block")
    parser.add_argument("--days", type=int, help="days to run (default: the run file's days, else 35)")
    parser.add_argument("--out", help="write the full result JSON here")
    args = parser.parse_args(argv)
    spec = json.loads(project_path(args.run_file).read_text(encoding="utf-8"))
    res = run_check(spec.get("decoupled_daily_check", spec), args.days)
    if args.out:
        Path(args.out).write_text(json.dumps(res, indent=2), encoding="utf-8")
    print("\n".join(summary_lines(res)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
