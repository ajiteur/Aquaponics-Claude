#!/usr/bin/env python3
"""Rank which open values move cost per kg and fish cycles per year the most (one at a time).

Two sets of values are swept, each across its own sourced range:

    configurator values  every price, tariff, design rule, species sizing value, part price, life and power
                         that scripts/configure_system.py uses (found by scripts/cost_sensitivity.py)
    year-run values      the biology that the year nitrogen balance (src/nitrogen_balance.py) reads: fish
                         growth, feeding plan, fish stages, nitrification, nitrate sinks, plant N uptake and
                         scenario placeholders. The run file lists them, each with a path into its model and the
                         path to its sourced range. The tool changes them in memory only; no file is edited.

Each case (crop, fish, test market) reports these metrics:

    cost_per_kg_plant           configurator mid-case counted cost per kg plant. A year-run value reaches it
                                through two ratios: plant kg per m2 per year and fish feed per kg gain (year run,
                                changed value / base), applied to the configurator's plant yield and fish FCR.
    fish_cycles_per_year        fish cycles per tank per year, stock to market size (year run)
    fish_cost_per_kg            feed + fingerlings per kg fish harvested (year run, mid prices of the build)
    plant_kg_per_m2_year        plant harvest per m2 per year (year run)

Swing = |metric at high - metric at low| / metric at base. A value with no range (low == high) gets a 10 % probe
and is listed apart as hidden uncertainty, not ranked. One at a time: interactions are ignored, and a swing is not
a probability range.

Scenario estimate, not validated. Cost of production only (counted cost): transport, own labour, land, packaging,
logistics and financing are not included. Not profit, viability or a quote. Not fish safety.

Usage (from the aquaponics-project folder):
    python scripts/sensitivity_year.py runs/sensitivity_year.json [--out result.json]
    python run.py sensitivity_year
Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import feeding_schedule  # noqa: E402
import fish_growth  # noqa: E402
import fish_mortality  # noqa: E402
import fish_stages  # noqa: E402
import nitrate_sinks  # noqa: E402
import nitrification_model  # noqa: E402
import nitrogen_balance as nb  # noqa: E402
import simulate_day  # noqa: E402


def _load(path: Path, name: str):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


nby = _load(SCRIPT_DIR / "nitrogen_balance_year.py", "nitrogen_balance_year")
sens = _load(SCRIPT_DIR / "cost_sensitivity.py", "cost_sensitivity")
cs = sens.cs

LABEL = "Scenario estimate, not validated."
SCOPE = ("Counted cost of production only: transport, own labour, land, packaging, logistics and financing are not "
         "included. Not profit, viability or a quote. Not fish safety.")
METHOD = ("One at a time: each value moved to the low and the high end of its own sourced range, all else at base. "
          "Swing = |metric at high - metric at low| / metric at base. Interactions are ignored; not a probability range.")
METRICS = ("cost_per_kg_plant", "fish_cycles_per_year", "fish_cost_per_kg", "plant_kg_per_m2_year")
PROBE = 1.1

# Year-run models the tool can change in memory: name -> the module whose load_model() the year run calls.
MODEL_MODULES = {"fish_growth": fish_growth, "feeding_schedule": feeding_schedule, "fish_stages": fish_stages,
                 "nitrification": nitrification_model, "nitrate_sinks": nitrate_sinks, "fish_mortality": fish_mortality}


# --- paths into nested JSON -------------------------------------------------

def _keys(path: str) -> list:
    return [int(k) if k.isdigit() else k for k in path.split(".")]


def get_path(node: Any, path: str) -> Any:
    for k in _keys(path):
        node = node[k]
    return node


def set_path(node: Any, path: str, value: Any) -> None:
    keys = _keys(path)
    for k in keys[:-1]:
        node = node[k]
    node[keys[-1]] = value


def _as_low_high(node: Any) -> tuple[float, float] | None:
    if isinstance(node, dict):
        if isinstance(node.get("low"), (int, float)) and isinstance(node.get("high"), (int, float)):
            return float(node["low"]), float(node["high"])
        if isinstance(node.get("min"), (int, float)) and isinstance(node.get("max"), (int, float)):
            return float(node["min"]), float(node["max"])
    if isinstance(node, list):
        vals = [float(v["value"]) for v in node if isinstance(v, dict) and isinstance(v.get("value"), (int, float))]
        if vals:
            return min(vals), max(vals)
    return None


_FACTS: dict | None = None


def _fact(fact_id: str) -> dict | None:
    """A truth from data/knowledge/atomic_facts/ by its fact_id (read once)."""
    global _FACTS
    if _FACTS is None:
        _FACTS = {}
        for f in sorted((PROJECT_ROOT / "data" / "knowledge" / "atomic_facts").glob("*.json")):
            if "backup" in f.name:
                continue
            data = json.loads(f.read_text(encoding="utf-8"))
            items = data if isinstance(data, list) else data.get("facts", data.get("records", []))
            for x in items:
                if isinstance(x, dict) and x.get("fact_id"):
                    _FACTS.setdefault(x["fact_id"], x)
    return _FACTS.get(fact_id)


def _meta(node: Any) -> dict:
    """Tier, confidence and corroboration from a value's own metadata blocks, else from the first truth it
    names in fact_ids (first found)."""
    out: dict = {}
    if isinstance(node, dict) and not any(k in node for k in ("source_metadata", "review_metadata", "evidence_assessment")):
        fact = next((f for f in map(_fact, node.get("fact_ids") or []) if f), None)
        if fact:
            node = fact

    def visit(n: Any, depth: int) -> None:
        if not isinstance(n, dict) or depth > 2:
            return
        for key in ("source_tier", "trust_tier", "confidence", "replicability"):
            if out.get(key) is None and isinstance(n.get(key), str):
                out[key] = n[key]
        corr = n.get("corroboration")
        if out.get("corroboration") is None and isinstance(corr, dict):
            out["corroboration"] = corr.get("status")
        for key in ("source_metadata", "review_metadata", "evidence_assessment"):
            visit(n.get(key), depth + 1)
    visit(node, 0)
    tier = out.get("source_tier") or out.get("trust_tier")
    corr = out.get("corroboration") or ("single_source" if out.get("replicability") == "single_source" else None)
    return {"source_tier": tier, "confidence": out.get("confidence"), "corroboration": corr}


# --- one year-run value -----------------------------------------------------

class YearInput:
    """A year-run value: where it lives, its sourced range, and how to set it in memory."""

    def __init__(self, spec: dict):
        self.spec = spec
        self.input_id, self.label = spec["id"], spec.get("label", spec["id"])
        self.model, self.kind = spec["model"], spec.get("kind", "value")

    def base_node(self, models: dict) -> Any:
        return models[self.model]

    def range(self, models: dict) -> tuple[tuple[float, float] | None, float | None, dict]:
        """(low, high), base value, reliability metadata. Range None = missing."""
        root = self.base_node(models)
        if self.kind == "size_table_ration":
            return (0.0, 1.0), 0.5, _meta(get_path(root, self.spec.get("meta_path", self.spec["path"].rsplit(".", 1)[0])))
        if self.kind == "pin":
            node = get_path(root, self.spec["path"])
            rng = _as_low_high(node)
            return rng, (rng[0] if rng else None), _meta(get_path(root, self.spec.get("meta_path", self.spec["path"])))
        base = get_path(root, self.spec["path"])
        rng = None
        for rp in self.spec.get("range_paths", []):
            try:
                rng = _as_low_high(get_path(root, rp))
            except (KeyError, IndexError, TypeError):
                rng = None
            if rng:
                break
        if rng is None and isinstance(base, (int, float)):
            rng = (float(base), float(base))
        meta_node = get_path(root, self.spec["meta_path"]) if self.spec.get("meta_path") else \
            get_path(root, self.spec["path"].rsplit(".", 1)[0])
        return rng, (float(base) if isinstance(base, (int, float)) else None), _meta(meta_node)

    def apply(self, models: dict, x: float) -> None:
        root = self.base_node(models)
        if self.kind == "size_table_ration":
            # x = 0: the plan feeds the low end of each size band; x = 1: the high end. Appetite (intake capacity)
            # keeps reading the unchanged high end, so only the ration offered moves.
            for band in get_path(root, self.spec["path"]):
                band["_ration_pct"] = band["min_pct"] + x * (band["max_pct"] - band["min_pct"])
            return
        if self.kind == "pin":
            node = get_path(root, self.spec["path"])
            node["low"] = node["high"] = x
            return
        set_path(root, self.spec["path"], x)


def _ration_aware_feeding_rate_pct(original):
    def wrapped(average_weight_g: float, model: dict, pick: str = "mid") -> float:
        if pick == "mid":
            for band in model["feeding_rate_pct_body_weight_by_size"]["bands"]:
                upper = band["max_g"]
                if average_weight_g >= band["min_g"] and (upper is None or average_weight_g < upper) \
                        and "_ration_pct" in band:
                    return band["_ration_pct"]
        return original(average_weight_g, model, pick)
    return wrapped


@contextlib.contextmanager
def patched_models(models: dict, plant_file: Path):
    """Make the year run read these in-memory model copies instead of the files."""
    saved = {name: mod.load_model for name, mod in MODEL_MODULES.items()}
    saved_json, saved_rate = simulate_day.load_json, fish_growth.feeding_rate_pct
    try:
        for name, mod in MODEL_MODULES.items():
            mod.load_model = (lambda m: (lambda *a, **k: copy.deepcopy(m)))(models[name])
        simulate_day.load_json = lambda p, *a, **k: (copy.deepcopy(models["plant_profile"])
                                                     if Path(p) == plant_file else saved_json(p, *a, **k))
        fish_growth.feeding_rate_pct = _ration_aware_feeding_rate_pct(saved_rate)
        yield
    finally:
        for name, mod in MODEL_MODULES.items():
            mod.load_model = saved[name]
        simulate_day.load_json, fish_growth.feeding_rate_pct = saved_json, saved_rate


# --- one case ---------------------------------------------------------------

class Case:
    def __init__(self, spec: dict, root: dict):
        self.spec = spec
        self.case_id = spec["id"]
        bev_markets = nby.load(root["break_even_view"])["break_even_view"]["markets"]
        market = bev_markets[spec["market"]]
        self.build = sens.load_build(cs.load_json(cs.project_path(market["builds"][spec["crop"]])))
        self.build["fish"] = spec.get("fish", self.build["fish"])
        unit = spec["unit"]
        self.scenario = nby.apply_overrides(nby.load(unit["scenario"]), unit.get("scenario_overrides"))
        self.layout = {"tanks": int(unit.get("tanks", 1)), "beds": int(unit.get("beds", 1))}
        self.feeding = {"source": "feeding_schedule"}
        cat, fname = simulate_day.species_id_to_filename(self.scenario["plant_crop"]["species_id"])
        self.plant_file = Path(simulate_day.SPECIES_DIR / cat / fname)
        self.base_models = {name: mod.load_model() for name, mod in MODEL_MODULES.items()}
        self.base_models["plant_profile"] = simulate_day.load_json(self.plant_file)
        self.base_models["scenario"] = None  # filled after balancing
        if unit.get("balance_to_design_ratio"):
            self.scenario, self.balance_note = nby.balanced_scenario(self.scenario, self.feeding, spec["crop"], self.layout)
        else:
            self.balance_note = None
        self.base_models["scenario"] = self.scenario
        p = nby.prices(spec["market"], market, spec["crop"], self.build["fish"])
        mid = lambda d: None if not d else (d["low_cost"] + d["high_cost"]) / 2.0  # noqa: E731
        self.currency = p["currency_code"]
        self.feed_price, self.fingerling_price = mid(p["feed_per_kg"]), mid(p["fingerling_each"])
        self.catalog = cs.Catalog(cs.load_json(cs.DEFAULT_COMPONENTS), cs.load_json(cs.DEFAULT_SPECIES),
                                  cs.load_json(cs.DEFAULT_LOCATIONS))
        cs.validate_build(self.catalog, self.build)
        self.components = copy.deepcopy(cs.resolve_components(self.catalog, self.build))
        self.base_year = self.year(self.base_models)
        plant = self.catalog.plants[self.build["plant"]]["sizing"]
        fish = self.catalog.fish[self.build["fish"]]["sizing"]
        self.config_mid = {"yield": cs.pick(cs.as_range(plant["yield_kg_per_m2_yr"]), "mid", None),
                           "fcr": cs.pick(cs.as_range(fish["fcr"]), "mid", None)}
        self.base = self.metrics(self.base_year)

    def year(self, models: dict) -> dict:
        with patched_models(models, self.plant_file):
            res = nb.run(copy.deepcopy(models["scenario"]), self.feeding, **self.layout)
        f, pl = res["fish"], res["plants"]
        cost = None
        if self.feed_price is not None and self.fingerling_price is not None and f["harvest_kg_per_year"]:
            cost = (f["feed_kg_per_year"] * self.feed_price + f["fingerlings_per_year"] * self.fingerling_price) \
                / f["harvest_kg_per_year"]
        return {"fish_cycles_per_year": f["cycles_per_year_per_tank"], "fish_cost_per_kg": cost,
                "plant_kg_per_m2_year": pl["harvest_kg_per_m2_year"], "fcr": f["feed_per_kg_gain"],
                "fish_kg_per_year": f["harvest_kg_per_year"]}

    def cost(self, build: dict) -> float | None:
        return cs.evaluate_case(self.catalog, build, "mid", self.components)["cost_per_kg_plant"]

    def metrics(self, yr: dict) -> dict:
        """Year-run metrics plus the configurator cost per kg with the year run's yield and FCR ratios applied."""
        build = copy.deepcopy(self.build)
        b = getattr(self, "base_year", yr)
        ov = build.setdefault("species_overrides", {})
        if b["plant_kg_per_m2_year"] and yr["plant_kg_per_m2_year"] is not None:
            y = self.config_mid["yield"] * yr["plant_kg_per_m2_year"] / b["plant_kg_per_m2_year"]
            ov.setdefault("plant", {})["yield_kg_per_m2_yr"] = {"low": y, "high": y}
        if b["fcr"] and yr["fcr"]:
            fcr = self.config_mid["fcr"] * yr["fcr"] / b["fcr"]
            ov.setdefault("fish", {})["fcr"] = {"low": fcr, "high": fcr}
        return {**{k: yr[k] for k in ("fish_cycles_per_year", "fish_cost_per_kg", "plant_kg_per_m2_year")},
                "cost_per_kg_plant": self.cost(build)}


