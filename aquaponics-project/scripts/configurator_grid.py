"""Configurator grid: run the break-even view over every site x structure x crop x fish x unit type.

The farm game's build card and a later all-combination sweep read this grid. Each row is one
combination; the page looks rows up and does no model maths. All numbers come from
scripts/break_even_view.py (and through it scripts/configure_system.py), unchanged. A structure
option is a build_patch on every build of its market.

Scenario estimate, not validated. Counted cost leaves out transport, own labour, land, packaging
and logistics. Missing prices stay gaps with their reason.

Usage:
    python scripts/configurator_grid.py [runs/configurator_grid.json] [--out grid.json]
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
DEFAULT_RUN = "runs/configurator_grid.json"

_spec = importlib.util.spec_from_file_location("break_even_view", SCRIPT_DIR / "break_even_view.py")
bev = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("break_even_view", bev)
_spec.loader.exec_module(bev)


def price_text(p: dict | None) -> dict | None:
    if not p:
        return None
    if "gap" in p:
        return {"gap": p["gap"]}
    return {"low": p.get("low"), "high": p.get("high"), "per": p.get("per"), "channel": p.get("channel"),
            "confidence": p.get("confidence")}


def flat_row(site: str, structure: dict, crop: dict, unit: dict) -> dict[str, Any]:
    mid = unit["cases"]["mid"]
    return {
        "key": "|".join((site, structure["structure_id"], crop["crop"], crop["fish"], unit["unit"])),
        "site": site, "structure": structure["structure_id"], "crop": crop["crop"], "fish": crop["fish"],
        "unit": unit["unit"], "currency_code": crop["currency_code"],
        "score": unit["score"], "score_label": unit["score_label"],
        "margin_per_kg_plant_worst_mid_best": unit["margin_per_kg_plant_worst_mid_best"],
        "upside": unit["upside"],
        "cost_per_kg_plant": {c: unit["cases"][c]["cost_per_kg_plant"] for c in bev.CASES},
        "cost_per_kg_plant_incl_vat_mid": mid["cost_per_kg_plant_incl_vat"],
        "cost_per_kg_plant_excl_vat_mid": mid["cost_per_kg_plant_excl_vat"],
        "water_l_per_kg_plant_mid": mid["water_l_per_kg_plant"],
        "plant_kg_yr_mid": mid["plant_kg_yr"], "fish_kg_yr_mid": mid["fish_kg_yr"],
        "break_even_fish_price_mid": mid["break_even_fish_price"],
        "plant_price": price_text(crop["plant_price"]),
        "fish_price": price_text(crop["fish_price"]) if unit["unit"] != "no_fish" else None,
        "gaps_mid": unit["gaps_mid"],
    }


def run_grid(spec: dict) -> dict[str, Any]:
    be_run = json.loads((PROJECT_ROOT / spec["break_even_run"]).read_text(encoding="utf-8"))
    be_spec = be_run.get("break_even_view", be_run)
    rows, sites = [], []
    for site, market in (be_spec.get("markets") or {}).items():
        if spec.get("sites") and site not in spec["sites"]:
            continue
        options = (spec.get("structures") or {}).get(site) or [{"structure_id": "build", "label": "As in the build",
                                                                "build_patch": {}}]
        sites.append({"site": site, "label": market.get("label", site),
                      "structures": [{k: o[k] for k in ("structure_id", "label")} for o in options]})
        for option in options:
            m = copy.deepcopy(market)
            m["build_patch"] = option.get("build_patch") or {}
            view = bev.run_view({**be_spec, "markets": {site: m}})
            for crop in view["markets"][0]["crops"]:
                for unit in crop["units"]:
                    rows.append(flat_row(site, option, crop, unit))
    return {
        "estimate_status": "scenario_estimate",
        "label": f"{bev.LABEL} {bev.SCOPE}",
        "generated_by": "scripts/configurator_grid.py",
        "score_rule": view["score_rule"] if rows else None,
        "scores": bev.SCORES,
        "sites": sites,
        "rows": rows,
        "not_included": bev.SCOPE,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_file", nargs="?", default=DEFAULT_RUN)
    parser.add_argument("--out", help="write the grid JSON here")
    args = parser.parse_args(argv)
    run = json.loads((PROJECT_ROOT / args.run_file).read_text(encoding="utf-8"))
    grid = run_grid(run.get("configurator_grid", run))
    if args.out:
        Path(args.out).write_text(json.dumps(grid, ensure_ascii=False), encoding="utf-8")
    counts: dict[str, int] = {}
    for row in grid["rows"]:
        counts[row["score"]] = counts.get(row["score"], 0) + 1
    print(json.dumps({"rows": len(grid["rows"]), "scores": counts, "saved_to": args.out}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
