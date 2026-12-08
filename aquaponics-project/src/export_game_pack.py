#!/usr/bin/env python3
"""Export the farm game pack: the engine source, the data it reads, the game content and the build-card grid.

The farm game page (dashboard/farm_game.html) loads one JSON file. It writes the engine files
into Pyodide (Python in the browser) and runs src/game_step.py there, so each day is the real
daily engine. The page does no model maths. The pack holds:

    files      {repo-relative path: text} for the engine modules (every src module that
               game_step imports) and the data folders the engine reads
    config     data/game/farm_game_v0.json
    grid       scripts/configurator_grid.py over runs/configurator_grid.json: cost per kg, water,
               margin and break-even score per site, structure, crop, fish and unit type

Usage (from the aquaponics-project folder):
    python src/export_game_pack.py [--grid runs/configurator_grid.json | --grid none] [--out <path.json>]

Default output: data/simulation/results/local_runs/game/game_pack.json (not tracked).
Scenario estimate, not validated.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import game_step

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = PROJECT_ROOT / "data" / "simulation" / "results" / "local_runs" / "game" / "game_pack.json"
DEFAULT_GRID = "runs/configurator_grid.json"
PACK_VERSION = "farm_game_pack_v0"
DATA_PATHS = (
    "data/simulation/models",
    "data/simulation/species",
    "data/simulation/parameter_library.json",
    "data/knowledge/models",
    "data/catalog/components_v0.json",
    "data/catalog/species_sizing_v0.json",
    "data/catalog/candidates_batch_002_v0.jsonl",  # backup parts for the power cut (src/power_cut.py)
    "data/game",
)


def engine_modules() -> list[Path]:
    """Every module under src/ that game_step has imported (directly or through other modules)."""
    src = (PROJECT_ROOT / "src").resolve()
    return sorted({Path(m.__file__).resolve() for m in list(sys.modules.values())
                   if getattr(m, "__file__", None) and m.__name__ != "__main__"
                   and Path(m.__file__).resolve().parent == src})


def data_files(config: dict) -> list[Path]:
    out: set[Path] = set()
    for rel in DATA_PATHS:
        p = PROJECT_ROOT / rel
        out.update(p.rglob("*.json") if p.is_dir() else [p])
    out.update(PROJECT_ROOT / s["scenario"] for s in config["starts"])
    return sorted(out)


def build_pack(grid_file: str | None) -> dict[str, Any]:
    config = game_step.load_config()
    files = {str(p.relative_to(PROJECT_ROOT)).replace("\\", "/"): p.read_text(encoding="utf-8")
             for p in [*engine_modules(), *data_files(config)]}
    grid = None
    if grid_file:
        spec = importlib.util.spec_from_file_location("configurator_grid", PROJECT_ROOT / "scripts" / "configurator_grid.py")
        cg = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cg)
        run = json.loads((PROJECT_ROOT / grid_file).read_text(encoding="utf-8"))
        grid = {"run_file": grid_file, **cg.run_grid(run.get("configurator_grid", run))}
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=PROJECT_ROOT, capture_output=True,
                            text=True).stdout.strip()
    return {
        "pack_version": PACK_VERSION,
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commit": commit or None,
        "estimate_status": "scenario_estimate",
        "label": "Scenario estimate, not validated.",
        "entry_module": "src/game_step.py",
        "files": files,
        "config": config,
        "grid": grid,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--grid", default=DEFAULT_GRID, help=f"grid run file (default {DEFAULT_GRID}; 'none' leaves it out)")
    parser.add_argument("--out", help=f"output path (default {DEFAULT_OUT.relative_to(PROJECT_ROOT)})")
    args = parser.parse_args()
    pack = build_pack(None if args.grid.lower() == "none" else args.grid)
    out = Path(args.out) if args.out else DEFAULT_OUT
    if not out.is_absolute():
        out = PROJECT_ROOT / out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(pack, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"saved_to": str(out), "files": len(pack["files"]),
                      "bytes": out.stat().st_size, "grid_rows": len((pack["grid"] or {}).get("rows", []))}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
