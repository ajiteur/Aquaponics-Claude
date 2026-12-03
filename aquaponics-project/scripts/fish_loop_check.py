"""Does the fish loop pay? Compare an aquaponic build with the same unit run without fish.

The no-fish hydroponic baseline is the configurator build with system_type
"hydroponic_no_fish": the same grow unit, structure, site and location, with no fish, feed, fish
tank, solids filter or biofilter, raft air only, the hydroponic/aquaponic yield ratio (GM_0001)
on the plant yield, and the crop's nitrogen bought as fertiliser salts.

For one grow area, with plant price P and fish price p (both per kg):

    aquaponic margin   = P x plant_kg_aquaponic + p x fish_kg - counted cost_aquaponic
    hydroponic margin  = P x plant_kg_hydroponic - counted cost_hydroponic
    fish loop pays when p >= p* = (cost_aq - cost_hy + P x (plant_kg_hy - plant_kg_aq)) / fish_kg

p* is reported for each cost case (low cost / mid / high cost), at each plant price the run file
gives (with its origin), with every price as listed, with VAT/GST and without VAT/GST. A fish
price grid shows the yearly gap between the two units at each fish price, and a yield-ratio
sensitivity shows p* with the same yield and at the ends of the meta-analysis range.

Scenario estimate, not validated. Counted cost leaves out labour (both units use the same
regime), land, packaging, transport and logistics, and the gaps each build lists. Sale prices
(plant and fish) are used as given, with no VAT/GST moved. Not profit, viability or a quote.

Usage:
    python scripts/fish_loop_check.py runs/fish_loop_basil_karnataka.json [--out result.json]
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

_spec = importlib.util.spec_from_file_location("cost_levers", SCRIPT_DIR / "cost_levers.py")
lv = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("cost_levers", lv)
_spec.loader.exec_module(lv)
cs = lv.cs
ConfigError = cs.ConfigError
CASES = cs.CASES
LABEL = cs.LABEL
VIEWS = ("as_listed", "incl_vat", "excl_vat")
SCOPE = ("Counted cost only: labour (same regime in both units), land, packaging, transport and logistics are "
         "not included, nor the gaps each build lists. Sale prices are used as given. Not profit, viability or a quote.")


def r(x: float | None, nd: int = 2) -> float | None:
    return None if x is None else round(x, nd)


def break_even_fish_price(aq: dict, hy: dict, plant_price: float) -> float | None:
    """Fish price at which the aquaponic unit earns the same as the no-fish unit (same grow area)."""
    fish = aq["sizing"].get("fish_kg_yr")
    if not fish or aq["annual_cost_counted"] is None or hy["annual_cost_counted"] is None:
        return None
    if aq["sizing"].get("plant_kg_yr") is None or hy["sizing"].get("plant_kg_yr") is None:
        return None
    d_cost = aq["annual_cost_counted"] - hy["annual_cost_counted"]
    d_plant = hy["sizing"]["plant_kg_yr"] - aq["sizing"]["plant_kg_yr"]
    return (d_cost + plant_price * d_plant) / fish


def advantage(aq: dict, hy: dict, plant_price: float, fish_price: float) -> float | None:
    """Aquaponic margin minus no-fish margin per year (positive: the fish loop pays)."""
    try:
        return (plant_price * aq["sizing"]["plant_kg_yr"] + fish_price * aq["sizing"]["fish_kg_yr"]
                - aq["annual_cost_counted"]) - (plant_price * hy["sizing"]["plant_kg_yr"] - hy["annual_cost_counted"])
    except TypeError:
        return None


def pair(base: dict, view: str, hydro_patch: dict | None = None,
         paths: tuple[Path, Path, Path] | None = None) -> tuple[dict, dict]:
    aq = copy.deepcopy(base)
    aq["tax_view"] = view
    aq.pop("fish_credit", None)
    aq["system_type"] = "aquaponic"
    hy = copy.deepcopy(aq)
    hy["system_type"] = "hydroponic_no_fish"
    if hydro_patch:
        hy = lv.sw.deep_merge(hy, hydro_patch)
    kw = {} if paths is None else dict(components_path=paths[0], species_path=paths[1], locations_path=paths[2])
    return (cs.build_result(aq, run_simulation=False, **kw), cs.build_result(hy, run_simulation=False, **kw))


def water_row(w: dict | None) -> dict:
    """Water bought: L/day and L/kg (per kg plant and per kg fish each count all the water; never add them)."""
    w = w or {}
    return {k: w.get(k) for k in ("total_l_per_day", "l_per_kg_plant", "l_per_kg_fish", "l_per_kg_plant_and_fish")}


def case_row(aq: dict, hy: dict, prices: list[dict]) -> dict:
    s_aq, s_hy = aq["sizing"], hy["sizing"]
    return {
        "aquaponic": {"annual_cost": aq["annual_cost_counted"], "plant_kg_yr": r(s_aq.get("plant_kg_yr"), 0),
                      "fish_kg_yr": r(s_aq.get("fish_kg_yr"), 0), "cost_per_kg_plant": aq["cost_per_kg_plant"],
                      "water": water_row(s_aq.get("water_balance"))},
        "no_fish": {"annual_cost": hy["annual_cost_counted"], "plant_kg_yr": r(s_hy.get("plant_kg_yr"), 0),
                    "cost_per_kg_plant": hy["cost_per_kg_plant"], "yield_ratio": s_hy.get("hydroponic_yield_ratio"),
                    "nutrient_n_kg_yr": r(s_hy.get("nutrient_n_kg_yr"), 1), "water": water_row(s_hy.get("water_balance"))},
        "break_even_fish_price": {p["label"]: r(break_even_fish_price(aq, hy, p["value"]), 1) for p in prices},
    }


def run_fish_loop(spec: dict, components_path: Path = cs.DEFAULT_COMPONENTS,
                  species_path: Path = cs.DEFAULT_SPECIES, locations_path: Path = cs.DEFAULT_LOCATIONS) -> dict:
    base = lv.load_base(spec)
    paths = (components_path, species_path, locations_path)
    band = spec.get("plant_price_band")
    if not band or band.get("low") is None or band.get("high") is None:
        raise ConfigError("fish_loop_check needs plant_price_band {low, high, origin}: the plant sale price to compare at.")
    prices = [{"label": "plant_price_low", "value": float(band["low"])},
              {"label": "plant_price_high", "value": float(band["high"])},
              {"label": "plant_at_no_fish_cost", "value": None}]

    views = {}
    for view in VIEWS:
        rows = {}
        aq_res, hy_res = pair(base, view, spec.get("hydro_patch"), paths)
        for case in CASES:
            aq, hy = aq_res["cases"][case], hy_res["cases"][case]
            ps = [dict(p) for p in prices]
            # Plant valued at the no-fish unit's own cost per kg: the per-kg cost view.
            ps[2]["value"] = hy["cost_per_kg_plant"] if hy["cost_per_kg_plant"] is not None else 0.0
            rows[case] = case_row(aq, hy, ps)
        tax_gaps = sorted({g for res in (aq_res, hy_res) for c in res["cases"].values() for g in c["gaps"] if g.startswith("tax: ")})
        views[view] = {"note": cs.TAX_VIEW_NOTES[view], "cases": rows,
                       "prices_used_as_listed": tax_gaps if view != "as_listed" else []}
        if view == "as_listed":
            listed = (aq_res, hy_res)

    aq_res, hy_res = listed
    grid = [float(x) for x in spec.get("fish_price_grid") or []]
    grid_rows = []
    for p in grid:
        row = {"fish_price": p}
        for pr in prices[:2]:
            row[pr["label"]] = r(advantage(aq_res["cases"]["mid"], hy_res["cases"]["mid"], pr["value"], p), 0)
        grid_rows.append(row)

    ratio_rule = cs.load_json(components_path)["design_rules"].get("hydroponic_to_aquaponic_yield_ratio") or {}
    ratios = [("same_yield", 1.0)] + [(k, ratio_rule[k]) for k in ("low", "mid", "high") if ratio_rule.get(k) is not None]
    sens = []
    for label, ratio in ratios:
        patch = {"design_overrides": {"hydroponic_to_aquaponic_yield_ratio": ratio}}
        a, h = pair(base, "as_listed", lv.sw.deep_merge(spec.get("hydro_patch") or {}, patch), paths)
        am, hm = a["cases"]["mid"], h["cases"]["mid"]
        sens.append({"yield_ratio_case": label, "yield_ratio": ratio,
                     "no_fish_plant_kg_yr": r(hm["sizing"]["plant_kg_yr"], 0) if hm["sizing"].get("plant_kg_yr") else None,
                     "no_fish_cost_per_kg_plant": hm["cost_per_kg_plant"],
                     **{pr["label"]: r(break_even_fish_price(am, hm, pr["value"]), 1) for pr in prices[:2]}})

    fish_input = f"{base['fish']}_sale_price_per_kg"
    cat = cs.Catalog(cs.load_json(components_path), cs.load_json(species_path), cs.load_json(locations_path))
    item = cs.location_running(cat, base).get(fish_input) or cat.running.get((fish_input, base["region"]))
    fish_price = None
    if item is not None:
        fish_price = {"input_id": fish_input, "value": item.get("value"), "confidence": item.get("confidence"),
                      "approval_status": item.get("approval_status"), "basis": item.get("price_basis")}

    hy_mid = hy_res["cases"]["mid"]
    only_hydro = sorted(set(hy_mid["gaps"]) - set(aq_res["cases"]["mid"]["gaps"]))
    return {
        "estimate_status": "scenario_estimate",
        "label": f"{LABEL} {SCOPE}",
        "generated_by": "scripts/fish_loop_check.py",
        "build_id": base.get("build_id"),
        "currency_code": aq_res["currency_code"],
        "plant": base["plant"], "fish": base["fish"], "location": base["location"],
        "plant_price_band": band,
        "fish_price_in_catalog": fish_price,
        "fish_price_grid_origin": spec.get("fish_price_grid_origin", "price points to read off, not evidence"),
        "views": views,
        "fish_price_grid_mid": grid_rows,
        "yield_ratio_sensitivity_mid": sens,
        "no_fish_breakdown_mid": hy_mid["breakdown"],
        "no_fish_gaps": hy_mid["gaps"],
        "gaps_only_in_no_fish": only_hydro,
        "not_included": SCOPE,
    }


def fmt(v: Any, nd: int = 1) -> str:
    return "n/a" if v is None else f"{v:,.{nd}f}"


def summary_lines(res: dict) -> list[str]:
    cur = res["currency_code"] or ""
    band = res["plant_price_band"]
    lines = [
        f"FISH LOOP CHECK  {res['build_id']}  [{LABEL}]",
        f"  Does selling {res['fish']} pay for the fish loop, against the same {res['plant']} unit with bought nutrients?",
        f"  Plant price {cur} {band['low']:g}-{band['high']:g}/kg ({band.get('origin', 'origin not given')}).",
        "",
        f"  Break-even {res['fish']} price, {cur}/kg (low cost / mid / high cost). Above it the fish loop pays:",
    ]
    names = {"plant_price_low": f"plant at {cur} {band['low']:g}", "plant_price_high": f"plant at {cur} {band['high']:g}",
             "plant_at_no_fish_cost": "plant at the no-fish cost/kg"}
    for view in VIEWS:
        v = res["views"][view]
        n = len(v["prices_used_as_listed"])
        lines.append(f"    {view} ({v['note']})" + (f"  [{n} price(s) with unknown VAT basis or rate used as listed]" if n else ""))
        for key, name in names.items():
            vals = " / ".join(fmt(v["cases"][c]["break_even_fish_price"][key]) for c in CASES)
            lines.append(f"      {name:<32} {vals}")
    m = res["views"]["as_listed"]["cases"]
    lines += ["", "  THE TWO UNITS (prices as listed; low cost / mid / high cost)"]
    for side, label in (("aquaponic", "aquaponic"), ("no_fish", "no fish   ")):
        lines.append(f"    {label}  cost/yr {' / '.join(fmt(m[c][side]['annual_cost'], 0) for c in CASES)}"
                     f" | plant kg/yr {' / '.join(fmt(m[c][side]['plant_kg_yr'], 0) for c in CASES)}"
                     f" | cost/kg plant {' / '.join(fmt(m[c][side]['cost_per_kg_plant'], 2) for c in CASES)}")
        lines.append(f"               water L/day {' / '.join(fmt(m[c][side]['water']['total_l_per_day'], 0) for c in CASES)}"
                     f" | L/kg plant {' / '.join(fmt(m[c][side]['water']['l_per_kg_plant'], 0) for c in CASES)}"
                     f" | L/kg both {' / '.join(fmt(m[c][side]['water']['l_per_kg_plant_and_fish'], 0) for c in CASES)}")
    lines.append(f"    fish sold by the aquaponic unit: {' / '.join(fmt(m[c]['aquaponic']['fish_kg_yr'], 0) for c in CASES)} kg/yr;"
                 f" nutrient N bought by the no-fish unit: {' / '.join(fmt(m[c]['no_fish']['nutrient_n_kg_yr'], 1) for c in CASES)} kg/yr;"
                 f" yield ratio {' / '.join(fmt(m[c]['no_fish']['yield_ratio'], 2) for c in CASES)}")
    fp = res.get("fish_price_in_catalog")
    if fp and fp.get("value"):
        lines.append(f"    catalog {fp['input_id']}: {cur} {fp['value']['low']:g}-{fp['value']['high']:g}/kg "
                     f"(confidence {fp['confidence']}, {fp['approval_status']})")
    else:
        lines.append(f"    no {res['fish']} sale price in the catalog for this market: read the grid below")
    if res["fish_price_grid_mid"]:
        lines += ["", f"  YEARLY GAP, aquaponic minus no fish (mid case, {cur}/yr; + means the fish loop pays)",
                  f"    grid origin: {res['fish_price_grid_origin']}",
                  f"    {'fish price':>12} {'plant at ' + format(band['low'], 'g'):>16} {'plant at ' + format(band['high'], 'g'):>16}"]
        for row in res["fish_price_grid_mid"]:
            lines.append(f"    {fmt(row['fish_price'], 1):>12} {fmt(row['plant_price_low'], 0):>16} {fmt(row['plant_price_high'], 0):>16}")
    lines += ["", "  YIELD RATIO SENSITIVITY (mid case, break-even fish price at the plant price band)"]
    for row in res["yield_ratio_sensitivity_mid"]:
        lines.append(f"    {row['yield_ratio_case']:<11} ratio {row['yield_ratio']:.2f}: no-fish cost/kg {fmt(row['no_fish_cost_per_kg_plant'], 2)};"
                     f" break-even fish {cur} {fmt(row['plant_price_low'])} / {fmt(row['plant_price_high'])}")
    lines += ["", "  NO-FISH UNIT, WHERE THE MONEY GOES (mid case, per kg plant)"]
    for row in res["no_fish_breakdown_mid"][:8]:
        lines.append(f"    {row['line']:<62} {fmt(row['per_kg_plant'], 2):>8}  {row['share'] * 100:5.1f}%")
    if res["gaps_only_in_no_fish"]:
        lines += ["", "  GAPS ONLY IN THE NO-FISH UNIT (left out, never filled in)"]
        lines += [f"    - {g}" for g in res["gaps_only_in_no_fish"]]
    lines += ["", f"  Not included: {SCOPE}"]
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_file", help="run JSON with a fish_loop_check block")
    parser.add_argument("--out", help="write the full result JSON here")
    args = parser.parse_args(argv)
    try:
        path = Path(args.run_file)
        path = path if path.is_absolute() else PROJECT_ROOT / path
        spec = json.loads(path.read_text(encoding="utf-8"))
        res = run_fish_loop(spec.get("fish_loop_check", spec))
    except ConfigError as exc:
        print(f"Error: {exc}")
        return 2
    if args.out:
        Path(args.out).write_text(json.dumps(res, indent=2), encoding="utf-8")
    print("\n".join(summary_lines(res)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
