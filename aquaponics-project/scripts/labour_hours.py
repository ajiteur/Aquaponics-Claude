"""Work hours per farm task for each crop in the run file (hours only, not costed).

Runs src/labour_hours.py for every crop on the run file's bed area. Plants per week come from the planting schedule
(Approval Batch 045); fish batches per year from the fish harvest interval. Scenario estimate, not validated. Cost
per kg still leaves out own labour, transport, land and packaging until the logistics layer.

Usage:
    python scripts/labour_hours.py runs/labour_hours.json [--out result.json]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import labour_hours as lh  # noqa: E402


def run_spec(spec: dict) -> dict:
    cfg = spec["labour_hours"]
    model = lh.load_model()
    interval = cfg.get("fish_harvest_interval_days")
    batches = round(365.0 / interval, 2) if interval else None
    cases = []
    for crop in cfg["crops"]:
        unit = lh.unit_inputs(crop, cfg["area_m2"], fish_batches_per_yr=batches,
                              interval_days=cfg.get("planting_interval_days", 7))
        cases.append(lh.unit_hours(unit, model))
    return {"estimate_status": "scenario_estimate", "label": lh.LABEL, "model_id": model["model_id"],
            "costed": False, "scope_note": model["scope_note"], "area_m2": cfg["area_m2"],
            "fish_batches_per_yr": batches, "cases": cases}


def summary_lines(result: dict) -> list[str]:
    lines = [f"Work hours per task for {result['area_m2']} m2 ({result['label']}). Hours only, not costed.",
             f"Fish batches per year: {result['fish_batches_per_yr']}.", ""]
    for c in result["cases"]:
        h, m, y = c["hours_per_week"], c["minutes_per_day"], c["hours_per_year"]
        lines.append(f"{c['unit']['crop']}: {h['low']}-{h['high']} h/week (mid {h['mid']}), "
                     f"{m['mid']} min/day mid, {y['low']:.0f}-{y['high']:.0f} h/yr, "
                     f"{c['hours_per_m2_yr']['mid']} h/m2/yr mid")
        for t in c["tasks"][:5]:
            lines.append(f"    {t['label']}: {t['hours_per_week']['mid']} h/week ({t['share_of_mid'] * 100:.0f}%)")
        lines.append(f"    gaps: {', '.join(g['task_id'] for g in c['gaps'])}")
    lines.append("")
    lines.append("Cross-checks (h/m2/yr): " + ", ".join(
        f"{x['id']} {x['hours_per_m2_yr']}" for x in result["cases"][0]["cross_checks"] if "hours_per_m2_yr" in x))
    return lines


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("spec")
    ap.add_argument("--out")
    a = ap.parse_args()
    result = run_spec(json.loads(Path(a.spec).read_text(encoding="utf-8")))
    if a.out:
        Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
