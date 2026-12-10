#!/usr/bin/env python3
"""Run a named local scenario: a crop-cycle simulation and/or the unit-economics comparison.

A "run" is a small JSON file in runs/ that says which simulation scenario to run,
for how many days, which unit configurations and locations to compare, and any
values you want to change (price, labour h/kg, wage, electricity, feed rate ...).

Usage (from the aquaponics-project folder):
    python run.py                 list the runs in runs/
    python run.py <name>          run runs/<name>.json
    python run.py path/to/x.json  run any run file

Output goes to data/simulation/results/local_runs/<name>/ :
    summary.txt, simulation_daily.csv, unit_economics.csv, plus the raw JSON.
Those files are ignored by git, so local runs never clutter the repo.

All results are scenario estimates, not validated. Unit economics covers labour +
electricity only; it is not total operating cost, profit or viability.
Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import copy
import csv
import importlib.util
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent
RUNS_DIR = PROJECT_ROOT / "runs"
OUT_ROOT = PROJECT_ROOT / "data" / "simulation" / "results" / "local_runs"
COMPARE_SCRIPT = PROJECT_ROOT / "scripts" / "compare_unit_configurations.py"
CROP_CYCLE_SCRIPT = PROJECT_ROOT / "src" / "simulate_crop_cycle.py"
CONFIGURATOR_SCRIPT = PROJECT_ROOT / "scripts" / "configure_system.py"
SWAPS_SCRIPT = PROJECT_ROOT / "scripts" / "compare_swaps.py"
SENSITIVITY_SCRIPT = PROJECT_ROOT / "scripts" / "cost_sensitivity.py"
LIGHTING_SCRIPT = PROJECT_ROOT / "scripts" / "lighting_sweep.py"
LEVERS_SCRIPT = PROJECT_ROOT / "scripts" / "cost_levers.py"
FISH_LOOP_SCRIPT = PROJECT_ROOT / "scripts" / "fish_loop_check.py"
DECOUPLED_SCRIPT = PROJECT_ROOT / "scripts" / "decoupled_loop_check.py"
DECOUPLED_DAILY_SCRIPT = PROJECT_ROOT / "scripts" / "decoupled_daily_check.py"
BREAK_EVEN_SCRIPT = PROJECT_ROOT / "scripts" / "break_even_view.py"
GRID_SCRIPT = PROJECT_ROOT / "scripts" / "configurator_grid.py"
N_BALANCE_SCRIPT = PROJECT_ROOT / "scripts" / "nitrogen_balance_year.py"
SENS_YEAR_SCRIPT = PROJECT_ROOT / "scripts" / "sensitivity_year.py"
PLANTING_SCRIPT = PROJECT_ROOT / "scripts" / "planting_schedule.py"
RAFT_BED_SCRIPT = PROJECT_ROOT / "scripts" / "raft_bed.py"
POWER_CUT_MODULE = PROJECT_ROOT / "src" / "power_cut.py"
LABOUR_HOURS_SCRIPT = PROJECT_ROOT / "scripts" / "labour_hours.py"
BIOFILTER_STARTUP_SCRIPT = PROJECT_ROOT / "scripts" / "biofilter_startup.py"
CYCLE_TIMELINE_SCRIPT = PROJECT_ROOT / "scripts" / "cycle_timeline.py"
HARVEST_RHYTHM_SCRIPT = PROJECT_ROOT / "scripts" / "harvest_rhythm.py"
PROBLEM_LIKELIHOOD_SCRIPT = PROJECT_ROOT / "scripts" / "problem_likelihood.py"
ADJACENT_FIELDS_SCRIPT = PROJECT_ROOT / "scripts" / "adjacent_fields.py"
LABEL = "Scenario estimate, not validated."


class RunError(Exception):
    """A problem in a run file that the user can fix."""


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def project_path(p: str) -> Path:
    path = Path(p)
    return path if path.is_absolute() else PROJECT_ROOT / path


def rel(path: Path) -> str:
    """Path relative to the project folder when possible, for readable output."""
    try:
        return path.resolve().relative_to(PROJECT_ROOT).as_posix()
    except ValueError:
        return str(path)


def find_run_file(name: str) -> Path:
    candidates = [Path(name), RUNS_DIR / name, RUNS_DIR / f"{name}.json"]
    for c in candidates:
        if c.is_file():
            return c.resolve()
    raise RunError(f"No run called '{name}'. Run 'python run.py' to list them.")


def list_runs() -> int:
    files = sorted(RUNS_DIR.glob("*.json"))
    if not files:
        print("No run files in runs/.")
        return 0
    print("Runs you can start with: python run.py <name>\n")
    for f in files:
        try:
            label = json.loads(f.read_text(encoding="utf-8")).get("label", "")
        except json.JSONDecodeError as exc:
            label = f"(cannot read: {exc})"
        print(f"  {f.stem:<28} {label}")
    return 0


# --- overrides -------------------------------------------------------------

def _step(node: Any, key: str, path: str) -> Any:
    """One step down a dotted path. In a list, match the item whose id is `key`."""
    if isinstance(node, dict):
        if key not in node:
            raise RunError(f"Override '{path}': '{key}' not found. Known keys: {', '.join(map(str, node))}")
        return node[key]
    if isinstance(node, list):
        for item in node:
            if isinstance(item, dict) and key in (item.get("config_id"), item.get("id")):
                return item
        ids = [str(i.get("config_id") or i.get("id")) for i in node if isinstance(i, dict)]
        raise RunError(f"Override '{path}': no item '{key}'. Known ids: {', '.join(ids)}")
    raise RunError(f"Override '{path}': cannot go into '{key}' (it is a plain value).")


def apply_overrides(data: Any, overrides: dict[str, Any]) -> list[str]:
    """Set each dotted path in `overrides` on `data`. Returns notes for the summary."""
    notes = []
    for path, value in (overrides or {}).items():
        if path.startswith("_"):
            continue  # comments
        parts = path.split(".")
        node = data
        for key in parts[:-1]:
            node = _step(node, key, path)
        last = parts[-1]
        if isinstance(node, dict):
            if last not in node:
                notes.append(f"new key added: {path}")
            node[last] = value
        elif isinstance(node, list):
            raise RunError(f"Override '{path}': ends on a list item; name a field inside it.")
        else:
            raise RunError(f"Override '{path}': parent is a plain value.")
        notes.append(f"{path} = {json.dumps(value)}")
    return notes


# --- simulation ------------------------------------------------------------

def run_simulation(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    scenario_path = project_path(spec["scenario"])
    if not scenario_path.is_file():
        raise RunError(f"Simulation scenario not found: {spec['scenario']}")
    days = int(spec.get("days", 28))
    scenario = json.loads(scenario_path.read_text(encoding="utf-8"))
    notes = apply_overrides(scenario, spec.get("overrides", {}))

    crop_cycle = load_module(CROP_CYCLE_SCRIPT, "simulate_crop_cycle")
    with tempfile.TemporaryDirectory() as tmp:
        working = Path(tmp) / scenario_path.name
        working.write_text(json.dumps(scenario, indent=2), encoding="utf-8")
        result = crop_cycle.run_cycle(working, days)
    result["scenario_source"] = rel(scenario_path)
    result["overrides_applied"] = notes

    (out_dir / "simulation_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    daily = result["daily"]
    if daily:
        with open(out_dir / "simulation_daily.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(daily[0]))
            writer.writeheader()
            writer.writerows(daily)

    s, last = result["summary"], (daily[-1] if daily else {})
    lines = [
        f"SIMULATION  {result['scenario_id']}  ({days} days)  [{LABEL}]",
        f"  scenario file:            {result['scenario_source']}",
        f"  harvest events:           {s['harvest_event_count']}",
        f"  harvested mass (kg):      {s['total_harvested_mass_kg']}  (cut mass, not saleable mass)",
        f"  mean plant growth score:  {s['mean_plant_growth_score']}   (min {s['min_plant_growth_score']})",
        f"  final water:  TAN {last.get('tan_mg_L')} mg/L | NH3 {last.get('unionized_nh3_mg_L')} mg/L"
        f" | nitrate {last.get('nitrate_mg_L')} mg/L | pH {last.get('pH')}",
        "  (water values are model context, not a fish-safety check)",
    ]
    if notes:
        lines.append("  changes from the base scenario: " + "; ".join(notes))
    return result, lines


# --- unit economics --------------------------------------------------------

def run_unit_economics(spec: dict, area_m2: float | None, out_dir: Path) -> tuple[dict | None, list[str]]:
    if not COMPARE_SCRIPT.is_file():
        return None, [
            "UNIT ECONOMICS  skipped: scripts/compare_unit_configurations.py is not in this copy yet.",
            "  It arrives with the unit-economics pull request (#10). Merge it, then 'git pull'.",
        ]
    inputs_path = project_path(spec.get("inputs", "data/scenarios/unit_configuration_candidates_v0.json"))
    if not inputs_path.is_file():
        raise RunError(f"Unit-economics inputs not found: {rel(inputs_path)}")
    data = json.loads(inputs_path.read_text(encoding="utf-8"))
    notes = apply_overrides(data, spec.get("overrides", {}))

    wanted_configs = spec.get("configs") or [c["config_id"] for c in data["configurations"]]
    known = {c["config_id"] for c in data["configurations"]}
    unknown = [c for c in wanted_configs if c not in known]
    if unknown:
        raise RunError(f"Unknown config(s): {', '.join(unknown)}. Known: {', '.join(sorted(known))}")
    wanted_locations = spec.get("locations") or list(data["locations"])
    unknown = [loc for loc in wanted_locations if loc not in data["locations"]]
    if unknown:
        raise RunError(f"Unknown location(s): {', '.join(unknown)}. Known: {', '.join(data['locations'])}")

    data["configurations"] = [c for c in data["configurations"] if c["config_id"] in wanted_configs]
    for c in data["configurations"]:
        allowed = c.get("locations")
        c["locations"] = [loc for loc in wanted_locations if allowed is None or loc in allowed]

    compare = load_module(COMPARE_SCRIPT, "compare_unit_configurations")
    with tempfile.TemporaryDirectory() as tmp:
        tmp_inputs = Path(tmp) / "inputs.json"
        tmp_inputs.write_text(json.dumps(data), encoding="utf-8")
        output = compare.build(tmp_inputs)
    output["inputs_file"] = rel(inputs_path)
    output["overrides_applied"] = notes
    output["farm_area_m2"] = area_m2
    (out_dir / "unit_economics_result.json").write_text(json.dumps(output, indent=2), encoding="utf-8")

    rows = []
    for r in output["results"]:
        for case in compare.CASES:
            c = r["cases"].get(case)
            row = {
                "estimate_status": "scenario_estimate",
                "config_id": r["config_id"],
                "location": r["location"],
                "currency": r["currency_code"],
                "case": case,
                "missing_inputs": ";".join(r["missing_inputs"]),
                "verdict": r.get("verdict", "gap"),
            }
            if c:
                row.update({
                    "revenue_per_m2_yr": c["revenue_per_m2_yr"],
                    "labour_cost_per_m2_yr": c["labour_cost_per_m2_yr"],
                    "electricity_cost_per_m2_yr": c["electricity_cost_per_m2_yr"],
                    "headroom_per_m2_yr": c["headroom_per_m2_yr"],
                    "headroom_for_farm_area_yr": round(c["headroom_per_m2_yr"] * area_m2, 0) if area_m2 else "",
                    "labour_h_per_harvested_unit": c["labour_h_per_harvested_unit"],
                    "breakeven_labour_h_per_harvested_unit": c["breakeven_labour_h_per_harvested_unit"],
                })
            rows.append(row)
            if not c:
                break
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with open(out_dir / "unit_economics.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        f"UNIT ECONOMICS  [{LABEL} Labour + electricity only; not total cost, profit or viability.]",
        f"  inputs file: {output['inputs_file']}",
        "  Headroom = revenue minus labour and electricity, per m2 per year (low / mid / high case).",
        "  It still has to pay for heating, building cost, consumables and any unpaid owner time.",
        "",
    ]
    head = f"  {'config':<42} {'location':<16} {'headroom per m2/yr (low / mid / high)':<40} {'verdict'}"
    if area_m2:
        head += f"   | for {area_m2:g} m2 (mid)"
    lines += [head, "  " + "-" * (len(head) - 2)]
    for r in output["results"]:
        if r["missing_inputs"]:
            lines.append(f"  {r['config_id']:<42} {r['location']:<16} missing: {', '.join(r['missing_inputs'])}")
            continue
        c = r["cases"]
        vals = " / ".join(f"{c[k]['headroom_per_m2_yr']:,.0f}" for k in compare.CASES)
        line = f"  {r['config_id']:<42} {r['location']:<16} {r['currency_code'] + ' ' + vals:<40} {r['verdict']}"
        if area_m2:
            line += f"   | {r['currency_code']} {c['mid']['headroom_per_m2_yr'] * area_m2:,.0f}"
        lines.append(line)
    if notes:
        lines += ["", "  changes from the inputs file: " + "; ".join(notes)]
    return output, lines


# --- configurator ------------------------------------------------------------

def run_configurator(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Assemble a system from catalog parts and report cost per kg (scripts/configure_system.py)."""
    build = spec.get("build")
    if not isinstance(build, dict):
        raise RunError("The 'configurator' block needs a 'build' object (see runs/configure_basil_dwc_nl.json).")
    build = copy.deepcopy(build)
    if spec.get("build_overrides"):
        apply_overrides(build, spec["build_overrides"])
    configurator = load_module(CONFIGURATOR_SCRIPT, "configure_system")
    try:
        result = configurator.build_result(build)
    except configurator.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "configurator_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    rows = []
    for case, c in result["cases"].items():
        for b in c["breakdown"]:
            rows.append({"estimate_status": "scenario_estimate", "case": case, "currency": result["currency_code"], **b})
    if rows:
        with open(out_dir / "configurator_cost_breakdown.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    return result, configurator.summary_lines(result)


def run_swaps(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Compare swaps (architecture, heating, parts) against a base build (scripts/compare_swaps.py)."""
    swaps = load_module(SWAPS_SCRIPT, "compare_swaps")
    try:
        result = swaps.compare_swaps(spec)
    except swaps.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "swaps_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    rows = []
    for row in result["swaps"]:
        if row["status"] != "ran":
            continue
        flat = {"estimate_status": "scenario_estimate", "currency": result["currency_code"], "swap_id": row["swap_id"],
                "kind": row["kind"], "like_for_like": row["like_for_like"], "new_gaps": len(row["new_gaps"])}
        for key, m in row["mid"].items():
            flat[f"{key}_base"], flat[f"{key}_swap"], flat[f"{key}_change"] = m["base"], m["swap"], m["change"]
        rows.append(flat)
    if rows:
        with open(out_dir / "swaps_comparison.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    return result, swaps.summary_lines(result)


def run_sensitivity(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Rank which inputs move cost per kg (scripts/cost_sensitivity.py)."""
    sens = load_module(SENSITIVITY_SCRIPT, "cost_sensitivity")
    try:
        if spec.get("build_file"):
            build = sens.load_build(json.loads(project_path(spec["build_file"]).read_text(encoding="utf-8")))
        else:
            build = sens.load_build({"sensitivity": spec})
        result = sens.run_sensitivity(build, top=int(spec.get("top", 10)))
    except sens.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "sensitivity_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    fields = ["rank", "input_id", "label", "group", "low", "high", "cost_per_kg_at_low", "cost_per_kg_at_high",
              "swing_per_kg", "swing_share_of_mid", "change_share_per_10pct", "flags", "source_tier", "confidence"]
    with open(out_dir / "sensitivity_ranking.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["estimate_status", "currency"] + fields, extrasaction="ignore")
        writer.writeheader()
        for row in result["ranked"] + result["hidden_uncertainty"]:
            writer.writerow({"estimate_status": "scenario_estimate", "currency": result["currency_code"],
                             **row, "flags": ";".join(row["flags"])})
    return result, sens.summary_lines(result)


def run_lighting(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Grow lights: when to switch on and how much supplement (scripts/lighting_sweep.py)."""
    sweep = load_module(LIGHTING_SCRIPT, "lighting_sweep")
    try:
        block = dict(spec)
        if block.get("build_file"):
            run_spec = json.loads(project_path(block["build_file"]).read_text(encoding="utf-8"))
            block["build"] = run_spec["configurator"]["build"]
        result = sweep.sweep(block)
    except sweep.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "lighting_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    fields = ["lamp_heat_credit", "fraction_of_plateau", "target_dli", "plant_kg_yr_mid", "lamp_fixtures",
              "lamp_kwh_yr_mid", "cost_per_kg_low", "cost_per_kg_mid", "cost_per_kg_high", "marginal_cost_per_extra_kg"]
    with open(out_dir / "lighting_ladder.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["estimate_status", "currency"] + fields, extrasaction="ignore")
        writer.writeheader()
        for credit, rows in result["ladder"].items():
            for row in rows:
                c = row["cost_per_kg_plant"]
                writer.writerow({"estimate_status": "scenario_estimate", "currency": result["currency_code"],
                                 "lamp_heat_credit": credit, **row, "cost_per_kg_low": c["low_cost"],
                                 "cost_per_kg_mid": c["mid"], "cost_per_kg_high": c["high_cost"]})
    return result, sweep.summary_lines(result)


def run_levers(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Rank cost-cutting levers and stack them (scripts/cost_levers.py)."""
    levers = load_module(LEVERS_SCRIPT, "cost_levers")
    try:
        result = levers.run_levers(spec)
    except levers.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "levers_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    fields = ["rank", "lever_id", "group", "label", "change_low_cost", "change_mid", "change_high_cost",
              "confidence", "source_tier", "new_gaps"]
    with open(out_dir / "levers_ranking.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["estimate_status", "currency"] + fields, extrasaction="ignore")
        writer.writeheader()
        for row in result["levers"]:
            a = row.get("alone") or {}
            writer.writerow({"estimate_status": "scenario_estimate", "currency": result["currency_code"], **row,
                             "change_low_cost": a.get("change_low_cost"), "change_mid": a.get("change_mid"),
                             "change_high_cost": a.get("change_high_cost"), "new_gaps": ";".join(a.get("new_gaps", []))})
    return result, levers.summary_lines(result)


def run_fish_loop(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Aquaponic build against the same unit without fish (scripts/fish_loop_check.py)."""
    fl = load_module(FISH_LOOP_SCRIPT, "fish_loop_check")
    try:
        result = fl.run_fish_loop(spec)
    except fl.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "fish_loop_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    with open(out_dir / "fish_loop_break_even.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["estimate_status", "currency", "tax_view", "case", "plant_price",
                                               "break_even_fish_price"])
        writer.writeheader()
        for view, v in result["views"].items():
            for case, row in v["cases"].items():
                for key, val in row["break_even_fish_price"].items():
                    writer.writerow({"estimate_status": "scenario_estimate", "currency": result["currency_code"],
                                     "tax_view": view, "case": case, "plant_price": key, "break_even_fish_price": val})
    return result, fl.summary_lines(result)


def run_decoupled(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Coupled, decoupled and no-fish units side by side (scripts/decoupled_loop_check.py)."""
    dl = load_module(DECOUPLED_SCRIPT, "decoupled_loop_check")
    try:
        result = dl.run_decoupled(spec)
    except dl.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "decoupled_loop_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result, dl.summary_lines(result)


def run_decoupled_daily(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """The same unit run day by day as coupled and decoupled (scripts/decoupled_daily_check.py)."""
    dd = load_module(DECOUPLED_DAILY_SCRIPT, "decoupled_daily_check")
    result = dd.run_check(spec)
    (out_dir / "decoupled_daily_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result, dd.summary_lines(result)


def run_break_even(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Cost against price per crop, unit type and test market (scripts/break_even_view.py)."""
    be = load_module(BREAK_EVEN_SCRIPT, "break_even_view")
    try:
        result = be.run_view(spec)
    except be.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "break_even_result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, be.summary_lines(result)


def run_grid(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Every site x structure x crop x fish x unit type (scripts/configurator_grid.py), for the farm game."""
    cg = load_module(GRID_SCRIPT, "configurator_grid")
    try:
        result = cg.run_grid(spec)
    except cg.bev.ConfigError as exc:
        raise RunError(str(exc))
    (out_dir / "configurator_grid.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    counts: dict[str, int] = {}
    for row in result["rows"]:
        counts[row["score_label"]] = counts.get(row["score_label"], 0) + 1
    return result, [f"CONFIGURATOR GRID  {len(result['rows'])} combinations"] + [f"  {k}: {v}" for k, v in counts.items()]


def run_n_balance(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Nitrogen balance over a year, 1 % feed against the feeding plan (scripts/nitrogen_balance_year.py)."""
    nby = load_module(N_BALANCE_SCRIPT, "nitrogen_balance_year")
    result = nby.run_spec({"nitrogen_balance_year": spec})
    (out_dir / "nitrogen_balance_year.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, nby.summary_lines(result)


def run_planting_schedule(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Planting cycles matched to the fish tanks (scripts/planting_schedule.py)."""
    pls = load_module(PLANTING_SCRIPT, "planting_schedule_run")
    result = pls.run_spec({"planting_schedule": spec})
    (out_dir / "planting_schedule.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, pls.summary_lines(result)


def run_raft_bed(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Raft beds: troughs, rafts, holes, lift, spares and cleaning (scripts/raft_bed.py)."""
    rbs = load_module(RAFT_BED_SCRIPT, "raft_bed_run")
    result = rbs.run_spec({"raft_bed": spec})
    (out_dir / "raft_bed.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, rbs.summary_lines(result)


def run_power_cut(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Fish survival time in a power cut and the backup air supply (src/power_cut.py)."""
    if str(POWER_CUT_MODULE.parent) not in sys.path:
        sys.path.insert(0, str(POWER_CUT_MODULE.parent))  # power_cut imports other src modules
    pc = load_module(POWER_CUT_MODULE, "power_cut_run")
    result = pc.run_spec({"power_cut": spec})
    (out_dir / "power_cut.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, pc.summary_lines(result)


def run_labour_hours(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Work hours per farm task, not costed (scripts/labour_hours.py)."""
    lhs = load_module(LABOUR_HOURS_SCRIPT, "labour_hours_run")
    result = lhs.run_spec({"labour_hours": spec})
    (out_dir / "labour_hours.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, lhs.summary_lines(result)


def run_harvest_rhythm(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Fish harvest rhythm: purge days, empty days and sequential rearing (scripts/harvest_rhythm.py)."""
    hrs = load_module(HARVEST_RHYTHM_SCRIPT, "harvest_rhythm_run")
    result = hrs.run_spec({"harvest_rhythm": spec})
    (out_dir / "harvest_rhythm.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, hrs.summary_lines(result)


def run_problem_likelihood(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """How likely each problem card is: survey shares and model counts (scripts/problem_likelihood.py)."""
    pls = load_module(PROBLEM_LIKELIHOOD_SCRIPT, "problem_likelihood_run")
    result = pls.run_spec({"problem_likelihood": spec})
    (out_dir / "problem_likelihood.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, pls.summary_lines(result)


def run_biofilter_startup(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Biofilter start-up weeks for each start method (scripts/biofilter_startup.py)."""
    bss = load_module(BIOFILTER_STARTUP_SCRIPT, "biofilter_startup_run")
    result = bss.run_spec({"biofilter_startup": spec})
    (out_dir / "biofilter_startup.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, bss.summary_lines(result)


def run_adjacent_fields(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Adjacent-field levers in cost per kg of plant (scripts/adjacent_fields.py)."""
    afs = load_module(ADJACENT_FIELDS_SCRIPT, "adjacent_fields_run")
    result = afs.run({"adjacent_fields": spec})
    (out_dir / "adjacent_fields.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, afs.summary_lines(result)


def run_cycle_timeline(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Full-cycle timeline with sequencing, day 0 to full rhythm (scripts/cycle_timeline.py)."""
    cts = load_module(CYCLE_TIMELINE_SCRIPT, "cycle_timeline_run")
    result = cts.run_spec({"cycle_timeline": spec})
    (out_dir / "cycle_timeline.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result, cts.summary_lines(result)


def run_sensitivity_year(spec: dict, out_dir: Path) -> tuple[dict, list[str]]:
    """Rank open values by swing in cost per kg and fish cycles per year (scripts/sensitivity_year.py)."""
    sy = load_module(SENS_YEAR_SCRIPT, "sensitivity_year")
    result = sy.run_spec({"sensitivity_year": spec})
    (out_dir / "sensitivity_year.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    with open(out_dir / "sensitivity_year_top.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["estimate_status", "metric", "rank", "input_id", "label", "set", "swing",
                                               "low", "high", "case", "flags", "source_tier", "confidence"])
        writer.writeheader()
        for metric, rows in result["overall"].items():
            for row in rows:
                writer.writerow({"estimate_status": "scenario_estimate", "metric": metric,
                                 **{k: row.get(k) for k in ("rank", "input_id", "label", "set", "swing", "low", "high",
                                                            "case", "source_tier", "confidence")},
                                 "flags": ";".join(row["flags"])})
    return result, sy.summary_lines(result)


# --- main ------------------------------------------------------------------

def run(run_file: Path) -> int:
    try:
        spec = json.loads(run_file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise RunError(f"{run_file.name} is not valid JSON (line {exc.lineno}, column {exc.colno}): {exc.msg}")
    name = run_file.stem
    out_dir = OUT_ROOT / name
    out_dir.mkdir(parents=True, exist_ok=True)
    area = spec.get("farm_area_m2")
    area = float(area) if area else None

    lines = [f"RUN  {name}: {spec.get('label', '')}", f"estimate_status: scenario_estimate ({LABEL})", ""]
    if spec.get("simulation") is not None:
        _, sim_lines = run_simulation(spec["simulation"], out_dir)
        lines += sim_lines + [""]
    if spec.get("unit_economics") is not None:
        _, ue_lines = run_unit_economics(spec["unit_economics"], area, out_dir)
        lines += ue_lines + [""]
    if spec.get("configurator") is not None:
        _, cf_lines = run_configurator(spec["configurator"], out_dir)
        lines += cf_lines + [""]
    if spec.get("swaps") is not None:
        _, sw_lines = run_swaps(spec["swaps"], out_dir)
        lines += sw_lines + [""]
    if spec.get("sensitivity") is not None:
        _, se_lines = run_sensitivity(spec["sensitivity"], out_dir)
        lines += se_lines + [""]
    if spec.get("lighting_sweep") is not None:
        _, li_lines = run_lighting(spec["lighting_sweep"], out_dir)
        lines += li_lines + [""]
    if spec.get("levers_run") is not None:
        _, lv_lines = run_levers(spec["levers_run"], out_dir)
        lines += lv_lines + [""]
    if spec.get("fish_loop_check") is not None:
        _, fl_lines = run_fish_loop(spec["fish_loop_check"], out_dir)
        lines += fl_lines + [""]
    if spec.get("decoupled_loop_check") is not None:
        _, dl_lines = run_decoupled(spec["decoupled_loop_check"], out_dir)
        lines += dl_lines + [""]
    if spec.get("decoupled_daily_check") is not None:
        _, dd_lines = run_decoupled_daily(spec["decoupled_daily_check"], out_dir)
        lines += dd_lines + [""]
    if spec.get("break_even_view") is not None:
        _, be_lines = run_break_even(spec["break_even_view"], out_dir)
        lines += be_lines + [""]
    if spec.get("configurator_grid") is not None:
        _, cg_lines = run_grid(spec["configurator_grid"], out_dir)
        lines += cg_lines + [""]
    if spec.get("nitrogen_balance_year") is not None:
        _, nb_lines = run_n_balance(spec["nitrogen_balance_year"], out_dir)
        lines += nb_lines + [""]
    if spec.get("sensitivity_year") is not None:
        _, sy_lines = run_sensitivity_year(spec["sensitivity_year"], out_dir)
        lines += sy_lines + [""]
    if spec.get("planting_schedule") is not None:
        _, ps_lines = run_planting_schedule(spec["planting_schedule"], out_dir)
        lines += ps_lines + [""]
    if spec.get("raft_bed") is not None:
        _, rb_lines = run_raft_bed(spec["raft_bed"], out_dir)
        lines += rb_lines + [""]
    if spec.get("power_cut") is not None:
        _, pc_lines = run_power_cut(spec["power_cut"], out_dir)
        lines += pc_lines + [""]
    if spec.get("labour_hours") is not None:
        _, lh_lines = run_labour_hours(spec["labour_hours"], out_dir)
        lines += lh_lines + [""]
    if spec.get("biofilter_startup") is not None:
        _, bs_lines = run_biofilter_startup(spec["biofilter_startup"], out_dir)
        lines += bs_lines + [""]
    if spec.get("cycle_timeline") is not None:
        _, ct_lines = run_cycle_timeline(spec["cycle_timeline"], out_dir)
        lines += ct_lines + [""]
    if spec.get("harvest_rhythm") is not None:
        _, hr_lines = run_harvest_rhythm(spec["harvest_rhythm"], out_dir)
        lines += hr_lines + [""]
    if spec.get("problem_likelihood") is not None:
        _, pl_lines = run_problem_likelihood(spec["problem_likelihood"], out_dir)
        lines += pl_lines + [""]
    if spec.get("adjacent_fields") is not None:
        _, af_lines = run_adjacent_fields(spec["adjacent_fields"], out_dir)
        lines += af_lines + [""]
    if all(spec.get(k) is None for k in ("simulation", "unit_economics", "configurator", "swaps", "sensitivity",
                                         "lighting_sweep", "levers_run", "fish_loop_check", "decoupled_loop_check",
                                         "decoupled_daily_check", "break_even_view", "configurator_grid",
                                         "nitrogen_balance_year", "sensitivity_year", "planting_schedule", "raft_bed",
                                         "power_cut", "labour_hours", "biofilter_startup", "cycle_timeline",
                                         "harvest_rhythm", "problem_likelihood", "adjacent_fields")):
        raise RunError("The run file needs a 'simulation', 'unit_economics', 'configurator', 'swaps', 'sensitivity', "
                       "'lighting_sweep', 'levers_run', 'fish_loop_check', 'decoupled_loop_check', "
                       "'decoupled_daily_check', 'break_even_view', 'configurator_grid', 'nitrogen_balance_year', "
                       "'sensitivity_year', 'planting_schedule', 'raft_bed', 'power_cut', 'labour_hours', 'biofilter_startup', 'cycle_timeline', 'harvest_rhythm', 'problem_likelihood' or 'adjacent_fields' block.")

    lines.append(f"Files written to {rel(out_dir)}/")
    text = "\n".join(lines)
    (out_dir / "summary.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("name", nargs="?", help="run name in runs/ (leave out to list them)")
    args = parser.parse_args(argv)
    try:
        if not args.name or args.name == "list":
            return list_runs()
        return run(find_run_file(args.name))
    except RunError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
