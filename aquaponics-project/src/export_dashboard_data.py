#!/usr/bin/env python3
"""Export the data for the farm snapshot dashboard: per-day snapshots plus what changed since a save point.

The dashboard (dashboard/farm_snapshot_dashboard.html) reads one JSON file. This script writes it:

    scenarios   one farm day snapshot per simulated day (src/farm_day_snapshot.py), per scenario
    inventory   what the engine holds now: models, engine modules, truths, catalog components
    break_even  cost against price per crop, unit type and test market (scripts/break_even_view.py with
                runs/break_even_view.json): the "score" panel
    changes     the difference from an earlier git ref (normally the last save point): new or
                removed models, modules, truths and components, truths that changed status, and
                snapshot readings whose trust mark changed (for example placeholder -> modelled)

It adds no number of its own. Every snapshot value comes from the engine, unchanged. The
earlier ref is run in a temporary git worktree, with today's snapshot mapping, so both sides
use the same trust marks.

Usage (from the aquaponics-project folder):
    python src/export_dashboard_data.py --label save-point-015 --compare save-point-014
        [--scenario data/simulation/scenarios/basil_raft_crop_cycle.json:35 ...] [--out <path.json>]
        [--break-even runs/break_even_view.json | --break-even none]

Default output: data/simulation/results/local_runs/dashboard/farm_dashboard.json (not tracked).
Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

import farm_day_snapshot as fds

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROJECT_DIR = PROJECT_ROOT.name  # the folder name inside the git repo
DEFAULT_OUT = PROJECT_ROOT / "data" / "simulation" / "results" / "local_runs" / "dashboard" / "farm_dashboard.json"
DEFAULT_SCENARIOS = (
    "data/simulation/scenarios/basil_raft_crop_cycle.json:35",
    "data/simulation/scenarios/lettuce_raft_crop_cycle.json:35",
    "data/simulation/scenarios/basil_raft_decoupled_ph_swing.json:35",
)
DASHBOARD_VERSION = "farm_dashboard_v0"
MODEL_DIR = "data/knowledge/models"
FACT_DIR = "data/knowledge/atomic_facts"
FACT_SKIP = {"approved_facts_backup.json"}  # a copy of other files, not its own truths
COMPONENT_LIBRARY = "data/knowledge/components/component_library.json"
COMPONENT_VARIANTS = "data/knowledge/component_variants/component_variants.json"
MODULE_DIRS = ("src", "scripts")
DEFAULT_BREAK_EVEN = "runs/break_even_view.json"

Reader = Callable[[str], "str | None"]
Lister = Callable[[str], "list[str]"]


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=PROJECT_ROOT, check=True, capture_output=True, text=True).stdout


def disk_access() -> tuple[Reader, Lister]:
    def read(path: str) -> str | None:
        p = PROJECT_ROOT / path
        return p.read_text(encoding="utf-8") if p.is_file() else None

    def listing(folder: str) -> list[str]:
        d = PROJECT_ROOT / folder
        return sorted(f"{folder}/{p.name}" for p in d.iterdir() if p.is_file()) if d.is_dir() else []

    return read, listing


def ref_access(ref: str) -> tuple[Reader, Lister]:
    def read(path: str) -> str | None:
        try:
            return git("show", f"{ref}:{PROJECT_DIR}/{path}")
        except subprocess.CalledProcessError:
            return None

    def listing(folder: str) -> list[str]:
        out = git("ls-tree", "--full-tree", "--name-only", f"{ref}:{PROJECT_DIR}/{folder}")
        return sorted(f"{folder}/{name}" for name in out.split())

    return read, listing


def first_doc_line(source: str) -> str:
    try:
        doc = ast.get_docstring(ast.parse(source)) or ""
    except SyntaxError:
        doc = ""
    return doc.strip().splitlines()[0] if doc.strip() else ""


def build_inventory(read: Reader, listing: Lister) -> dict[str, Any]:
    """List what the engine holds: models, engine modules, truths and catalog components."""
    models: dict[str, Any] = {}
    for path in listing(MODEL_DIR):
        if path.endswith(".json"):
            for rec in json.loads(read(path) or "{}").get("records", []):
                if rec.get("model_id"):
                    models[rec["model_id"]] = {"name": rec.get("name"), "status": rec.get("status"), "file": path}

    modules: dict[str, Any] = {}
    for folder in MODULE_DIRS:
        for path in listing(folder):
            if path.endswith(".py"):
                modules[path] = {"summary": first_doc_line(read(path) or "")}

    truths: dict[str, Any] = {}
    for path in listing(FACT_DIR):
        if path.endswith(".json") and path.rsplit("/", 1)[-1] not in FACT_SKIP:
            data = json.loads(read(path) or "{}")
            for fact in data.get("facts", []) if isinstance(data, dict) else data:
                if isinstance(fact, dict) and fact.get("fact_id"):
                    truths[fact["fact_id"]] = {"status": fact.get("status"), "file": path,
                                               "statement": fact.get("statement")}

    components: dict[str, Any] = {}
    library = json.loads(read(COMPONENT_LIBRARY) or "{}")
    for group, items in library.items():
        if group.endswith("_components") and isinstance(items, list):
            for c in items:
                components[c["component_id"]] = {"name": c.get("name"), "kind": "component", "group": group}
    for v in json.loads(read(COMPONENT_VARIANTS) or "{}").get("variants", []):
        components[v["variant_id"]] = {"name": v.get("name"), "kind": "variant", "group": v.get("parent_component_id")}

    return {"models": models, "modules": modules, "truths": truths, "components": components}


def inventory_counts(inv: dict[str, Any]) -> dict[str, Any]:
    status_counts: dict[str, int] = {}
    for t in inv["truths"].values():
        status_counts[t["status"]] = status_counts.get(t["status"], 0) + 1
    return {"models": len(inv["models"]), "modules": len(inv["modules"]), "truths": len(inv["truths"]),
            "truths_by_status": status_counts, "components": len(inv["components"])}


def added_removed(old: dict[str, Any], new: dict[str, Any]) -> tuple[list[dict], list[dict]]:
    added = [{"id": k, **new[k]} for k in sorted(new) if k not in old]
    removed = [{"id": k, **old[k]} for k in sorted(old) if k not in new]
    return added, removed


def diff_inventory(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for kind in ("models", "modules", "components"):
        added, removed = added_removed(old[kind], new[kind])
        out[kind] = {"added": added, "removed": removed}
    added, removed = added_removed(old["truths"], new["truths"])
    status_changed = [
        {"id": k, "file": new["truths"][k]["file"], "from": old["truths"][k]["status"], "to": new["truths"][k]["status"]}
        for k in sorted(new["truths"]) if k in old["truths"] and old["truths"][k]["status"] != new["truths"][k]["status"]
    ]
    model_status = [
        {"id": k, "from": old["models"][k]["status"], "to": new["models"][k]["status"]}
        for k in sorted(new["models"]) if k in old["models"] and old["models"][k]["status"] != new["models"][k]["status"]
    ]
    out["truths"] = {"added": added, "removed": removed, "status_changed": status_changed}
    out["models"]["status_changed"] = model_status
    return out


def diff_snapshot(old: dict[str, Any] | None, new: dict[str, Any]) -> dict[str, Any]:
    """Compare the trust mark of each reading on the same day of two runs."""
    if old is None:
        return {"available": False, "reason": "the scenario did not run at the earlier ref", "status_changed": []}
    changed, added, removed = [], [], []
    for layer, readings in new["layers"].items():
        old_layer = old["layers"].get(layer, {})
        for name, r in readings.items():
            if name not in old_layer:
                added.append({"reading": f"{layer}.{name}", "status": r["status"]})
            elif old_layer[name]["status"] != r["status"]:
                changed.append({"reading": f"{layer}.{name}", "from": old_layer[name]["status"], "to": r["status"],
                                "basis": r["basis"]})
    for layer, readings in old["layers"].items():
        for name in readings:
            if name not in new["layers"].get(layer, {}):
                removed.append({"reading": f"{layer}.{name}"})
    return {"available": True, "day": new["day"], "status_changed": changed, "readings_added": added,
            "readings_removed": removed, "counts_before": old["trust_summary"]["counts"],
            "counts_after": new["trust_summary"]["counts"]}


def parse_scenario(spec: str) -> tuple[str, int]:
    path, _, days = spec.rpartition(":")
    if not path or not days.isdigit():
        raise ValueError(f"scenario must be <path>:<days>, got {spec!r}")
    return path, int(days)


def snapshots_at_ref(ref: str, scenarios: list[tuple[str, int]]) -> dict[str, list[dict[str, Any]] | None]:
    """Run each scenario in a temporary worktree at ref, with today's snapshot mapping."""
    repo_root = Path(git("rev-parse", "--show-toplevel").strip())
    results: dict[str, list[dict[str, Any]] | None] = {}
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp) / "tree"
        subprocess.run(["git", "worktree", "add", "--detach", "--quiet", str(tree), ref], cwd=repo_root,
                       check=True, capture_output=True)
        try:
            project = tree / PROJECT_DIR
            shutil.copyfile(Path(fds.__file__), project / "src" / "farm_day_snapshot.py")
            for path, days in scenarios:
                out = Path(tmp) / "old.jsonl"
                run = subprocess.run([sys.executable, "src/farm_day_snapshot.py", path, str(days), "--out", str(out)],
                                     cwd=project, capture_output=True, text=True)
                if run.returncode != 0 or not out.is_file():
                    results[path] = None
                    continue
                results[path] = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines() if line]
        finally:
            subprocess.run(["git", "worktree", "remove", "--force", str(tree)], cwd=repo_root, capture_output=True)
    return results


