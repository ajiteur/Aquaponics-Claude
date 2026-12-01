#!/usr/bin/env python3
"""When do grow lights pay, and how much supplement makes a difference? (sweep on a configurator build)

The configurator's supplemental_lighting site model (scripts/configure_system.py) treats grow
lights as a part with a switch-on rule and a supplement level:
    switch on in a month when the natural DLI inside the cover is below a threshold,
    then top the crop up towards a target DLI (fill_fraction of the shortfall).

This report sweeps that rule on one build and answers three questions:

1. Supplement ladder: lamps top the crop up to X% of the crop's plateau DLI (the DLI above which
   the canon light curve gives no more yield), X = 0, 10, ..., 100. For each step: yield, lamp
   electricity, fixtures, cost per kg, and the marginal cost of the extra kg that step adds
   (change in annual cost / change in kg). A step lowers cost per kg while its marginal cost is
   below the current average; it covers its own running and fixture cost at a price while its
   marginal cost is below that price.
2. Fill grid: fill_fraction x target DLI, so a part-filled shortfall can be compared directly.
3. Month-by-month switch-on rule at the full design: the marginal cost of the kg each month's
   lamp light adds (leave that month out, keep the fixtures), and the electricity price at
   which that month stops paying against the location's approved plant price range.

Each case is run with and without the lamp heat credit (LED electricity replacing heating gas,
capped at each month's heat demand), since the model does not settle how much lamp heat a real
greenhouse can use.

Scenario estimate, not validated. Lamp photons are counted like sunlight on the crop's DLI
curve; Hammock et al. 2023 found some supplemental treatments yielded less than unlit basil, so
real gains may be smaller. Comparing marginal cost with a plant price is a scenario estimate of
whether a lighting step covers its own cost, not profit, margin or viability.

Usage (from the aquaponics-project folder):
    python scripts/lighting_sweep.py runs/lighting_basil_nl.json [--out x.json]
    python run.py lighting_basil_nl          (a run file with a "lighting" block)
Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent

_spec = importlib.util.spec_from_file_location("configure_system", SCRIPT_DIR / "configure_system.py")
cs = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("configure_system", cs)
_spec.loader.exec_module(cs)

ConfigError = cs.ConfigError
LABEL = "Scenario estimate, not validated."
CREDITS = ("none", "capped_monthly")
DEFAULT_LADDER = [i / 10 for i in range(11)]
DEFAULT_FILLS = [0.25, 0.5, 0.75, 1.0]
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


class Runner:
    """Holds the catalog and one base build; evaluates lighting variants of it."""

    def __init__(self, build: dict):
        self.build = copy.deepcopy(build)
        self.catalog = cs.Catalog(cs.load_json(cs.DEFAULT_COMPONENTS), cs.load_json(cs.DEFAULT_SPECIES),
                                  cs.load_json(cs.DEFAULT_LOCATIONS))
        cs.validate_build(self.catalog, self.build)
        self.components = cs.resolve_components(self.catalog, self.build)

    def run(self, lighting: dict | None, cases=cs.CASES, power_price: float | None = None) -> dict:
        b = copy.deepcopy(self.build)
        b.setdefault("site_models", {}).pop("supplemental_lighting", None)
        if lighting is not None:
            b["site_models"]["supplemental_lighting"] = lighting
        if power_price is not None:
            b.setdefault("running_overrides", {})["electricity_per_kwh"] = power_price
        site = cs.site_models(self.catalog, b, self.components)
        return {"site": site, **{c: cs.evaluate_case(self.catalog, b, c, self.components, site) for c in cases}}


def lamp_line(res: dict) -> dict | None:
    return next((l for l in res["components"] if l["category"] == "lighting"), None)


def row_from(res: dict, extra: dict) -> dict:
    mid = res["mid"]
    line = lamp_line(mid)
    lit = res["site"].get("lighting")
    return {
        **extra,
        "cost_per_kg_plant": {c: res[c]["cost_per_kg_plant"] for c in cs.CASES},
        "plant_kg_yr_mid": mid["sizing"]["plant_kg_yr"],
        "annual_cost_mid": mid["annual_cost_counted"],
        "lamp_fixtures": mid["sizing"].get("lamp_fixtures", 0),
        "installed_ppfd_umol_m2_s": lit["installed_ppfd_umol_m2_s"] if lit else 0.0,
        "lamp_kwh_yr_mid": line["electricity_kwh_yr"] if line else 0.0,
        "lamp_capex_total_mid": line["capex_total"] if line else 0.0,
        "lamp_heat_credit_kwh_yr_mid": mid["sizing"].get("lamp_heat_credit_kwh_yr", 0.0),
        "lamp_share_of_crop_light": lit["lamp_share_of_crop_light"] if lit else {"low": 0.0, "high": 0.0},
        "lit_months_dim_end": lit["lit_months"]["low"] if lit else [],
        "lit_months_bright_end": lit["lit_months"]["high"] if lit else [],
    }


def marginal(prev: dict, cur: dict) -> float | None:
    dkg = cur["plant_kg_yr_mid"] - prev["plant_kg_yr_mid"]
    if dkg <= 1e-6:
        return None
    return round((cur["annual_cost_mid"] - prev["annual_cost_mid"]) / dkg, 3)


def location_range(catalog, build: dict, key: str) -> dict | None:
    rng = catalog.locations.get(build["location"], {}).get(key)
    return cs.as_range(rng) if isinstance(rng, dict) else None


def segment_table(runner: Runner, light: dict, lit_base: dict, price: dict | None, tariff: dict | None) -> dict:
    """Cost of the extra kg from one more mol of lamp light, on each straight piece of the DLI curve.

    Per mol reaching the canopy (fixture mol = canopy mol / photon utilisation fraction):
    run cost per mol = electricity (tariff / (3.6 x efficacy x utilisation)) + lamp wear (fixture price over its
    rated photon output); with the heat credit, minus the heating gas the lamp heat replaces.
    Extra kg per mol = anchor yield per day x the curve's slope. Fixture purchase is left out
    (it is sized by the darkest month, not by each mol), so this is the switch-on test for lights
    already installed; the ladder includes fixtures.
    """
    b = runner.build
    cat = runner.catalog
    plant = cat.plants[b["plant"]]
    anchor = cs.species_value(plant, "yield_kg_per_m2_yr", "mid", b, "plant")
    site = runner.run(lit_base, cases=())["site"]
    lit = site["lighting"]
    fixture = cat.component(lit["fixture"])
    eff = (lit["fixture_efficacy_umol_per_j"]["low"] + lit["fixture_efficacy_umol_per_j"]["high"]) / 2
    p = (tariff["low"] + tariff["high"]) / 2 if tariff else None
    util = cs.pick(lit["photon_utilisation_fraction"], "mid", "high")
    kwh_per_mol = 1.0 / (3.6 * eff * util)
    capex = cs.pick(cs.as_range(fixture.get("capex_per_unit")), "mid", "low")
    life_h = cs.pick(cs.as_range(fixture.get("lifetime_hours")), "mid", "high") if fixture.get("lifetime_hours") else None
    ppf = cs.pick(lit["fixture_ppf_umol_s"], "mid", "high") * util
    wear = capex / (life_h * ppf * 3600 / 1e6) if capex and life_h else None
    credit = None
    heat = site.get("heat")
    if heat and heat.get("gas_m3_m2_yr"):
        gas_per_kwh = cs.pick(heat["gas_m3_m2_yr"], "mid", "low") / cs.pick(heat["heat_kwh_th_m2_yr"], "mid", "low")
        gas_price, _ = cs.running_value(cat, "natural_gas_price_per_m3", b["region"], "mid", b)
        credit = kwh_per_mol * gas_per_kwh * gas_price if gas_price is not None else None
    rows = []
    pts = light["points_dli_factor"]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        slope = (y1 - y0) / (x1 - x0)
        kg_per_mol = anchor / 365.0 * slope if anchor else None
        row = {"dli_from": x0, "dli_to": x1, "yield_factor_per_mol": round(slope, 4),
               "extra_kg_per_m2_per_mol": round(kg_per_mol, 5) if kg_per_mol else None}
        if kg_per_mol and p is not None:
            run_cost = kwh_per_mol * p + (wear or 0.0)
            row["run_cost_per_mol"] = round(run_cost, 4)
            row["cost_per_extra_kg"] = round(run_cost / kg_per_mol, 2)
            if credit is not None:
                row["cost_per_extra_kg_with_heat_credit"] = round((run_cost - credit) / kg_per_mol, 2)
            if price:
                row["breakeven_tariff"] = {k: round((price[k] * kg_per_mol - (wear or 0.0)) / kwh_per_mol, 3) for k in ("low", "high")}
        rows.append(row)
    best = {}
    if price:
        for key, field in (("no_heat_credit", "cost_per_extra_kg"), ("with_heat_credit", "cost_per_extra_kg_with_heat_credit")):
            for k in ("low", "high"):
                top = 0.0
                for row in rows:
                    if row.get(field) is not None and row[field] <= price[k]:
                        top = row["dli_to"]
                best.setdefault(key, {})[f"at_price_{k}"] = top
    return {
        "basis": "Mid case: anchor yield, fixture efficacy, photon utilisation and tariff at the middle of their ranges; "
                 "costs are per mol reaching the canopy.",
        "anchor_yield_kg_m2_yr": anchor, "fixture_efficacy_umol_per_j": round(eff, 3),
        "photon_utilisation_fraction_mid": round(util, 3),
        "kwh_per_mol": round(kwh_per_mol, 4), "tariff_mid": p, "lamp_wear_per_mol": round(wear, 5) if wear else None,
        "heat_credit_per_mol": round(credit, 4) if credit is not None else None,
        "segments": rows,
        "highest_dli_worth_topping_up_to": best,
        "note": "A segment pays when its cost per extra kg is below the plant price. Topping up only partly through "
                "a costly low-DLI segment wastes light; full top-ups average over the cheap middle segments.",
    }


def sweep(spec: dict) -> dict:
    build = spec["build"]
    lit_base = dict(spec.get("lighting") or {})
    if not lit_base.get("fixture") or lit_base.get("max_lamp_hours_per_day") is None:
        raise ConfigError("The lighting block needs 'fixture' and 'max_lamp_hours_per_day'.")
    runner = Runner(build)
    light = cs.light_response_for(runner.catalog.plants[build["plant"]])
    if light is None:
        raise ConfigError(f"No light response in canon for {build['plant']}.")
    plateau = next((x for x, y in light["points_dli_factor"] if y >= light["above_last_point"]),
                   light["points_dli_factor"][-1][0])
    base = runner.run(None)
    if base["site"].get("light") is None:
        raise ConfigError("The build has no natural-light model (site_models.light_limited_yield); "
                          "the light-limited yield gap is: " + "; ".join(base["site"]["gaps"]))
    unlit = row_from(base, {"step": "unlit"})
    price_key = spec.get("plant_price_key", f"{build['plant']}_wholesale_price_per_kg")
    price = location_range(runner.catalog, build, price_key)
    tariff = location_range(runner.catalog, build, "electricity_per_kwh")

    ladders, grids, monthly = {}, {}, {}
    for credit in CREDITS:
        rows, prev = [], unlit
        for x in spec.get("ladder_fractions_of_plateau", DEFAULT_LADDER):
            if x == 0:
                rows.append({**unlit, "fraction_of_plateau": 0.0, "target_dli": 0.0, "marginal_cost_per_extra_kg": None})
                continue
            target = round(plateau * x, 3)
            res = runner.run({**lit_base, "target_dli_mol_m2_day": target, "fill_fraction": 1.0,
                              "switch_on_below_dli": target, "lamp_heat_credit": credit})
            row = row_from(res, {"fraction_of_plateau": x, "target_dli": target})
            row["marginal_cost_per_extra_kg"] = marginal(prev, row)
            rows.append(row)
            prev = row
        ladders[credit] = rows

        grid = []
        for target in spec.get("grid_targets_dli", [p[0] for p in light["points_dli_factor"] if p[0] > 0]):
            for fill in spec.get("grid_fill_fractions", DEFAULT_FILLS):
                res = runner.run({**lit_base, "target_dli_mol_m2_day": target, "fill_fraction": fill,
                                  "switch_on_below_dli": target, "lamp_heat_credit": credit})
                grid.append(row_from(res, {"target_dli": target, "fill_fraction": fill}))
        grids[credit] = grid

        # Month by month at the full design: drop one lit month, keep the same fixtures.
        full = {**lit_base, "target_dli_mol_m2_day": plateau, "fill_fraction": 1.0,
                "switch_on_below_dli": plateau, "lamp_heat_credit": credit}
        full_res = runner.run(full, cases=("mid",))
        lit = full_res["site"]["lighting"]
        full["installed_ppfd_umol_m2_s"] = lit["installed_ppfd_umol_m2_s"]
        lit_months = sorted(set(lit["lit_months"]["low"]) | set(lit["lit_months"]["high"]))
        p_lo = tariff["low"] if tariff else None
        p_hi = tariff["high"] if tariff else None
        prices = sorted({p for p in (p_lo, p_hi, 0.0) if p is not None})
        rows_m = []
        for m in range(1, 13):
            r = lit["monthly"][m - 1]
            row = {"month": MONTHS[m - 1], "natural_dli_dim": r["natural_dli_low"], "natural_dli_bright": r["natural_dli_high"],
                   "lamp_dli_mid": round((r["lamp_dli_low"] + r["lamp_dli_high"]) / 2, 2), "lit": m in lit_months}
            if m in lit_months and len(lit_months) > 1:
                others = [x for x in lit_months if x != m]
                pts = []
                for p in prices:
                    a = runner.run({**full, "months": lit_months}, cases=("mid",), power_price=p)["mid"]
                    b_ = runner.run({**full, "months": others}, cases=("mid",), power_price=p)["mid"]
                    dkg = a["sizing"]["plant_kg_yr"] - b_["sizing"]["plant_kg_yr"]
                    dc = a["annual_cost_counted"] - b_["annual_cost_counted"]
                    pts.append((p, dc, dkg))
                dkg = pts[0][2]
                mid_p = (p_lo + p_hi) / 2 if tariff else None
                if dkg > 1e-6:
                    # Annual cost change is linear in the electricity price: dc = a0 + slope x p.
                    (p0, c0, _), (p1, c1, _) = pts[0], pts[-1]
                    slope = (c1 - c0) / (p1 - p0) if p1 != p0 else 0.0
                    a0 = c0 - slope * p0
                    row["extra_kg"] = round(dkg, 1)
                    row["extra_lamp_kwh"] = round(slope, 0)
                    row["marginal_cost_per_extra_kg_mid_tariff"] = round((a0 + slope * mid_p) / dkg, 3) if mid_p is not None else None
                    if price and slope > 0:
                        row["breakeven_electricity_price"] = {
                            "at_price_low": round((price["low"] * dkg - a0) / slope, 3),
                            "at_price_high": round((price["high"] * dkg - a0) / slope, 3)}
            rows_m.append(row)
        monthly[credit] = {"installed_ppfd_umol_m2_s": lit["installed_ppfd_umol_m2_s"], "rows": rows_m}

    segments = segment_table(runner, light, lit_base, price, tariff)

    return {
        "estimate_status": "scenario_estimate",
        "label": f"{LABEL} Lamp photons counted like sunlight on the crop's DLI curve; not profit, margin or viability.",
        "dli_segments": segments,
        "generated_by": "scripts/lighting_sweep.py",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "build_id": build.get("build_id"),
        "currency_code": runner.catalog.locations.get(build["location"], {}).get("currency_code"),
        "lighting_base": lit_base,
        "plateau_dli_mol_m2_day": plateau,
        "plant_price_range": {"key": price_key, **price} if price else None,
        "electricity_tariff_range": tariff,
        "unlit": unlit,
        "ladder": ladders,
        "fill_grid": grids,
        "monthly_switch_on": monthly,
        "caveat": base["site"].get("light", {}).get("basis"),
        "lighting_caveat": runner.run({**lit_base, "lamp_heat_credit": "none"}, cases=("mid",))["site"]["lighting"]["caveat"],
        "gaps": base["mid"]["gaps"],
    }


def summary_lines(res: dict) -> list[str]:
    cur = res["currency_code"] or ""
    pr = res["plant_price_range"]
    u = res["unlit"]
    lines = [f"GROW-LIGHT SWEEP  {res['build_id']}  [{LABEL}]",
             f"  fixture {res['lighting_base']['fixture']}, max {res['lighting_base']['max_lamp_hours_per_day']} lamp h/day, "
             f"crop plateau DLI {res['plateau_dli_mol_m2_day']} mol/m2/day",
             f"  unlit: {u['plant_kg_yr_mid']:.0f} kg/yr, cost per kg (low/mid/high) "
             f"{cur} {u['cost_per_kg_plant']['low_cost']:.2f} / {u['cost_per_kg_plant']['mid']:.2f} / {u['cost_per_kg_plant']['high_cost']:.2f}"]
    if pr:
        lines.append(f"  plant price used for the cover-its-cost test: {cur} {pr['low']}-{pr['high']}/kg ({pr['key']})")
    seg = res["dli_segments"]
    lines += ["", f"  SWITCH-ON TEST: cost of the extra kg from one more mol of lamp light (lights already installed; "
                  f"tariff {cur} {seg['tariff_mid']}/kWh, {seg['kwh_per_mol']} kWh per mol at the canopy, "
                  f"photon utilisation {seg['photon_utilisation_fraction_mid']})",
              "   natural DLI    extra kg/m2 per mol   cost per extra kg (no credit / heat credit)   breakeven tariff at price low-high"]
    for row in seg["segments"]:
        be = row.get("breakeven_tariff") or {}
        cc = row.get("cost_per_extra_kg_with_heat_credit")
        lines.append(f"   {row['dli_from']:4.1f}-{row['dli_to']:4.1f}    {row['extra_kg_per_m2_per_mol'] or 0:.5f}               "
                     f"{row.get('cost_per_extra_kg', 0):6.2f} / {'n/a' if cc is None else f'{cc:.2f}'}"
                     f"                          {be.get('low', 0):.3f}-{be.get('high', 0):.3f} {cur}/kWh")
    if seg.get("highest_dli_worth_topping_up_to"):
        for key, v in seg["highest_dli_worth_topping_up_to"].items():
            lines.append(f"   worth topping up to DLI ({key.replace('_', ' ')}): {v['at_price_low']} at price low, {v['at_price_high']} at price high")
    for credit in CREDITS:
        lines += ["", f"  SUPPLEMENT LADDER (lamps top up to X% of plateau DLI; lamp heat credit: {credit})",
                  "     X   target  kg/yr  fixtures  lamp kWh  cost/kg mid (low-high)   marginal cost per extra kg"]
        for row in res["ladder"][credit]:
            c = row["cost_per_kg_plant"]
            mc = row["marginal_cost_per_extra_kg"]
            lines.append(f"  {row['fraction_of_plateau']:4.0%}  {row['target_dli']:6.2f}  {row['plant_kg_yr_mid']:5.0f}  "
                         f"{row['lamp_fixtures']:8d}  {row['lamp_kwh_yr_mid']:8.0f}  {c['mid']:7.2f} ({c['low_cost']:.2f}-{c['high_cost']:.2f})"
                         f"   {'' if mc is None else f'{mc:.2f}'}")
        mon = res["monthly_switch_on"][credit]
        lines += ["", f"  MONTH BY MONTH at full top-up ({mon['installed_ppfd_umol_m2_s']:.0f} umol/m2/s installed; credit: {credit})",
                  "   month  DLI dim-bright  lamp DLI  extra kg  marginal cost/kg  breakeven tariff at price low-high"]
        for row in mon["rows"]:
            if not row["lit"]:
                lines.append(f"   {row['month']}   {row['natural_dli_dim']:5.1f}-{row['natural_dli_bright']:5.1f}   lights off (natural DLI above the switch-on threshold)")
                continue
            be = row.get("breakeven_electricity_price")
            mc = row.get("marginal_cost_per_extra_kg_mid_tariff")
            lines.append(f"   {row['month']}   {row['natural_dli_dim']:5.1f}-{row['natural_dli_bright']:5.1f}   {row['lamp_dli_mid']:7.2f}  "
                         f"{row.get('extra_kg', 0):8.1f}  {'' if mc is None else f'{mc:15.2f}'}  " +
                         (f"{be['at_price_low']:.3f}-{be['at_price_high']:.3f} {cur}/kWh" if be else ""))
    lines += ["", f"  caveat: {res['lighting_caveat']}"]
    return lines


def load_spec(path: Path) -> dict:
    spec = json.loads(path.read_text(encoding="utf-8"))
    block = spec.get("lighting_sweep", spec)
    if block.get("build_file"):
        run = json.loads(cs.project_path(block["build_file"]).read_text(encoding="utf-8"))
        block = {**block, "build": run["configurator"]["build"]}
    if not isinstance(block.get("build"), dict):
        raise ConfigError("The lighting_sweep block needs build_file (a configurator run) or build.")
    return block


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_file")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    try:
        res = sweep(load_spec(cs.project_path(args.run_file)))
    except ConfigError as exc:
        print(f"Error: {exc}")
        return 2
    if args.out:
        Path(args.out).write_text(json.dumps(res, indent=2), encoding="utf-8")
    print("\n".join(summary_lines(res)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