def _swing(lo: dict, hi: dict, base: dict) -> dict:
    out = {}
    for m in METRICS:
        a, b, c = lo.get(m), hi.get(m), base.get(m)
        out[m] = None if a is None or b is None or not c else round(abs(b - a) / abs(c), 4)
    return out


def _flags(rng, meta: dict) -> list[str]:
    if rng is None:
        return ["missing"]
    flags = ["no_range"] if rng[0] == rng[1] else []
    if meta.get("corroboration") in ("single_source", "conflicting"):
        flags.append(meta["corroboration"])
    return flags


def year_rows(case: Case, inputs: list[YearInput]) -> list[dict]:
    rows = []
    for inp in inputs:
        if inp.spec.get("crops") and case.spec["crop"] not in inp.spec["crops"]:
            continue
        try:
            rng, base_val, meta = inp.range(case.base_models)
        except (KeyError, IndexError, TypeError) as exc:
            rows.append({"input_id": inp.input_id, "label": inp.label, "set": "year_run", "flags": ["missing"],
                         "note": f"path not found: {exc}"})
            continue
        row = {"input_id": inp.input_id, "label": inp.label, "set": "year_run", "model": inp.model,
               "low": rng[0] if rng else None, "high": rng[1] if rng else None, "flags": _flags(rng, meta),
               **meta, "basis": inp.spec.get("basis"), "swing": None, "probe_10pct": None}
        if rng and rng[0] != rng[1]:
            ends = {}
            for end, x in (("low", rng[0]), ("high", rng[1])):
                models = copy.deepcopy(case.base_models)
                inp.apply(models, x)
                ends[end] = case.metrics(case.year(models))
            row["at_low"], row["at_high"] = ends["low"], ends["high"]
            row["swing"] = _swing(ends["low"], ends["high"], case.base)
        elif rng and base_val:
            models = copy.deepcopy(case.base_models)
            inp.apply(models, base_val * PROBE)
            m = case.metrics(case.year(models))
            row["probe_10pct"] = {k: (None if m[k] is None or not case.base[k] else round((m[k] - case.base[k]) / case.base[k], 4))
                                  for k in METRICS}
        rows.append(row)
    return rows