def ref_info(ref: str) -> dict[str, Any]:
    return {"ref": ref, "commit": git("rev-parse", "--short", f"{ref}^{{commit}}").strip(),
            "date": git("log", "-1", "--format=%cs", f"{ref}^{{commit}}").strip()}


def break_even(run_file: str) -> dict[str, Any]:
    """The break-even view (scripts/break_even_view.py) for the run file, unchanged."""
    spec = importlib.util.spec_from_file_location("break_even_view", PROJECT_ROOT / "scripts" / "break_even_view.py")
    bev = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bev)
    run = json.loads((PROJECT_ROOT / run_file).read_text(encoding="utf-8"))
    return {"run_file": run_file, **bev.run_view(run.get("break_even_view", run))}


def build_dashboard(label: str, compare: str | None, scenarios: list[tuple[str, int]],
                    break_even_file: str | None = None) -> dict[str, Any]:
    head = git("rev-parse", "--short", "HEAD").strip()
    inventory = build_inventory(*disk_access())
    runs = []
    for path, days in scenarios:
        snaps = fds.run_snapshots(PROJECT_ROOT / path, days)
        runs.append({"scenario_id": snaps[0]["scenario_id"] if snaps else None, "path": path, "days": days,
                     "snapshots": snaps})

    dashboard: dict[str, Any] = {
        "dashboard_version": DASHBOARD_VERSION,
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "estimate_status": "scenario_estimate",
        "label": fds.LABEL,
        "save_point": {"label": label, "commit": head},
        "layers": list(fds.LAYERS),
        "statuses": list(fds.STATUSES),
        "scenarios": runs,
        "inventory_counts": inventory_counts(inventory),
        "break_even": break_even(break_even_file) if break_even_file else None,
        "changes": None,
    }
    if compare:
        old_inv = build_inventory(*ref_access(compare))
        old_runs = snapshots_at_ref(compare, scenarios)
        dashboard["changes"] = {
            "compare_to": ref_info(compare),
            "inventory_counts_before": inventory_counts(old_inv),
            "inventory": diff_inventory(old_inv, inventory),
            "snapshots": [
                {"scenario_id": run["scenario_id"], "path": run["path"],
                 **diff_snapshot((old_runs.get(run["path"]) or [None])[-1], run["snapshots"][-1])}
                for run in runs if run["snapshots"]
            ],
        }
    return dashboard


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--label", help="name of this save point (default: the git describe of HEAD)")
    parser.add_argument("--compare", help="earlier git ref to compare with, normally the last save point tag")
    parser.add_argument("--scenario", action="append", help="<path>:<days>; repeat for more (default: basil, lettuce and decoupled basil, 35 days)")
    parser.add_argument("--break-even", default=DEFAULT_BREAK_EVEN,
                        help=f"break-even run file for the score panel (default {DEFAULT_BREAK_EVEN}; 'none' leaves it out)")
    parser.add_argument("--out", help=f"output path (default {DEFAULT_OUT.relative_to(PROJECT_ROOT)})")
    args = parser.parse_args()

    scenarios = [parse_scenario(s) for s in (args.scenario or DEFAULT_SCENARIOS)]
    label = args.label or git("describe", "--tags", "--always").strip()
    be_file = None if args.break_even.lower() == "none" else args.break_even
    dashboard = build_dashboard(label, args.compare, scenarios, be_file)

    out = Path(args.out) if args.out else DEFAULT_OUT
    if not out.is_absolute():
        out = PROJECT_ROOT / out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(dashboard, ensure_ascii=False), encoding="utf-8")
    changes = dashboard["changes"]
    summary = {"saved_to": str(out), "scenarios": [(r["scenario_id"], r["days"]) for r in dashboard["scenarios"]],
               "inventory_counts": dashboard["inventory_counts"]}
    if changes:
        summary["added"] = {k: len(v["added"]) for k, v in changes["inventory"].items()}
        summary["truth_status_changes"] = len(changes["inventory"]["truths"]["status_changed"])
        summary["snapshot_status_changes"] = {s["scenario_id"]: len(s["status_changed"]) for s in changes["snapshots"]}
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
