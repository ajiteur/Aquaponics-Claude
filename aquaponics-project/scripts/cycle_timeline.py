"""Full-cycle timeline with sequencing: from a built, empty unit to steady fish and plant harvests.

Runs src/cycle_timeline.py for each case and crop in the run file. Scenario estimate, not validated.
Not fish safety. No money: days, steps and feed only.

Usage:
    python scripts/cycle_timeline.py runs/cycle_timeline.json [--out result.json]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import cycle_timeline as ct  # noqa: E402
import planting_schedule as ps  # noqa: E402


def run_spec(spec: dict) -> dict:
    cfg = spec["cycle_timeline"]
    model = ct.load_model()
    unit = cfg["unit"]
    scenario = ps.unit_scenario(json.loads((PROJECT_ROOT / cfg["scenario"]).read_text(encoding="utf-8")),
                                unit["fish_tank_volume_l"])
    cases = []
    for i, case in enumerate(cfg["cases"]):
        opts = {k: v for k, v in case.items() if not k.startswith("_") and k != "id"}
        for crop in cfg["crops"]:
            r = ct.build(scenario, unit["feeding"], crop, tanks=unit["fish_tanks"], model=model, **opts)
            r["case"] = case["id"]
            if i:
                for key in ("events", "weekly"):
                    r.pop(key)
                r["sequencing"].pop("steps")
            cases.append(r)
    return {"estimate_status": "scenario_estimate", "label": ct.LABEL, "model_id": model["model_id"],
            "unit": unit, "cases": cases, "limits": model["limits"]}


def summary_lines(result: dict) -> list[str]:
    lines = [f"Full-cycle timeline, day 0 = build done ({result['label']})", "",
             "  case                  crop       cycling  1st fish  all tanks  1st plant  all groups  1st fish  feed at  full"
             "\n                                   ready    stocked   stocked    harvest    planted     harvest   mean     rhythm"]
    for r in result["cases"]:
        m = r["milestones"]
        cyc = r["biofilter"]["ready_day_of_cycling"]
        lines.append(f"  {r['case']:<21} {r['inputs']['crop']:<10} {cyc:>6}  {m['first_fish_stocked']:>8}  "
                     f"{m['all_tanks_stocked']:>9}  {m['first_plant_harvest']:>9}  {m['all_groups_planted']:>10}  "
                     f"{m['first_fish_harvest']:>8}  {str(m['feed_reaches_full_unit_mean']):>7}  {m['full_rhythm']:>6}  {m['plant_bed_crops_year_1']:>6}")
    base = result["cases"][0]
    lines += ["", "  Critical path (" + base["case"] + ", " + base["inputs"]["crop"] + "): "
              + " -> ".join(base["sequencing"]["critical_path"]), "  Gaps:"]
    lines += [f"    - {g}" for g in base["gaps"]]
    return lines


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("spec")
    ap.add_argument("--out")
    a = ap.parse_args()
    result = run_spec(json.loads((PROJECT_ROOT / a.spec).read_text(encoding="utf-8")))
    if a.out:
        Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
