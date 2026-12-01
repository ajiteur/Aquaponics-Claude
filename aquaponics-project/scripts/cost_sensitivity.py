#!/usr/bin/env python3
"""Rank which inputs move cost per kg the most (one-at-a-time sensitivity on a configurator build).

Every number the configurator (scripts/configure_system.py) uses is a range {low, high}: a
price, a lifetime, a power rating, a design rule, a species value, a tariff or a wage. This
report holds every input at the middle of its range, then moves one input at a time to the
bottom and to the top of its own range, and re-runs the same configurator. The swing is the
change in mid-case cost per kg of plant between those two runs. Inputs are ranked by swing,
so you can see which few numbers are worth firming up first.

It also flags inputs whose uncertainty is hidden rather than absent:
    no_range       low == high (often a single listing), so the swing shows zero
    single_source  the value rests on one source (corroboration.status = single_source)
    conflicting    sources disagree (corroboration.status = conflicting)
    missing        no value at all (the configurator leaves it out of the totals)

The report only calls the configurator; it never changes how cost is calculated. Any new
catalog input (a running input, a design rule, a species value, a part) is picked up
automatically, as are models a future configurator wires in through those inputs.

Scenario estimate, not validated. One-at-a-time swings ignore interactions between inputs and
are not a probability range. Cost of production only: not profit, viability or a quote.

Usage (from the aquaponics-project folder):
    python scripts/cost_sensitivity.py runs/configure_basil_dwc_nl.json [--top 10] [--out x.json]
    python run.py sensitivity_basil_nl          (a run file with a "sensitivity" block)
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
from typing import Any, Callable

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent

_spec = importlib.util.spec_from_file_location("configure_system", SCRIPT_DIR / "configure_system.py")
cs = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("configure_system", cs)
_spec.loader.exec_module(cs)

ConfigError = cs.ConfigError
LABEL = "Scenario estimate, not validated."
METHOD_NOTE = (
    "One at a time: every input at the middle of its range, one input moved to its own low and high. "
    "Swing = |cost per kg at high - cost per kg at low|, as a share of the mid-case cost per kg. "
    "Interactions are ignored and the swing is not a probability range."
)


# --- finding the inputs -----------------------------------------------------

class Input:
    """One input the build can use: where its range lives and how reliable it is."""

    def __init__(self, input_id: str, label: str, group: str, unit: str | None,
                 get: Callable[[], Any], put: Callable[[Any], None], meta: dict | None):
        self.input_id, self.label, self.group, self.unit = input_id, label, group, unit
        self._get, self._put = get, put
        self.meta = meta or {}

    def range(self) -> dict | None:
        try:
            return cs.as_range(self._get())
        except ConfigError:
            return None

    def set_value(self, x: float) -> Any:
        """Pin the input to x (low = high = x). Returns the original, for restore()."""
        original = copy.deepcopy(self._get())
        current = self._get()
        if isinstance(current, dict) and "low" in current:
            current["low"] = current["high"] = x
        elif isinstance(current, dict) and "value" in current:
            current["value"] = x
        else:
            self._put(x)
        return original

    def restore(self, original: Any) -> None:
        current = self._get()
        if isinstance(current, dict) and isinstance(original, dict):
            current.clear()
            current.update(original)
        else:
            self._put(original)


def _reliability(*blocks: dict | None) -> dict:
    """First tier/confidence/corroboration found in the given metadata blocks."""
    out: dict = {}
    for b in blocks:
        if not isinstance(b, dict):
            continue
        for key in ("source_tier", "confidence", "confidence_reason", "source_ids"):
            if out.get(key) is None and b.get(key) is not None:
                out[key] = b[key]
        corr = b.get("corroboration")
        if out.get("corroboration") is None and isinstance(corr, dict):
            out["corroboration"] = corr.get("status")
    return out


def _dict_slot(container: dict, key: str) -> tuple[Callable, Callable]:
    return (lambda: container.get(key)), (lambda v: container.__setitem__(key, v))


def collect_inputs(catalog: Any, build: dict, components: list[dict]) -> list[Input]:
    inputs: list[Input] = []
    region = build["region"]
    running_ov = build.setdefault("running_overrides", {})
    design_ov = build.setdefault("design_overrides", {})
    species_ov = build.setdefault("species_overrides", {})

    def add(input_id, label, group, unit, container, key, meta, override_box=None, override_key=None):
        # A value the user set in the build wins over the catalog, so that is the one to move.
        okey = override_key or key
        if override_box is not None and okey in override_box:
            get, put = _dict_slot(override_box, okey)
            meta = {"origin": "user_supplied_in_build_file"}
        else:
            get, put = _dict_slot(container, key)
        inputs.append(Input(input_id, label, group, unit, get, put, meta))

    # Location rates (electricity tariff, wage)
    loc = catalog.locations.get(build["location"], {})
    for key, label in (("electricity_per_kwh", "Electricity tariff"), ("wage_per_hour", "Wage per hour")):
        if key in loc or key in running_ov:
            rate = loc.get(key)
            add(f"location.{key}", label, "location rate", None, loc, key,
                rate if isinstance(rate, dict) else None, running_ov)

    # Running inputs priced for this region (feed, fingerlings, seed, water, gas, heat demand, ...)
    # A location's own value (locations[<id>].running_inputs) replaces the region's catalog value.
    loc_running = loc.get("running_inputs") or {}
    region_items = {input_id: item for (input_id, reg), item in catalog.running.items() if reg == region}
    for input_id, item in sorted({**region_items, **loc_running}.items()):
        add(f"running.{input_id}", item.get("label") or input_id.replace("_", " "), "running input",
            item.get("unit"), item, "value", item, running_ov, input_id)

    # Design rules with a numeric range
    for key, rule in sorted(catalog.rules.items()):
        if isinstance(rule, dict) and "low" in rule:
            add(f"design.{key}", key.replace("_", " "), "design rule", rule.get("unit"),
                catalog.rules, key, rule, design_ov)

    # Species sizing values
    for kind, entry in (("plant", catalog.plants[build["plant"]]), ("fish", catalog.fish[build["fish"]])):
        box = species_ov.setdefault(kind, {})
        for key, spec in sorted(entry.get("sizing", {}).items()):
            if isinstance(spec, dict) and "low" in spec:
                add(f"{kind}.{entry['species_key']}.{key}", f"{entry['species_key']} {key.replace('_', ' ')}",
                    f"{kind} species", spec.get("unit"), entry["sizing"], key, spec, box)

    # The chosen parts: price, life and power
    for comp in components:
        cid = comp["component_id"]
        fields = [("capex_per_unit", "price", comp, _reliability(comp.get("price_reliability"), comp.get("capex_per_unit"))),
                  ("lifetime_years", "lifetime", comp, comp.get("lifetime_years")),
                  ("lifetime_hours", "rated hours", comp, comp.get("lifetime_hours"))]
        energy = comp.get("energy")
        if isinstance(energy, dict) and energy.get("power_w_per_unit") is not None:
            fields.append(("power_w_per_unit", "power rating", energy, energy.get("power_w_per_unit")))
        for key, what, container, meta in fields:
            if container.get(key) is None:
                if key in ("capex_per_unit", "lifetime_years"):
                    inputs.append(Input(f"part.{cid}.{key}", f"{comp['name']}: {what}", f"build: {comp['category']}",
                                        None, (lambda: None), (lambda v: None), None))
                continue
            add(f"part.{cid}.{key}", f"{comp['name']}: {what}", f"build: {comp['category']}",
                (container.get(key) or {}).get("unit") if isinstance(container.get(key), dict) else None,
                container, key, meta)

    # Labour regime hours
    regime = catalog.labour_regimes.get(build.get("labour_regime"))
    if regime:
        for key in ("hours_per_m2_yr", "hours_per_kg_output"):
            if regime.get(key) is not None:
                add(f"labour.{regime['regime_id']}.{key}", f"labour {key.replace('_', ' ')}", "labour",
                    None, regime, key, regime)
    return inputs


# --- the sweep --------------------------------------------------------------

def _flags(rng: dict | None, meta: dict) -> list[str]:
    if rng is None:
        return ["missing"]
    flags = []
    if float(rng["low"]) == float(rng["high"]):
        flags.append("no_range")
    corr = meta.get("corroboration")
    if isinstance(corr, dict):
        corr = corr.get("status")
    if corr == "single_source":
        flags.append("single_source")
    elif corr == "conflicting":
        flags.append("conflicting")
    return flags


def load_build(spec: dict) -> dict:
    """A plain build, or a run file with a configurator, swaps or sensitivity block."""
    for key in ("sensitivity", "configurator"):
        if isinstance(spec.get(key), dict) and isinstance(spec[key].get("build"), dict):
            return spec[key]["build"]
    if isinstance(spec.get("swaps"), dict) and isinstance(spec["swaps"].get("base"), dict):
        return spec["swaps"]["base"]
    if "region" in spec and "plant" in spec:
        return spec
    raise ConfigError("No build found: expected a build, or a run file with a configurator/sensitivity 'build'.")


def run_sensitivity(build: dict, top: int = 10,
                    components_path: Path = cs.DEFAULT_COMPONENTS, species_path: Path = cs.DEFAULT_SPECIES,
                    locations_path: Path = cs.DEFAULT_LOCATIONS) -> dict:
    build = copy.deepcopy(build)
    catalog = cs.Catalog(cs.load_json(components_path), cs.load_json(species_path), cs.load_json(locations_path))
    cs.validate_build(catalog, build)
    components = copy.deepcopy(cs.resolve_components(catalog, build))
    base = cs.evaluate_case(catalog, build, "mid", components)
    base_kg = base["cost_per_kg_plant"]
    if base_kg is None:
        raise ConfigError("The mid case has no cost per kg (plant yield missing), so there is nothing to rank.")
    currency = catalog.locations.get(build["location"], {}).get("currency_code")

    rows = []
    for inp in collect_inputs(catalog, build, components):
        rng = inp.range()
        row = {"input_id": inp.input_id, "label": inp.label, "group": inp.group, "unit": inp.unit,
               "low": None, "high": None, "cost_per_kg_at_low": None, "cost_per_kg_at_high": None,
               "swing_per_kg": None, "swing_share_of_mid": None, "used_by_build": None,
               "flags": _flags(rng, inp.meta),
               "source_tier": inp.meta.get("source_tier"), "confidence": inp.meta.get("confidence"),
               "origin": inp.meta.get("origin"), "change_share_per_10pct": None}
        if rng is not None:
            lo, hi = float(rng["low"]), float(rng["high"])
            row["low"], row["high"] = lo, hi
            results = {}
            for end, x in (("low", lo), ("high", hi)):
                original = inp.set_value(x)
                try:
                    results[end] = cs.evaluate_case(catalog, build, "mid", components)["cost_per_kg_plant"]
                finally:
                    inp.restore(original)
            row["cost_per_kg_at_low"] = cs.r(results["low"], 3)
            row["cost_per_kg_at_high"] = cs.r(results["high"], 3)
            if results["low"] is not None and results["high"] is not None:
                swing = abs(results["high"] - results["low"])
                row["swing_per_kg"] = cs.r(swing, 3)
                row["swing_share_of_mid"] = cs.r(swing / base_kg, 4)
                if lo != hi:
                    row["used_by_build"] = swing > 1e-9
            if lo == hi and lo != 0:
                # No range to sweep. Probe a 10% rise instead, only to show whether the build uses the
                # input and how much a 10% error would move cost per kg. This is not a range estimate.
                original = inp.set_value(lo * 1.1)
                try:
                    probe = cs.evaluate_case(catalog, build, "mid", components)["cost_per_kg_plant"]
                finally:
                    inp.restore(original)
                if probe is not None:
                    row["used_by_build"] = abs(probe - base_kg) > 1e-9
                    row["change_share_per_10pct"] = cs.r((probe - base_kg) / base_kg, 4)
        rows.append(row)

    # Inputs with a range that moved nothing are not used by this build (e.g. a wage when labour
    # is uncosted, or media-bed depth in a raft build); keep them out of the ranking, but list them.
    ranked = sorted((x for x in rows if x["used_by_build"] and "no_range" not in x["flags"]),
                    key=lambda x: -x["swing_per_kg"])
    for i, x in enumerate(ranked, 1):
        x["rank"] = i
    hidden = sorted((x for x in rows if "no_range" in x["flags"] and x["used_by_build"]),
                    key=lambda x: -abs(x.get("change_share_per_10pct") or 0))
    missing = [x for x in rows if "missing" in x["flags"]]
    unused = [x for x in rows if x["used_by_build"] is False]

    groups: dict[str, float] = {}
    for b in base["breakdown"]:
        kind = b["line"].split(":", 1)[0]
        groups[kind] = groups.get(kind, 0.0) + (b["share"] or 0.0)

    return {
        "estimate_status": "scenario_estimate",
        "label": f"{LABEL} {METHOD_NOTE} {cs.SCOPE_NOTE}",
        "generated_by": "scripts/cost_sensitivity.py",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "build_id": build.get("build_id"),
        "location": build["location"],
        "currency_code": currency,
        "mid_cost_per_kg_plant": base_kg,
        "mid_cost_share_by_kind": {k: cs.r(v, 4) for k, v in sorted(groups.items(), key=lambda kv: -kv[1])},
        "top_n": top,
        "ranked": ranked,
        "hidden_uncertainty": hidden,
        "missing": missing,
        "not_used_by_build": [x["input_id"] for x in unused],
        "mid_case_gaps": base["gaps"],
    }


# --- output -----------------------------------------------------------------

def _fmt(x: float | None, nd: int = 2) -> str:
    return "n/a" if x is None else f"{x:,.{nd}f}"


def summary_lines(result: dict) -> list[str]:
    cur = result["currency_code"] or ""
    lines = [
        f"COST SENSITIVITY  {result['build_id']} ({result['location']})",
        f"estimate_status: scenario_estimate ({LABEL})",
        f"  Mid-case cost per kg plant: {cur} {_fmt(result['mid_cost_per_kg_plant'])}",
        "  Mid-case share by kind: " + ", ".join(f"{k} {v:.0%}" for k, v in result["mid_cost_share_by_kind"].items()),
        "",
        f"  TOP {result['top_n']} DRIVERS (one at a time, each input across its own range)",
        f"  {'#':>2}  {'swing':>6}  {'per kg at low .. high':>22}  input  [flags]",
    ]
    for x in result["ranked"][: result["top_n"]]:
        flags = f"  [{', '.join(x['flags'])}]" if x["flags"] else ""
        lines.append(
            f"  {x['rank']:>2}  {x['swing_share_of_mid']:>6.1%}  "
            f"{_fmt(x['cost_per_kg_at_low']):>10} .. {_fmt(x['cost_per_kg_at_high']):<9}  "
            f"{x['label']} ({_fmt(x['low'], 3)} to {_fmt(x['high'], 3)}){flags}"
        )
    if result["hidden_uncertainty"]:
        lines += ["", f"  HIDDEN UNCERTAINTY: {len(result['hidden_uncertainty'])} inputs the build uses have low == high, so they",
                  "  show no swing. Change in cost per kg if the value were 10% higher (a probe, not a range):"]
        for x in result["hidden_uncertainty"]:
            extra = [f for f in x["flags"] if f != "no_range"]
            lines.append(f"    {x['change_share_per_10pct']:>+6.1%}  {x['label']} = {_fmt(x['low'], 3)}"
                         + (f"  [{', '.join(extra)}]" if extra else ""))
    if result["missing"]:
        lines += ["", "  MISSING (no value, left out of the totals):"]
        lines += [f"    - {x['label']}" for x in result["missing"]]
    lines += ["", f"  Method: {METHOD_NOTE}", f"  Not included: {cs.SCOPE_NOTE}"]
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("build", help="build JSON, or a run file with a configurator block")
    parser.add_argument("--top", type=int, default=10, help="how many drivers to show (default 10)")
    parser.add_argument("--out", help="write the full result JSON here")
    args = parser.parse_args(argv)
    try:
        build = load_build(cs.load_json(cs.project_path(args.build)))
        result = run_sensitivity(build, top=args.top)
    except ConfigError as exc:
        print(f"Error: {exc}")
        return 2
    if args.out:
        out = cs.project_path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
