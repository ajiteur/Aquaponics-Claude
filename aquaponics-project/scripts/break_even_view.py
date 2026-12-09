"""Break-even view: does the base unit cover its counted cost at the prices in canon?

For each test market, crop, fish (the build's own, or each of the market's fish_options) and unit
type (coupled, decoupled, no fish) it runs the configurator build and sets the counted cost against
the sale prices that canon holds:

    cost per kg plant          counted cost / plant kg (low cost / mid / high cost case)
    margin per kg plant        plant price - cost per kg plant (plants only)
    with fish sold             plant price - (counted cost - fish kg x fish price) / plant kg
    break-even plant price     the plant price at which margin is 0, without and with fish sold
    break-even fish price      (counted cost - plant price x plant kg) / fish kg, at each end of the
                               plant price band: the fish price at which the whole unit covers cost

A score sums up each row: "breaks even in every case" (worst case still >= 0: high cost, low plant
price, low fish price), "does not break even" (best case < 0: low cost, high prices), "depends on
price and cost case" (in between) or "price gap" (no plant price in canon).

Prices are read from canon by reference (the run file names where each one lives). Only prices
approved for scenario use are used; any other price is a gap with its reason. No price is typed
into this script or the run file. Costs are shown as listed, with VAT/GST and without VAT/GST.
Sale prices are shown as listed; their VAT basis is shown where canon records it.

Scenario estimate, not validated. Counted cost leaves out transport, own labour (owner-operated,
uncosted), land, packaging and logistics, and the gaps each build lists. Not profit, viability or
a quote.

Usage:
    python scripts/break_even_view.py runs/break_even_view.json [--out result.json]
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
_lspec = importlib.util.spec_from_file_location("species_legal", PROJECT_ROOT / "src" / "species_legal.py")
sl = importlib.util.module_from_spec(_lspec)
_lspec.loader.exec_module(sl)
ConfigError = cs.ConfigError
CASES = cs.CASES
LABEL = cs.LABEL
UNITS = ("coupled", "decoupled", "no_fish")
SYSTEM_TYPE = {"coupled": "aquaponic", "decoupled": "decoupled", "no_fish": "hydroponic_no_fish"}
USABLE = ("approved", "approved_for_scenario_use")
SCOPE = ("Counted cost only: transport, own labour (owner-operated, uncosted), land, packaging and logistics are not "
         "included, nor the gaps each build lists. Sale prices are used as canon holds them. Not profit, viability "
         "or a quote.")
SCORES = {
    "breaks_even_in_every_case": "Breaks even in every case",
    "depends_on_price_and_cost_case": "Depends on price and cost case",
    "does_not_break_even": "Does not break even",
    "needs_fish_price": "Plants alone do not pay; needs a fish price",
    "price_gap": "Price gap",
}


def r(x: float | None, nd: int = 2) -> float | None:
    return None if x is None else round(x, nd)


def mid(band: dict | None) -> float | None:
    return None if not band else (band["low"] + band["high"]) / 2


# --- prices ----------------------------------------------------------------

def resolve_price(spec: dict, region: str | None, catalog: dict, locations: dict, tax_rules: dict,
                  market: str) -> dict:
    """Read one sale price from canon. Returns {low, high, ...} or {gap: reason}."""
    if "gap" in spec:
        return {"gap": spec["gap"]}
    ref = spec.get("ref", "")
    parts = ref.split(".")
    item = None
    if parts[0] == "locations" and len(parts) == 3:
        item = (locations.get(parts[1]) or {}).get(parts[2])
    elif parts[0] == "catalog" and len(parts) == 3 and parts[1] == "running_inputs":
        matches = [x for x in catalog.get("running_inputs", [])
                   if x.get("input_id") == parts[2] and x.get("region") == (spec.get("region") or region)]
        if spec.get("channel"):
            matches = [x for x in matches if x.get("channel") == spec["channel"]]
        elif len(matches) > 1:
            raise ConfigError(f"price ref {ref!r} has {len(matches)} sales channels "
                              f"({', '.join(str(x.get('channel')) for x in matches)}): name one with 'channel'")
        item = matches[0] if matches else None
    else:
        raise ConfigError(f"price ref {ref!r}: use locations.<location>.<key> or catalog.running_inputs.<input_id>")
    if item is None:
        where = f"{ref} (channel {spec['channel']})" if spec.get("channel") else ref
        return {"gap": f"{where} is not in canon."}
    value = item.get("value", item)
    if value.get("low") is None or value.get("high") is None:
        return {"gap": f"{ref} has no low/high value."}
    if item.get("approval_status") not in USABLE:
        return {"gap": f"{ref} is not approved for scenario use (status {item.get('approval_status')})."}
    tax = item.get("tax") or {}
    vat_included = tax.get("vat_included")
    rule = tax_rules.get(market) or tax_rules.get(region) or {}
    rate = tax.get("vat_rate") if tax.get("vat_rate") is not None else rule.get("reduced_rate")
    out = {
        "low": float(value["low"]), "high": float(value["high"]), "ref": ref,
        "channel": item.get("channel"), "product_form": item.get("product_form"),
        "per": "head" if str(item.get("unit", "")).endswith("/head") else "kg",
        "source": item.get("source") or item.get("price_basis") or ", ".join(item.get("source_ids", [])),
        "confidence": item.get("confidence"),
        "approval": (item.get("approval") or {}).get("scope"),
        "vat_included": vat_included,
        "vat_note": tax.get("note"),
    }
    # Move the price to the other VAT basis only when canon says which basis it is on and gives a rate.
    if vat_included is None or rate is None:
        out["incl_vat"] = out["excl_vat"] = None
        out["vat_basis"] = "not recorded"
    else:
        f = 1 + rate
        lo, hi = out["low"], out["high"]
        out["incl_vat"] = {"low": r(lo if vat_included else lo * f), "high": r(hi if vat_included else hi * f)}
        out["excl_vat"] = {"low": r(lo / f if vat_included else lo), "high": r(hi / f if vat_included else hi)}
        out["vat_basis"] = f"{'includes' if vat_included else 'excludes'} VAT/GST at {rate:.0%}"
    return out


# --- builds ----------------------------------------------------------------

def unit_builds(base: dict, decoupled_patch: dict | None) -> dict[str, dict]:
    out = {}
    for unit in UNITS:
        b = copy.deepcopy(base)
        b.pop("fish_credit", None)
        b["system_type"] = SYSTEM_TYPE[unit]
        if unit == "decoupled" and decoupled_patch:
            b = lv.sw.deep_merge(b, decoupled_patch)
        out[unit] = b
    return out


def margin(price: float | None, cost: float | None, plant_kg: float | None, fish_kg: float,
           fish_price: float | None) -> float | None:
    """Margin per kg plant; fish sold at fish_price when it is given."""
    if price is None or cost is None or not plant_kg:
        return None
    credit = fish_kg * fish_price if fish_price is not None else 0.0
    return price - (cost - credit) / plant_kg


def break_even_fish(cost: float | None, plant_kg: float | None, fish_kg: float, plant_price: float | None) -> float | None:
    if cost is None or not plant_kg or not fish_kg or plant_price is None:
        return None
    return (cost - plant_price * plant_kg) / fish_kg


def score(worst: float | None, best: float | None, fish_missing: bool = False) -> str:
    """fish_missing: a fish unit whose fish price is a gap, so the margins are for plants alone."""
    if worst is None or best is None:
        return "price_gap"
    if worst >= 0:
        return "breaks_even_in_every_case"
    if best < 0:
        return "needs_fish_price" if fish_missing else "does_not_break_even"
    return "depends_on_price_and_cost_case"


def row_for(unit: str, res: dict, plant_price: dict, fish_price: dict,
            plant_up: dict | None = None, fish_up: dict | None = None) -> dict:
    """One unit type: cost and margin per case, the score at the base prices, and the score at the upside
    prices (plant_up / fish_up, another sales channel) where the run file names one."""
    c = res["cases"]
    pb = None if "gap" in plant_price else plant_price
    fb = None if unit == "no_fish" or "gap" in fish_price else fish_price
    cases = {}
    for case in CASES:
        k = c[case]
        cost, s = k["annual_cost_counted"], k["sizing"]
        plant_kg, fish_kg = s.get("plant_kg_yr"), (s.get("fish_kg_yr") or 0) if unit != "no_fish" else 0
        cpk = k["cost_per_kg_plant"]
        pk = per_kg(pb, k)
        net = {e: r((cost - fish_kg * fb[e]) / plant_kg, 2) if fb and plant_kg and cost is not None else None
               for e in ("low", "high")}
        cases[case] = {
            "annual_cost": cost, "plant_kg_yr": r(plant_kg, 0), "fish_kg_yr": r(fish_kg, 0),
            "cost_per_kg_plant": r(cpk, 2),
            "water_l_per_kg_plant": (s.get("water_balance") or {}).get("l_per_kg_plant"),
            "cost_per_kg_plant_incl_vat": r(res["tax_views"]["incl_vat"]["cost_per_kg_plant"][case], 2),
            "cost_per_kg_plant_excl_vat": r(res["tax_views"]["excl_vat"]["cost_per_kg_plant"][case], 2),
            "break_even_plant_price": r(cpk, 2),
            "break_even_plant_price_with_fish_sold": net,
            "plant_price_per_kg": {e: r(pk[e], 2) for e in ("low", "high")} if pk else None,
            "margin_per_kg_plant": {e: r(margin(pk[e], cost, plant_kg, 0, None), 2) if pk else None
                                    for e in ("low", "high")},
            "margin_per_kg_plant_with_fish_sold": {
                e: r(margin(pk[e], cost, plant_kg, fish_kg, fb[e]), 2) if pk and fb else None for e in ("low", "high")},
            "break_even_fish_price": {
                f"plant_price_{e}": r(break_even_fish(cost, plant_kg, fish_kg, pk[e] if pk else None), 1)
                for e in ("low", "high")} if unit != "no_fish" else None,
        }
    worst, middle, best, verdict = scored(unit, c, pb, fb)
    mid_kg = c["mid"]["sizing"].get("plant_kg_yr")
    upside = None
    pu = plant_up if plant_up and "gap" not in plant_up else None
    fu = fish_up if fish_up and "gap" not in fish_up and unit != "no_fish" else None
    if pb and (pu or fu):
        uw, um, ub, uv = scored(unit, c, pu or pb, fu or fb)
        upside = {"plant_channel": (pu or pb).get("channel"),
                  "fish_channel": (fu or fb or {}).get("channel"),
                  "score": uv, "score_label": SCORES[uv], "margin_per_kg_plant_worst_mid_best": [uw, um, ub]}
    return {
        "unit": unit,
        "fish_sold_in_score": fb is not None,
        "score": verdict,
        "score_label": SCORES[verdict],
        "margin_per_kg_plant_worst_mid_best": [worst, middle, best],
        "margin_per_year_mid": r(middle * mid_kg, 0) if middle is not None and mid_kg else None,
        "upside": upside,
        "cases": cases,
        "gaps_mid": c["mid"]["gaps"],
    }


def scored(unit: str, c: dict, pb: dict | None, fb: dict | None) -> tuple:
    """Margin per kg plant worst / mid / best and the score.
    Worst = high cost at the low prices; best = low cost at the high prices; mid = mid case at mid prices."""
    def m(case: str, e: str | None) -> float | None:
        k = c[case]
        pk = per_kg(pb, k)
        price = (mid(pk) if e is None else pk[e]) if pk else None
        fish = (mid(fb) if e is None else fb[e]) if fb else None
        fish_kg = (k["sizing"].get("fish_kg_yr") or 0) if unit != "no_fish" else 0
        return r(margin(price, k["annual_cost_counted"], k["sizing"].get("plant_kg_yr"), fish_kg, fish), 2)
    worst, middle, best = m("high_cost", "low"), m("mid", None), m("low_cost", "high")
    return worst, middle, best, score(worst, best, fish_missing=unit != "no_fish" and fb is None)


def per_kg(p: dict | None, case: dict) -> dict | None:
    """The plant price per kg for one cost case. A price per head becomes per kg with the build's own
    plants started per year and plant kg per year: every plant started is sold as one head (the same
    assumption as the yield anchor). Lighter heads (a light-limited year) may not reach the grade the
    price is for, so a per-head price flatters the margin."""
    if not p or p.get("per") != "head":
        return p
    heads, kg = case["sizing"].get("plants_started_per_yr"), case["sizing"].get("plant_kg_yr")
    if not heads or not kg:
        return None
    return {"low": p["low"] * heads / kg, "high": p["high"] * heads / kg}


def upside_spec(spec: dict) -> dict | None:
    """The upside price: the base price entry with the fields under 'upside' (a channel, say) in place."""
    if not spec.get("upside"):
        return None
    return {**{k: v for k, v in spec.items() if k != "upside"}, **spec["upside"]}


def crop_fish_pairs(market: dict) -> list[tuple[str, str, str]]:
    """(crop, build file, fish) for every row of a market. Each crop build runs with its own fish, or with
    each fish in the market's 'fish_options' (a combination grid: every crop x every fish), so a new fish
    or crop is added through the run file only."""
    out = []
    for crop, build_file in (market.get("builds") or {}).items():
        own = lv.load_base({"build_file": build_file}).get("fish")
        for fish in market.get("fish_options") or [own]:
            out.append((crop, build_file, fish))
    return out


def run_view(spec: dict) -> dict:
    catalog = cs.load_json(cs.DEFAULT_COMPONENTS)
    locations = cs.load_json(cs.DEFAULT_LOCATIONS).get("locations", {})
    tax_rules = catalog.get("tax_rules", {})
    units = spec.get("unit_types") or list(UNITS)
    markets = []
    for market_id, m in (spec.get("markets") or {}).items():
        prices_spec = m.get("prices") or {}
        crops = []
        pairs, excluded = sl.split_pairs(crop_fish_pairs(m), market_id)  # legal filter before any ranking
        for crop, build_file, fish, legal in pairs:
            base = lv.load_base({"build_file": build_file})
            base["fish"] = fish
            if m.get("build_patch"):
                base = lv.sw.deep_merge(base, m["build_patch"])  # e.g. a structure swap (scripts/configurator_grid.py)
            region = base.get("region")
            plant_price = resolve_price(prices_spec.get(crop, {"gap": f"no price entry for {crop}"}), region,
                                        catalog, locations, tax_rules, market_id)
            fish_price = resolve_price(prices_spec.get(fish, {"gap": f"no price entry for {fish}"}), region,
                                       catalog, locations, tax_rules, market_id)
            ups = {k: upside_spec(prices_spec.get(k) or {}) for k in (crop, fish)}
            plant_up, fish_up = (resolve_price(ups[k], region, catalog, locations, tax_rules, market_id)
                                 if ups[k] else None for k in (crop, fish))
            builds = unit_builds(base, m.get("decoupled_patch"))
            rows = []
            currency = None
            for unit in units:
                res = cs.build_result(builds[unit], run_simulation=False)
                currency = res["currency_code"]
                rows.append(row_for(unit, res, plant_price, fish_price, plant_up, fish_up))
            crops.append({"crop": crop, "fish": fish, "build_file": build_file, "build_id": base.get("build_id"),
                          "currency_code": currency, "plant_price": plant_price, "fish_price": fish_price,
                          "plant_price_upside": plant_up, "fish_price_upside": fish_up, "legal": legal,
                          "units": rows})
        markets.append({"market": market_id, "label": m.get("label", market_id), "crops": crops,
                        "excluded_by_law": excluded})
    return {
        "estimate_status": "scenario_estimate",
        "label": f"{LABEL} {SCOPE}",
        "generated_by": "scripts/break_even_view.py",
        "case_order": list(CASES),
        "score_rule": ("worst = high-cost case at the low plant and fish prices; best = low-cost case at the high "
                       "prices; mid = mid case at mid prices. Fish count only where canon has an approved fish price. "
                       "The score uses the base-case sales channel; 'upside' repeats it with the upside channel."),
        "scores": SCORES,
        "markets": markets,
        "not_included": SCOPE,
    }


# --- text summary ----------------------------------------------------------

def fmt(v, nd: int = 0) -> str:
    return "n/a" if v is None else f"{v:,.{nd}f}"


def fish_be_text(v: float | None) -> str:
    """A break-even fish price at or below 0 means the plants alone cover the counted cost."""
    return "n/a" if v is None else ("<= 0 (plants alone cover cost)" if v <= 0 else fmt(v))


def band_text(p: dict, cur: str) -> str:
    if "gap" in p:
        return f"GAP: {p['gap']}"
    channel = f"{p['channel']}: " if p.get("channel") else ""
    return (f"{channel}{cur} {p['low']:g}-{p['high']:g}/{p.get('per', 'kg')} (confidence {p.get('confidence') or 'not recorded'}; "
            f"VAT/GST basis {p['vat_basis']})")


def summary_lines(res: dict) -> list[str]:
    lines = [f"BREAK-EVEN VIEW  [{LABEL}]", "  Cost per kg plant: low cost / mid / high cost case.",
             "  Margin per kg plant: worst / mid / best (worst = high cost at low prices; best = low cost at high prices).",
             "  A score of 'depends' means the unit pays at some prices and cost cases, not at others.", ""]
    for m in res["markets"]:
        for c in m["crops"]:
            cur = c["currency_code"] or ""
            lines.append(f"  {m['label'].upper()}  {c['crop']} + {c['fish']}  ({c['build_file']})")
            lines.append(f"    {c['crop']} price: {band_text(c['plant_price'], cur)}")
            lines.append(f"    {c['fish']} price: {band_text(c['fish_price'], cur)}")
            if c.get("legal"):
                lines.append(f"    legal: {c['crop']} {sl.flag_text(c['legal']['crop'])}; "
                             f"{c['fish']} {sl.flag_text(c['legal']['fish'])}")
            for k, name in (("plant_price_upside", c["crop"]), ("fish_price_upside", c["fish"])):
                if c.get(k):
                    lines.append(f"    {name} upside price: {band_text(c[k], cur)}")
            for u in c["units"]:
                k = u["cases"]
                w, mm, b = u["margin_per_kg_plant_worst_mid_best"]
                lines.append(f"    {u['unit']:<10} {u['score_label']:<44} cost/kg {' / '.join(fmt(k[x]['cost_per_kg_plant'], 1) for x in CASES)}"
                             f" | margin/kg {fmt(w, 1)} / {fmt(mm, 1)} / {fmt(b, 1)}"
                             f"{' (fish sold)' if u['fish_sold_in_score'] else ''}")
                if u.get("upside"):
                    uw, um, ub = u["upside"]["margin_per_kg_plant_worst_mid_best"]
                    lines.append(f"               upside: {u['upside']['score_label']} | margin/kg {fmt(uw, 1)} / {fmt(um, 1)} / {fmt(ub, 1)}")
                if u["unit"] != "no_fish":
                    be = k["mid"]["break_even_fish_price"]
                    lines.append(f"               break-even {c['fish']} price (mid): {fish_be_text(be['plant_price_low'])}"
                                 f" at the low and {fish_be_text(be['plant_price_high'])} at the high {c['crop']} price")
            lines.append("")
        for x in m.get("excluded_by_law") or []:
            lines.append(f"  {m['label'].upper()}  {x['crop']} + {x['fish']}: NOT RANKED, {x['reason']}")
    lines.append(f"  Not included: {SCOPE}")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_file", nargs="?", default="runs/break_even_view.json",
                        help="run JSON with a break_even_view block")
    parser.add_argument("--out", help="write the full result JSON here")
    args = parser.parse_args(argv)
    try:
        path = Path(args.run_file)
        path = path if path.is_absolute() else PROJECT_ROOT / path
        spec = json.loads(path.read_text(encoding="utf-8"))
        res = run_view(spec.get("break_even_view", spec))
    except ConfigError as exc:
        print(f"Error: {exc}")
        return 2
    if args.out:
        Path(args.out).write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n".join(summary_lines(res)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
