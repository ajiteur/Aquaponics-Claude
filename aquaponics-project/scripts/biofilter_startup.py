"""Biofilter start-up weeks for each start method, water temperature and bacteria growth case in the run file.

Runs src/biofilter_startup.py. Scenario estimate, not validated. Not fish safety. No money.

Usage:
    python scripts/biofilter_startup.py runs/biofilter_startup.json [--out result.json]
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import biofilter_startup as bs  # noqa: E402


def load_scenario(cfg: dict) -> dict:
    scenario = json.loads((PROJECT_ROOT / cfg["scenario"]).read_text(encoding="utf-8"))
    for path, value in (cfg.get("scenario_overrides") or {}).items():
        node = scenario
        *parents, leaf = path.split(".")
        for key in parents:
            node = node[key]
        node[leaf] = value
    return scenario


def run_spec(spec: dict) -> dict:
    cfg = spec["biofilter_startup"]
    model = bs.load_model()
    scenario = load_scenario(cfg)
    cases = []
    base_ph = scenario["water_state"]["pH"]
    for method in cfg["methods"]:
        for ph in cfg.get("ph_cases") or [base_ph]:
            for temp in cfg["water_temp_cases_c"]:
                for rate in cfg["rate_cases"]:
                    sc = copy.deepcopy(scenario)
                    sc["water_state"]["pH"] = ph
                    r = bs.run(sc, method, days=cfg.get("days"), temp_c=temp, rate_case=rate,
                               tanks=cfg.get("tanks", 4), model=model)
                    r["pH"] = ph
                    if not (ph == base_ph and temp == cfg["water_temp_cases_c"][0] and rate == "mid"):
                        r.pop("daily")
                    cases.append(r)
    return {"estimate_status": "scenario_estimate", "label": bs.LABEL, "model_id": model["model_id"],
            "cases": cases, "limits": model["limits"]}


def summary_lines(result: dict) -> list[str]:
    lines = [f"Biofilter start-up, first weeks of a new unit ({result['label']})", "",
             "  method                            pH   water  rate  ready  full   peak TAN (day)  peak NO2 (day)  "
             "NH3>growth  NO2>1  feed skip  exch L"]
    for r in result["cases"]:
        s = r["summary"]
        lines.append(f"  {r['method']:<33} {r['pH']:<4} {r['water_temp_c']:>4.0f}C  {r['rate_case']:<5} "
                     f"{str(r['ready_day']):>5}  {str(r['full_capacity_day']):>4}  "
                     f"{s['peak_tan_mg_l']:>6.2f} ({s['peak_tan_day']:>2})     {s['peak_nitrite_mg_n_l']:>6.2f} ({s['peak_nitrite_day']:>2})"
                     f"      {s['days_nh3_n_over_growth_level']:>3} d    {s['days_nitrite_over_guide_limit']:>3} d"
                     f"   {s['feed_skipped_kg']:>5.2f} kg  {s['water_exchanged_l']:>6}")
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
