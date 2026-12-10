"""Adjacent-field solutions: change in cost per kg of plant for each lever (Approval Batch 062).

Each lever reads its cost line from the configurator build (mid case) and applies a sourced fraction or
price from runs/adjacent_fields.json. Results are ranges in the build's currency per kg of plant output.
Scenario estimate, not validated. Not profit, payback or viability. Cost figures exclude transport, own
labour, land and packaging.

    python scripts/adjacent_fields.py [runs/adjacent_fields.json] [--out result.json]
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import configure_system as cs  # noqa: E402

HOURS_PER_YEAR = 8760


def mid_case(build_file: str) -> dict:
    build = json.loads((ROOT / build_file).read_text(encoding="utf-8"))["configurator"]["build"]
    result = cs.build_result(build, run_simulation=False)
    return {"currency": result.get("currency_code"), "mid": result["cases"]["mid"]}


def running_line(mid: dict, line_id: str) -> dict:
    return next(r for r in mid["running"] if r["line_id"] == line_id)


def electricity_kwh(mid: dict, category: str) -> float:
    return sum(c.get("electricity_kwh_yr") or 0.0 for c in mid["components"] if c["category"] == category)


def heating_cost(mid: dict) -> float:
    return sum(b["cost_per_year"] for b in mid["breakdown"] if "heating" in b["line"].lower())


def lever_savings(lever: dict, mid: dict) -> tuple[float, float]:
    """Annual saving (low, high) in the build's currency. Positive = cheaper."""
    kind = lever["kind"]
    price = mid["electricity_price_used"]
    if kind == "base_swap":
        line = running_line(mid, lever["line"])
        ratio = lever["equivalent_mass_ratio"]["value"]
        share, lime = lever["share_swapped"], lever["lime_price_per_kg"]

        def saving(s, p):
            swapped = line["quantity"] * s
            return swapped * line["unit_price"] - swapped * ratio * p
        return saving(share["low"], lime["high"]), saving(share["high"], lime["low"])
    if kind == "energy_fraction":
        frac = lever["fraction_saved"]
        if lever["line"] == "heating":
            base = heating_cost(mid)
        else:
            base = electricity_kwh(mid, lever["line"]) * price
        high = frac["high"]
        if high == "oxygen_balance":
            rated = electricity_kwh(mid, lever["line"])
            need = mid["sizing"]["aeration_kwh_yr_oxygen_balance"]
            high = max(0.0, 1 - need / rated) if rated else 0.0
        return base * frac["low"], base * high
    if kind == "feed_fraction":
        cost = running_line(mid, lever["line"])["cost_per_year"]
        return cost * lever["fraction_saved"]["low"], cost * lever["fraction_saved"]["high"]
    if kind == "sludge_water":
        line = running_line(mid, lever["line"])
        sludge_m3 = mid["sizing"]["water_balance"]["terms_l_per_day"]["sludge_l"] * 365 / 1000
        frac = lever["fraction_returned"]
        return (sludge_m3 * frac["low"] * line["unit_price"], sludge_m3 * frac["high"] * line["unit_price"])
    if kind == "solar":
        kwh = mid["electricity_kwh_yr"]
        cuf = lever["cuf"]["value"]
        kw = kwh / HOURS_PER_YEAR if lever["sizing"] == "average_load" else kwh / (HOURS_PER_YEAR * cuf)
        gen = kw * HOURS_PER_YEAR * cuf

        # low: PV power bought at the regulator's levelised tariff (financing included in that tariff);
        # high: straight-line build cost with no interest, as the configurator counts every other part.
        capex = kw * lever["capex_per_kw"]["low"]
        yearly = capex / lever["life_years"]["value"] + capex * lever["om_fraction_of_capex"]["value"]
        return gen * (price - lever["levelised_tariff_per_kwh"]["high"]), gen * price - yearly
    raise ValueError(f"unknown lever kind: {kind}")


def run(spec: dict) -> dict:
    """spec: a run file (with an 'adjacent_fields' block) or the block itself."""
    label = spec.get("label", "Adjacent-field solutions")
    spec = spec.get("adjacent_fields", spec)
    cases = {m: mid_case(f) for m, f in spec["builds"].items()}
    rows = []
    for lever in spec["levers"]:
        case = cases[lever["market"]]
        mid = case["mid"]
        kg = mid["annual_cost_counted"] / mid["cost_per_kg_plant"]
        low, high = lever_savings(lever, mid)
        rows.append({
            "lever_id": lever["lever_id"], "field": lever["field"], "market": lever["market"],
            "currency": case["currency"],
            "saving_per_kg_plant": {"low": round(low / kg, 2), "high": round(high / kg, 2)},
            "share_of_cost_per_kg": {"low": round(low / mid["annual_cost_counted"], 3),
                                     "high": round(high / mid["annual_cost_counted"], 3)},
            "cost_per_kg_plant_mid": round(mid["cost_per_kg_plant"], 2),
        })
    rows.sort(key=lambda r: -r["share_of_cost_per_kg"]["high"])
    return {"label": label, "estimate_status": "scenario_estimate",
            "wording": "scenario estimate, not validated",
            "excluded": "transport, own labour, land, packaging; build-cost interest", "levers": rows}


def summary_lines(result: dict) -> list[str]:
    lines = [result["label"], ""]
    for r in result["levers"]:
        s, p = r["saving_per_kg_plant"], r["share_of_cost_per_kg"]
        lines.append(f"  {r['lever_id']:22} {r['market']:12} {r['currency']} {s['low']:7.2f} to {s['high']:7.2f} per kg plant"
                     f"  ({p['low']:.0%} to {p['high']:.0%} of {r['cost_per_kg_plant_mid']})")
    lines.append("Do not add levers that cut the same kWh (PV and DO control).")
    lines.append("Scenario estimate, not validated. Excludes transport, own labour, land, packaging.")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_file", nargs="?", default="runs/adjacent_fields.json")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    result = run(json.loads((ROOT / args.run_file).read_text(encoding="utf-8")))
    if args.out:
        Path(args.out).write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