def config_rows(case: Case) -> list[dict]:
    """Configurator values (scripts/cost_sensitivity.py); they reach cost per kg only, not the year run."""
    res = sens.run_sensitivity(case.build, top=10**6)
    rows = []
    for x in res["ranked"] + res["hidden_uncertainty"]:
        swing = None if x["swing_share_of_mid"] is None or "no_range" in x["flags"] else \
            {"cost_per_kg_plant": x["swing_share_of_mid"]}
        probe = {"cost_per_kg_plant": x["change_share_per_10pct"]} if "no_range" in x["flags"] else None
        rows.append({"input_id": x["input_id"], "label": x["label"], "set": "configurator", "model": x["group"],
                     "low": x["low"], "high": x["high"], "flags": x["flags"], "source_tier": x["source_tier"],
                     "confidence": x["confidence"], "swing": swing, "probe_10pct": probe,
                     "cost_per_kg_at_low": x["cost_per_kg_at_low"], "cost_per_kg_at_high": x["cost_per_kg_at_high"]})
    return rows, res["mid_cost_per_kg_plant"]


def run_case(case: Case, inputs: list[YearInput], top: int) -> dict:
    yrows = year_rows(case, inputs)
    crows, config_base = config_rows(case)
    rows = yrows + crows
    ranked = {}
    for m in METRICS:
        hits = [r for r in rows if r.get("swing") and r["swing"].get(m)]
        hits.sort(key=lambda r: -r["swing"][m])
        ranked[m] = [{"rank": i, "input_id": r["input_id"], "label": r["label"], "set": r["set"], "swing": r["swing"][m],
                      "low": r["low"], "high": r["high"], "flags": r["flags"]} for i, r in enumerate(hits[:top], 1)]
    hidden = [r for r in rows if r.get("probe_10pct") and any(v for v in r["probe_10pct"].values())]
    hidden.sort(key=lambda r: -max(abs(v or 0) for v in r["probe_10pct"].values()))
    return {"case": case.case_id, "market": case.spec["market"], "crop": case.spec["crop"], "fish": case.build["fish"],
            "currency_code": case.currency, "unit": case.spec["unit"], "balanced": case.balance_note,
            "base": {**{k: (round(v, 3) if isinstance(v, float) else v) for k, v in case.base.items()},
                     "configurator_cost_per_kg_plant_unlinked": config_base},
            "ranked": ranked, "hidden_uncertainty": [
                {"input_id": r["input_id"], "label": r["label"], "set": r["set"], "value": r["low"],
                 "probe_10pct": r["probe_10pct"], "flags": r["flags"]} for r in hidden],
            "missing": [{"input_id": r["input_id"], "label": r["label"], "note": r.get("note")}
                        for r in rows if "missing" in r["flags"]],
            "rows": rows}


