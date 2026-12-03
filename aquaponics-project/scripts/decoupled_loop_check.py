"""Decoupled loop check: the same unit as coupled aquaponics, as decoupled aquaponics, and without fish.

The three units share the grow area, structure, site and location:

    coupled     one loop: fish, plants and nitrification share the water and one pH
    decoupled   fish RAS with its own biofilter and pH; water goes one way to a plant loop with its
                own pump and pH. Plants grow at the hydroponic yield (GM_0001 ratio) on fish water
                plus top-up salts: the hydroponic recipe less the share fish water replaces
                (design rule decoupled_fertiliser_saving_fraction, Monsees et al. 2019).
    no fish     the hydroponic baseline (system_type hydroponic_no_fish)

For each cost case it reports cost per kg of plant, the change from coupled to decoupled, and the
fish price at which the decoupled unit earns the same as the no-fish unit (the same formula as
scripts/fish_loop_check.py). A mid-case sensitivity varies the yield ratio (same yield, and the
ends of the meta-analysis range) and the fertiliser saving (none, and the rule value).

Scenario estimate, not validated. Counted cost leaves out labour (the same regime in each unit),
land, packaging, transport and logistics, and the gaps each build lists. Not profit, viability or
a quote.

Usage:
    python scripts/decoupled_loop_check.py runs/decoupled_basil_karnataka.json [--out result.json]
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent

_spec = importlib.util.spec_from_file_location("fish_loop_check", SCRIPT_DIR / "fish_loop_check.py")
fl = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("fish_loop_check", fl)
_spec.loader.exec_module(fl)
lv, cs = fl.lv, fl.cs
ConfigError = cs.ConfigError
CASES = cs.CASES
LABEL = cs.LABEL
UNITS = ("coupled", "decoupled", "no_fish")
SYSTEM_TYPE = {"coupled": "aquaponic", "decoupled": "decoupled", "no_fish": "hydroponic_no_fish"}
SCOPE = fl.SCOPE
r = fl.r


def builds(base: dict, spec: dict, extra: dict | None = None) -> dict[str, dict]:
    """The three builds. decoupled_patch changes the decoupled unit only (its biofilter, say);
    extra (design overrides for a sensitivity case) goes into every unit."""
    out = {}
    for unit in UNITS:
        b = copy.deepcopy(base)
        b.pop("fish_credit", None)
        b["system_type"] = SYSTEM_TYPE[unit]
        if unit == "decoupled" and spec.get("decoupled_patch"):
            b = lv.sw.deep_merge(b, spec["decoupled_patch"])
        if unit == "no_fish" and spec.get("hydro_patch"):
            b = lv.sw.deep_merge(b, spec["hydro_patch"])
        if extra:
            b = lv.sw.deep_merge(b, extra)
        out[unit] = b
    return out


def unit_row(c: dict) -> dict:
    s = c["sizing"]
    return {"annual_cost": c["annual_cost_counted"], "plant_kg_yr": r(s.get("plant_kg_yr"), 0),
            "fish_kg_yr": r(s.get("fish_kg_yr"), 0), "cost_per_kg_plant": c["cost_per_kg_plant"],
            "nutrient_n_kg_yr": r(s.get("nutrient_n_kg_yr"), 1), "capex_total": c["capex_total"],
            "water": water_row(s.get("water_balance"))}


def water_row(w: dict | None) -> dict:
    """Water bought: L/day and L/kg (per kg plant and per kg fish each count all the water; never add them)."""
    w = w or {}
    return {k: w.get(k) for k in ("total_l_per_day", "l_per_kg_plant", "l_per_kg_fish", "l_per_kg_plant_and_fish")}


def run_decoupled(spec: dict) -> dict:
    base = lv.load_base(spec)
    band = spec.get("plant_price_band")
    if not band or band.get("low") is None or band.get("high") is None:
        raise ConfigError("decoupled_loop_check needs plant_price_band {low, high, origin}: the plant sale price to compare at.")
    prices = {"plant_price_low": float(band["low"]), "plant_price_high": float(band["high"])}

    res = {u: cs.build_result(b, run_simulation=False) for u, b in builds(base, spec).items()}
    cases = {}
    for case in CASES:
        c = {u: res[u]["cases"][case] for u in UNITS}
        row = {u: unit_row(c[u]) for u in UNITS}
        cp, dp = c["coupled"]["cost_per_kg_plant"], c["decoupled"]["cost_per_kg_plant"]
        row["decoupled_minus_coupled_cost_per_kg_plant"] = r(dp - cp, 2) if cp is not None and dp is not None else None
        row["break_even_fish_price_decoupled_vs_no_fish"] = {
            k: r(fl.break_even_fish_price(c["decoupled"], c["no_fish"], v), 1) for k, v in prices.items()}
        row["break_even_fish_price_coupled_vs_no_fish"] = {
            k: r(fl.break_even_fish_price(c["coupled"], c["no_fish"], v), 1) for k, v in prices.items()}
        cases[case] = row

    tax = {}
    for view in ("incl_vat", "excl_vat"):
        tax[view] = {u: res[u]["tax_views"][view]["cost_per_kg_plant"] for u in UNITS}

    # Mid-case sensitivity: yield ratio and fertiliser saving, one at a time.
    comp = cs.load_json(cs.DEFAULT_COMPONENTS)["design_rules"]
    ratio_rule = comp.get("hydroponic_to_aquaponic_yield_ratio") or {}
    saving_rule = comp.get("decoupled_fertiliser_saving_fraction") or {}
    sens_cases = [("same_yield", {"hydroponic_to_aquaponic_yield_ratio": 1.0})]
    sens_cases += [(f"yield_ratio_{k}", {"hydroponic_to_aquaponic_yield_ratio": ratio_rule[k]})
                   for k in ("low", "high") if ratio_rule.get(k) is not None]
    sens_cases += [("no_fertiliser_saving", {"decoupled_fertiliser_saving_fraction": 0.0})]
    if saving_rule.get("high") is not None:
        sens_cases += [("fertiliser_saving_rule", {"decoupled_fertiliser_saving_fraction": saving_rule["high"]})]
    sens = []
    for label, overrides in sens_cases:
        rs = {u: cs.build_result(b, run_simulation=False)["cases"]["mid"]
              for u, b in builds(base, spec, {"design_overrides": overrides}).items()}
        sens.append({"case": label, "overrides": overrides,
                     **{f"{u}_cost_per_kg_plant": rs[u]["cost_per_kg_plant"] for u in UNITS},
                     "decoupled_minus_coupled": r(rs["decoupled"]["cost_per_kg_plant"] - rs["coupled"]["cost_per_kg_plant"], 2),
                     **{f"break_even_fish_{k}": r(fl.break_even_fish_price(rs["decoupled"], rs["no_fish"], v), 1)
                        for k, v in prices.items()}})

    # Where the decoupled unit's cost differs from the coupled unit (mid case, per year).
    def lines(c: dict) -> dict:
        return {row["line"]: row["cost_per_year"] for row in c["breakdown"]}
    lc, ld = lines(res["coupled"]["cases"]["mid"]), lines(res["decoupled"]["cases"]["mid"])
    diff = [{"line": k, "coupled": lc.get(k), "decoupled": ld.get(k), "change": r((ld.get(k) or 0) - (lc.get(k) or 0), 0)}
            for k in sorted(set(lc) | set(ld)) if abs((ld.get(k) or 0) - (lc.get(k) or 0)) >= 0.5]
    diff.sort(key=lambda x: -abs(x["change"]))

    mid_d = res["decoupled"]["cases"]["mid"]
    return {
        "estimate_status": "scenario_estimate",
        "label": f"{LABEL} {SCOPE}",
        "generated_by": "scripts/decoupled_loop_check.py",
        "build_id": base.get("build_id"),
        "currency_code": res["coupled"]["currency_code"],
        "plant": base["plant"], "fish": base["fish"], "location": base["location"],
        "plant_price_band": band,
        "cases": cases,
        "cost_per_kg_plant_tax_views": tax,
        "sensitivity_mid": sens,
        "cost_change_coupled_to_decoupled_mid": diff,
        "gaps_only_in_decoupled": sorted(set(mid_d["gaps"]) - set(res["coupled"]["cases"]["mid"]["gaps"])),
        "site_notes_decoupled": res["decoupled"]["site_models"].get("notes", []),
        "not_included": SCOPE,
    }


def fmt(v, nd: int = 1) -> str:
    return "n/a" if v is None else f"{v:,.{nd}f}"


def summary_lines(res: dict) -> list[str]:
    cur = res["currency_code"] or ""
    band = res["plant_price_band"]
    cs_ = res["cases"]
    three = lambda f: " / ".join(f(cs_[c]) for c in CASES)  # noqa: E731
    lines = [
        f"DECOUPLED LOOP CHECK  {res['build_id']}  [{LABEL}]",
        f"  The same {res['fish']} + {res['plant']} unit as coupled aquaponics, as decoupled aquaponics and without fish.",
        f"  Plant price {cur} {band['low']:g}-{band['high']:g}/kg ({band.get('origin', 'origin not given')}).",
        "",
        "  THE THREE UNITS (prices as listed; low cost / mid / high cost)",
    ]
    for u, name in (("coupled", "coupled  "), ("decoupled", "decoupled"), ("no_fish", "no fish  ")):
        lines.append(f"    {name}  cost/kg plant {three(lambda c: fmt(c[u]['cost_per_kg_plant'], 2))}"
                     f" | cost/yr {three(lambda c: fmt(c[u]['annual_cost'], 0))}"
                     f" | plant kg/yr {three(lambda c: fmt(c[u]['plant_kg_yr'], 0))}"
                     f" | fish kg/yr {three(lambda c: fmt(c[u]['fish_kg_yr'], 0))}"
                     f" | salts N kg/yr {three(lambda c: fmt(c[u]['nutrient_n_kg_yr'], 1))}")
        lines.append(f"               water L/day {three(lambda c: fmt(c[u]['water']['total_l_per_day'], 0))}"
                     f" | L/kg plant {three(lambda c: fmt(c[u]['water']['l_per_kg_plant'], 0))}"
                     f" | L/kg fish {three(lambda c: fmt(c[u]['water']['l_per_kg_fish'], 0))}"
                     f" | L/kg both {three(lambda c: fmt(c[u]['water']['l_per_kg_plant_and_fish'], 0))} (shared water: do not add)")
    lines.append(f"    decoupled minus coupled, per kg plant: {cur} {three(lambda c: fmt(c['decoupled_minus_coupled_cost_per_kg_plant'], 2))}")
    for view, label in (("incl_vat", "with VAT/GST"), ("excl_vat", "without VAT/GST")):
        t = res["cost_per_kg_plant_tax_views"][view]
        lines.append(f"    {label}: " + "; ".join(
            f"{u} {' / '.join(fmt(t[u][c], 2) for c in CASES)}" for u in UNITS))
    lines += ["", f"  BREAK-EVEN {res['fish'].upper()} PRICE against the no-fish unit, {cur}/kg (low cost / mid / high cost)"]
    for k, v in (("plant_price_low", band["low"]), ("plant_price_high", band["high"])):
        lines.append(f"    plant at {cur} {v:g}: decoupled {three(lambda c: fmt(c['break_even_fish_price_decoupled_vs_no_fish'][k]))}"
                     f" | coupled {three(lambda c: fmt(c['break_even_fish_price_coupled_vs_no_fish'][k]))}")
    lines += ["", f"  SENSITIVITY (mid case, cost per kg plant; break-even fish price at {cur} {band['low']:g} / {band['high']:g})"]
    for s in res["sensitivity_mid"]:
        lines.append(f"    {s['case']:<24} coupled {fmt(s['coupled_cost_per_kg_plant'], 2)} | decoupled {fmt(s['decoupled_cost_per_kg_plant'], 2)}"
                     f" | no fish {fmt(s['no_fish_cost_per_kg_plant'], 2)} | decoupled - coupled {fmt(s['decoupled_minus_coupled'], 2)}"
                     f" | break-even fish {fmt(s['break_even_fish_plant_price_low'])} / {fmt(s['break_even_fish_plant_price_high'])}")
    lines += ["", f"  WHAT CHANGES FROM COUPLED TO DECOUPLED (mid case, {cur}/yr)"]
    for d in res["cost_change_coupled_to_decoupled_mid"][:10]:
        lines.append(f"    {d['line']:<62} {fmt(d['change'], 0):>10}")
    if res["site_notes_decoupled"]:
        lines += ["", "  NOTES"] + [f"    - {n}" for n in res["site_notes_decoupled"] if n.startswith("Decoupled")]
    if res["gaps_only_in_decoupled"]:
        lines += ["", "  GAPS ONLY IN THE DECOUPLED UNIT (left out, never filled in)"]
        lines += [f"    - {g}" for g in res["gaps_only_in_decoupled"]]
    lines += ["", f"  Not included: {SCOPE}"]
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_file", help="run JSON with a decoupled_loop_check block")
    parser.add_argument("--out", help="write the full result JSON here")
    args = parser.parse_args(argv)
    try:
        path = Path(args.run_file)
        path = path if path.is_absolute() else PROJECT_ROOT / path
        spec = json.loads(path.read_text(encoding="utf-8"))
        res = run_decoupled(spec.get("decoupled_loop_check", spec))
    except ConfigError as exc:
        print(f"Error: {exc}")
        return 2
    if args.out:
        Path(args.out).write_text(json.dumps(res, indent=2), encoding="utf-8")
    print("\n".join(summary_lines(res)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
