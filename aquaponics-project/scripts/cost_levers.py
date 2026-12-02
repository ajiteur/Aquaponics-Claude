"""Rank cost-cutting levers for a configurator build, then stack them to find the cheapest set.

A lever is a patch on a base build (the same patch rules as scripts/compare_swaps.py: dicts
merge, any other value replaces). Each lever is run alone against the base, and the levers are
ranked by how much they lower cost per kg of plant output in the mid case. Then the levers are
stacked in that order, one at a time, so the report shows where the cheapest set ends up and
what each step adds once the steps before it are in.

Each lever has a group:
  ready        evidence-backed and inside the project's approved models; stacked first.
  conditional  depends on a site test, a user choice or a cost the catalog cannot price yet;
               stacked second, on top of the ready set.
  not_run      named for the record (rejected or no number to run); never stacked.

If the build sells its fish (build.fish_credit.enabled, or a lever that turns it on), the metric
is the net cost per kg of plant after the fish sales offset: the plant price at which the unit
covers its counted cost. Otherwise it is the counted cost per kg of plant.

Scenario estimate, not validated. Counted cost leaves out owner labour, land, packaging,
logistics and the gaps each run lists. Not profit, viability or a quote.

Usage:
    python scripts/cost_levers.py runs/levers_basil_karnataka.json [--out result.json]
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

_spec = importlib.util.spec_from_file_location("compare_swaps", SCRIPT_DIR / "compare_swaps.py")
sw = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("compare_swaps", sw)
_spec.loader.exec_module(sw)
cs = sw.cs
ConfigError = cs.ConfigError
CASES = cs.CASES
LABEL = cs.LABEL
GROUPS = ("ready", "conditional", "not_run")


def metric(case: dict) -> float | None:
    """Net cost per kg of plant after the fish sales offset when it is on, else counted cost per kg."""
    fc = case.get("fish_credit")
    if fc:
        return fc["net_cost_per_kg_plant"]
    return case.get("cost_per_kg_plant")


def load_base(spec: dict) -> dict:
    if isinstance(spec.get("base"), dict):
        base = copy.deepcopy(spec["base"])
    elif spec.get("build_file"):
        path = Path(spec["build_file"])
        path = path if path.is_absolute() else PROJECT_ROOT / path
        run = json.loads(path.read_text(encoding="utf-8"))
        base = copy.deepcopy(run.get("configurator", {}).get("build") or run.get("build") or {})
        if not base:
            raise ConfigError(f"{spec['build_file']} has no configurator.build.")
    else:
        raise ConfigError("The levers block needs 'build_file' (a configurator run) or a 'base' build.")
    if spec.get("base_patch"):
        base = sw.deep_merge(base, spec["base_patch"])
    base.pop("simulation_check", None)
    return base


def summarise(result: dict) -> dict:
    c = result["cases"]
    return {
        "metric": {k: metric(c[k]) for k in CASES},
        "cost_per_kg_plant": {k: c[k].get("cost_per_kg_plant") for k in CASES},
        "fish_credit_on": any(c[k].get("fish_credit") for k in CASES),
        "plant_kg_yr": c["mid"]["sizing"].get("plant_kg_yr"),
        "fish_kg_yr": c["mid"]["sizing"].get("fish_kg_yr"),
        "capex_total_mid": c["mid"].get("capex_total"),
        "annual_cost": {k: c[k].get("annual_cost_counted") for k in CASES},
        "plant_kg": {k: c[k]["sizing"].get("plant_kg_yr") for k in CASES},
        "fish_kg": {k: c[k]["sizing"].get("fish_kg_yr") for k in CASES},
        "electricity_kwh_yr_mid": c["mid"].get("electricity_kwh_yr"),
        "gaps": set(result["gaps"]),
    }


def diff(a: float | None, b: float | None) -> float | None:
    return None if a is None or b is None else round(b - a, 3)


def run_levers(spec: dict, components_path: Path = cs.DEFAULT_COMPONENTS,
               species_path: Path = cs.DEFAULT_SPECIES, locations_path: Path = cs.DEFAULT_LOCATIONS) -> dict:
    def run(build: dict) -> dict:
        return summarise(cs.build_result(build, components_path, species_path, locations_path, run_simulation=False))

    base_build = load_base(spec)
    base = run(base_build)
    levers = spec.get("levers") or []
    ids = set()
    for lv in levers:
        if "lever_id" not in lv:
            raise ConfigError("Each lever needs a 'lever_id'.")
        if lv["lever_id"] in ids:
            raise ConfigError(f"Duplicate lever_id '{lv['lever_id']}'.")
        ids.add(lv["lever_id"])
        if lv.get("group", "ready") not in GROUPS:
            raise ConfigError(f"Lever '{lv['lever_id']}': group must be one of {', '.join(GROUPS)}.")
        if lv.get("group", "ready") != "not_run" and not isinstance(lv.get("patch"), dict):
            raise ConfigError(f"Lever '{lv['lever_id']}' needs a 'patch' (or group 'not_run').")

    rows = []
    for lv in levers:
        group = lv.get("group", "ready")
        row = {k: lv.get(k) for k in ("lever_id", "label", "kind", "evidence", "source_ids", "source_tier",
                                      "confidence", "confidence_reason", "origin", "caveat", "trade_off")}
        row["group"] = group
        if group == "not_run":
            row["alone"] = None
            row["reason_not_run"] = lv.get("reason_not_run")
            rows.append(row)
            continue
        res = run(sw.deep_merge(base_build, lv["patch"]))
        row["alone"] = {
            "metric": res["metric"],
            "change_mid": diff(base["metric"]["mid"], res["metric"]["mid"]),
            "change_low_cost": diff(base["metric"]["low_cost"], res["metric"]["low_cost"]),
            "change_high_cost": diff(base["metric"]["high_cost"], res["metric"]["high_cost"]),
            "fish_credit_on": res["fish_credit_on"],
            "plant_kg_yr": res["plant_kg_yr"],
            "fish_kg_yr": res["fish_kg_yr"],
            "new_gaps": sorted(res["gaps"] - base["gaps"]),
            "closed_gaps": sorted(base["gaps"] - res["gaps"]),
        }
        rows.append(row)

    def rank_key(row: dict) -> float:
        ch = (row.get("alone") or {}).get("change_mid")
        return ch if ch is not None else float("inf")

    ranked = sorted([r for r in rows if r["alone"] is not None], key=rank_key)
    for i, r in enumerate(ranked, 1):
        r["rank"] = i

    # Stack: levers in rank order, ready first, then conditional. A lever is kept only if it still
    # lowers mid cost once the levers before it are in (selling fewer fish can undo a feed saving).
    stacks, skipped = [], []
    build = copy.deepcopy(base_build)
    prev = base
    for group in ("ready", "conditional"):
        for r in ranked:
            if r["group"] != group or r["alone"]["change_mid"] is None or r["alone"]["change_mid"] >= 0:
                continue
            lv = next(x for x in levers if x["lever_id"] == r["lever_id"])
            trial = sw.deep_merge(build, lv["patch"])
            res = run(trial)
            step = diff(prev["metric"]["mid"], res["metric"]["mid"])
            if step is None or step >= 0:
                skipped.append({"lever_id": r["lever_id"], "group": group, "step_change_mid": step,
                                "reason": "raises mid cost once the levers before it are in"})
                continue
            build = trial
            stacks.append({
                "lever_id": r["lever_id"], "group": group,
                "metric": res["metric"],
                "step_change_mid": step,
                "fish_credit_on": res["fish_credit_on"],
                "new_gaps": sorted(res["gaps"] - base["gaps"]),
                "_res": res,
            })
            prev = res
    ready_end = next((s for s in reversed(stacks) if s["group"] == "ready"), None)
    all_end = stacks[-1] if stacks else None

    band = spec.get("plant_price_band")
    reading = None
    if band:
        lo, hi = float(band["low"]), float(band["high"])

        def read(res: dict) -> dict:
            out = {}
            for k in CASES:
                v = res["metric"][k]
                if v is None:
                    text = "n/a"
                elif v <= lo:
                    text = "covered at every price in the band"
                elif v <= hi:
                    text = f"covered only at a plant price of {v:,.2f} or more"
                else:
                    text = "not covered even at the top of the band"
                fish_kg, cost, plant_kg = res["fish_kg"][k], res["annual_cost"][k], res["plant_kg"][k]
                # Fish price at which the counted cost is covered with the plant sold at the band's low end.
                need = ((cost - plant_kg * lo) / fish_kg) if fish_kg and cost is not None and plant_kg else None
                out[k] = {"reading": text, "metric": v,
                          "fish_price_needed_at_band_low": None if need is None else round(max(need, 0.0), 2)}
            return out
        reading = {
            "band": band,
            "base": read(base),
            "ready_stack": read(ready_end["_res"]) if ready_end else None,
            "all_stack": read(all_end["_res"]) if all_end else None,
        }
    # Break-even curve: the plant price that covers counted cost at each fish sale price
    # (plant price = (counted cost - fish kg x fish price) / plant kg), for the base build and the
    # all-levers stack. Counted cost does not depend on the fish price, so this needs no reruns.
    curve = None
    grid = spec.get("fish_price_grid")
    if grid:
        def curve_for(res: dict) -> list[dict]:
            rows_ = []
            for p_ in grid:
                row_ = {"fish_price": float(p_)}
                for k in CASES:
                    cost, plant_kg, fish_kg = res["annual_cost"][k], res["plant_kg"][k], res["fish_kg"][k] or 0.0
                    row_[k] = (None if cost is None or not plant_kg
                               else round((cost - fish_kg * float(p_)) / plant_kg, 2))
                rows_.append(row_)
            return rows_
        curve = {"origin": spec.get("fish_price_grid_origin", "price points to read off, not evidence"),
                 "base": curve_for(base),
                 "ready_stack": curve_for(ready_end["_res"]) if ready_end else None,
                 "all_stack": curve_for(all_end["_res"]) if all_end else None}
    for s_ in stacks:
        s_.pop("_res", None)

    return {
        "estimate_status": "scenario_estimate",
        "label": f"{LABEL} {cs.SCOPE_NOTE}",
        "generated_by": "scripts/cost_levers.py",
        "build_id": base_build.get("build_id"),
        "location": base_build.get("location"),
        "currency_code": (cs.load_json(locations_path).get("locations", {}).get(base_build.get("location"), {})
                          .get("currency_code")),
        "metric_basis": ("net cost per kg of plant after the fish sales offset where fish sales are on, "
                         "otherwise counted cost per kg of plant"),
        "base": {"metric": base["metric"], "fish_credit_on": base["fish_credit_on"],
                 "plant_kg_yr": base["plant_kg_yr"], "fish_kg_yr": base["fish_kg_yr"]},
        "levers": rows,
        "ranking": [r["lever_id"] for r in ranked],
        "stack": stacks,
        "stack_skipped": skipped,
        "ready_stack_end": ready_end,
        "all_stack_end": all_end,
        "price_band_reading": reading,
        "break_even_by_fish_price": curve,
        "method": ("Each lever is a patch on the base build, run alone (one at a time), then stacked in rank order: "
                   "ready levers first, conditional levers on top. Only levers that lower mid cost are stacked. "
                   "Interactions are captured in the stack, not in the 'alone' column. Ranges are the "
                   "configurator's low-cost / mid / high-cost cases, not probabilities."),
    }


def fmt(v: Any, nd: int = 2) -> str:
    return "n/a" if v is None else f"{v:,.{nd}f}"


def three(m: dict) -> str:
    return " / ".join(fmt(m.get(k)) for k in CASES)


def summary_lines(result: dict) -> list[str]:
    cur = result.get("currency_code") or ""
    b = result["base"]
    lines = [
        f"COST LEVERS  {result['build_id']} ({result['location']})  [{LABEL}]",
        f"  Metric: {result['metric_basis']}.",
        f"  Base (low / mid / high): {cur} {three(b['metric'])} per kg plant"
        + ("  [fish sold]" if b["fish_credit_on"] else ""),
        "",
        f"  LEVERS ALONE, ranked by mid change ({cur} per kg plant)",
        f"   #  group        mid change   low / high change    lever",
    ]
    for r in sorted([x for x in result["levers"] if x["alone"]], key=lambda x: x["rank"]):
        a = r["alone"]
        lines.append(f"  {r['rank']:>2}  {r['group']:<11} {fmt(a['change_mid']):>10}   "
                     f"{fmt(a['change_low_cost']):>8} / {fmt(a['change_high_cost']):<8}  {r['lever_id']}"
                     + ("  (*)" if a["new_gaps"] else ""))
        lines.append(f"      {r.get('label') or ''}  [confidence {r.get('confidence') or 'not recorded'}]")
        if r.get("caveat"):
            lines.append(f"      caveat: {r['caveat']}")
        for g in a["new_gaps"]:
            lines.append(f"      new gap: {g}")
    nr = [x for x in result["levers"] if x["alone"] is None]
    if nr:
        lines += ["", "  NAMED BUT NOT RUN"]
        for r in nr:
            lines.append(f"    {r['lever_id']}: {r.get('label') or ''}")
            lines.append(f"      why: {r.get('reason_not_run') or 'not recorded'}")
    if result["stack"]:
        lines += ["", f"  STACKED IN RANK ORDER (ready first, then conditional; {cur} per kg plant, low / mid / high)"]
        lines.append(f"    {'base':<34} {three(b['metric'])}")
        for s in result["stack"]:
            lines.append(f"    + {s['lever_id']:<32} {three(s['metric'])}   step {fmt(s['step_change_mid'])}"
                         f"  [{s['group']}]")
    for sk in result.get("stack_skipped", []):
        lines.append(f"    skipped {sk['lever_id']}: {sk['reason']} (step {fmt(sk['step_change_mid'])})")
    rd = result.get("price_band_reading")
    if rd:
        band = rd["band"]
        lines += ["", f"  AGAINST THE PLANT PRICE BAND {cur} {fmt(band['low'], 0)}-{fmt(band['high'], 0)} per kg "
                      f"({band.get('origin', 'origin not recorded')})"]
        for key, label in (("base", "base"), ("ready_stack", "ready stack"), ("all_stack", "all levers stacked")):
            if not rd.get(key):
                continue
            lines.append(f"    {label}:")
            for k in CASES:
                e = rd[key][k]
                lines.append(f"      {k:<9} {e['reading']}; fish price needed with plant at {fmt(band['low'], 0)}: "
                             f"{cur} {fmt(e['fish_price_needed_at_band_low'])} per kg")
    bc = result.get("break_even_by_fish_price")
    if bc:
        lines += ["", f"  BREAK-EVEN PLANT PRICE BY FISH SALE PRICE ({cur} per kg; low / mid / high; "
                      "below zero means the fish alone cover the counted cost)"]
        for key, label in (("base", "base build"), ("ready_stack", "ready stack"), ("all_stack", "all levers stacked")):
            if not bc.get(key):
                continue
            lines.append(f"    {label}:")
            for row in bc[key]:
                lines.append(f"      fish at {fmt(row['fish_price'], 0):>6}: plant must fetch "
                             + " / ".join(fmt(row[k]) for k in CASES))
    lines += ["", "  (*) the lever opens cost gaps, so part of its cost is left out.",
              f"  Method: {result['method']}",
              f"  Not included: {cs.SCOPE_NOTE}"]
    return lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_file")
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    spec = json.loads(Path(args.run_file).read_text(encoding="utf-8"))
    spec = spec.get("levers_run", spec)
    try:
        result = run_levers(spec)
    except ConfigError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print("\n".join(summary_lines(result)))
    if args.out:
        Path(args.out).write_text(json.dumps(result, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