def overall(cases: list[dict], top: int) -> dict:
    """Largest swing of each value over all cases, per metric, then ranked."""
    out = {}
    for m in ("cost_per_kg_plant", "fish_cycles_per_year", "fish_cost_per_kg"):
        best: dict[str, dict] = {}
        for c in cases:
            for r in c["rows"]:
                s = (r.get("swing") or {}).get(m)
                if s and (r["input_id"] not in best or s > best[r["input_id"]]["swing"]):
                    best[r["input_id"]] = {"input_id": r["input_id"], "label": r["label"], "set": r["set"],
                                           "swing": s, "case": c["case"], "low": r["low"], "high": r["high"],
                                           "flags": r["flags"], "source_tier": r.get("source_tier"),
                                           "confidence": r.get("confidence")}
        ranked = sorted(best.values(), key=lambda x: -x["swing"])[:top]
        for i, x in enumerate(ranked, 1):
            x["rank"] = i
        out[m] = ranked
    return out


def run_spec(spec: dict) -> dict:
    cfg = spec["sensitivity_year"]
    top = int(cfg.get("top", 10))
    inputs = [YearInput(s) for s in cfg["year_inputs"]]
    cases = [run_case(Case(c, cfg), inputs, top) for c in cfg["cases"]]
    return {"estimate_status": "scenario_estimate", "label": f"{LABEL} {METHOD} {SCOPE}",
            "generated_by": "scripts/sensitivity_year.py",
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "top_n": top, "overall": overall(cases, top), "cases": cases}


