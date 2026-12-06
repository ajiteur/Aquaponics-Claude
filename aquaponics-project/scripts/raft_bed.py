"""DWC floating raft beds for each crop and raft choice in the run file: troughs, rafts, holes, lift, spares, cleaning.

Runs src/raft_bed.py for every crop x raft case. The bed area comes from the planting schedule (Approval Batch 045)
or the run file. Scenario estimate, not validated. No money: counts, masses and days only (prices are candidates
in data/catalog/candidates_batch_049_v0.jsonl, not wired into cost per kg).

Usage:
    python scripts/raft_bed.py runs/raft_bed.json [--out result.json]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import raft_bed as rb  # noqa: E402


def run_spec(spec: dict) -> dict:
    cfg = spec["raft_bed"]
    model = rb.load_json(rb.MODEL_PATH)
    rows = []
    for crop in cfg["crops"]:
        for raft in cfg["rafts"]:
            args = {k: v for k, v in raft.items() if k != "id"}
            row = rb.plan(crop, cfg["area_m2"], trough_width_m=cfg.get("trough_width_m"),
                          trough_length_m=cfg.get("trough_length_m"),
                          planting_interval_days=cfg.get("planting_interval_days", 7), model=model, **args)
            row["case_id"] = raft["id"]
            rows.append(row)
    return {"estimate_status": "scenario_estimate", "label": rb.LABEL, "model_id": model["model_id"],
            "area_m2": cfg["area_m2"], "cases": rows, "limits": model["limits"]}


def summary_lines(result: dict) -> list[str]:
    lines = [f"Raft beds for {result['area_m2']} m2 ({result['label']}).", ""]
    for r in result["cases"]:
        lay, h, s, rot = r["layout"], r["holes"], r["spares"], r["rotation"]
        worst = max(r["lift"]["cases"].values(), key=lambda c: c["mass_carried_kg_m2"])
        lines.append(f"  {r['crop']:<9} {r['case_id']:<22} {lay['rafts_in_beds']} rafts in {lay['troughs']} trough(s) "
                     f"{lay['trough_width_m']} x {lay['trough_length_m']} m; {h['holes_per_raft']} holes/raft "
                     f"({h['spacing_cm']} cm); {rot['groups']} groups of {rot['rafts_per_group']} rafts; "
                     f"spares {s['spare_rafts']}; harvest load {r['load_kg_m2']['low']}-{r['load_kg_m2']['high']} kg/m2; "
                     f"draft {worst['draft_mm']} of {r['raft']['thickness_m'] * 1000:.0f} mm; "
                     f"{r['harvest_mass_per_raft_kg']} kg per raft at harvest")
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