# --- output -----------------------------------------------------------------

def _pct(x) -> str:
    return "  n/a" if x is None else f"{x:5.1%}"


def summary_lines(result: dict) -> list[str]:
    n = result["top_n"]
    lines = ["SENSITIVITY OVER THE YEAR RUN AND THE COST VIEW",
             f"estimate_status: scenario_estimate ({LABEL})", f"  Method: {METHOD}", f"  Not included: {SCOPE}", ""]
    titles = {"cost_per_kg_plant": "cost per kg plant", "fish_cycles_per_year": "fish cycles per year",
              "fish_cost_per_kg": "feed + fingerlings per kg fish"}
    for m, title in titles.items():
        lines.append(f"  TOP {n} BY SWING IN {title.upper()} (largest over all cases)")
        for x in result["overall"][m]:
            flags = f"  [{', '.join(x['flags'])}]" if x["flags"] else ""
            lines.append(f"  {x['rank']:>2}  {_pct(x['swing'])}  {x['label']} ({x['low']:g} to {x['high']:g}; "
                         f"{x['set']}, {x['case']}){flags}")
        if not result["overall"][m]:
            lines.append("      (no ranged value moves this metric)")
        lines.append("")
    for c in result["cases"]:
        b, cur = c["base"], c["currency_code"] or ""
        fc = "n/a" if b["fish_cost_per_kg"] is None else f"{b['fish_cost_per_kg']:,.1f}"
        lines.append(f"  CASE {c['case']}: base cost {cur} {b['cost_per_kg_plant']:,.2f}/kg plant "
                     f"(configurator alone {b['configurator_cost_per_kg_plant_unlinked']:,.2f}), "
                     f"fish {b['fish_cycles_per_year']} cycles/yr, feed + fingerlings {cur} {fc}/kg fish, "
                     f"plants {b['plant_kg_per_m2_year']} kg/m2/yr")
        hid = [h for h in c["hidden_uncertainty"] if h["set"] == "year_run"]
        if hid:
            lines.append("    Year-run values with no range (10 % probe; not ranked):")
            for h in hid:
                p = h["probe_10pct"]
                lines.append(f"      {h['label']} = {h['value']:g}: cost {_pct(p['cost_per_kg_plant'])}, "
                             f"cycles {_pct(p['fish_cycles_per_year'])}, fish cost {_pct(p['fish_cost_per_kg'])}")
        for miss in c["missing"]:
            lines.append(f"    MISSING: {miss['label']}" + (f" ({miss['note']})" if miss.get("note") else ""))
    return lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_file")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    result = run_spec(nby.load(a.run_file))
    if a.out:
        Path(a.out).write_text(json.dumps(result, indent=1), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
