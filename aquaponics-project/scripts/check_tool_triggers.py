"""Check the tool-adoption triggers that the repo can count by itself.

Counts sources, crops, fish and markets, and compares each count with its trigger in
knowledge-vault/Project/Tool Triggers.md. A met trigger starts a review, not a purchase.
The thresholds are judgement calls (Ajit and Claude, 2026-12-07), not sourced values.
The other triggers need a person to answer them; the script lists them as questions.

Usage:
    python scripts/check_tool_triggers.py [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from export_registers_to_vault import collect_sources  # noqa: E402
from export_truths_to_vault import load_facts  # noqa: E402
from truth_tags import MARKETS  # noqa: E402

CATALOG_DIR = PROJECT_ROOT / "data" / "catalog"
SPECIES_CATALOG = CATALOG_DIR / "species_sizing_v0.json"
NEAR_SHARE = 0.8  # report "near" at 80 % of a threshold, so the review can start early

# Counted triggers: id -> (what is counted, threshold). Judgement values, see the note.
COUNTED = {
    "T1_sources": ("distinct sources cited by truths and catalogs", 500),
    "T3_crops": ("crops in the species catalog", 20),
    "T3_fish": ("fish in the species catalog", 10),
    "T3_markets": ("markets in the tag vocabulary", 5),
}

# Triggers that only a person can answer. Asked at every save point.
ASKED = {
    "T1_source_errors": "Did a wrong or duplicate source id reach a PR since the last save point?",
    "T2_outside_users": "Will someone outside the project use the game or configurator before the next save point?",
    "T3_game_slow": "Does one game day take longer than about 2 seconds on Ajit's PC?",
    "T4_first_fish": "Is a date set for fish to go into a real unit?",
    "T5_logger": "Does a sensor or logger record data on a real or test unit?",
    "T6_expert": "Does the Sensitivity Ranking show an open value that moves cost per kg by more than 10 %, with no free source after two research passes?",
    "T7_many_users": "Do two or more people use the game at the same time, or does a planned game feature not fit the browser?",
    "T8_tracking": "Are more than 5 PRs open, or has a PR or approval batch waited more than 3 days?",
    "T9_money": "Is real money about to be spent on a real unit?",
    "T10_claude_limits": "Did Claude usage limits stop work on 2 or more days in the last month?",
}


def catalog_source_ids() -> set[str]:
    ids: set[str] = set()
    for path in sorted(CATALOG_DIR.glob("*.json")):
        sources = json.loads(path.read_text(encoding="utf-8")).get("sources")
        if isinstance(sources, dict):
            ids.update(sources)
    return ids


def counts() -> dict[str, int]:
    species = json.loads(SPECIES_CATALOG.read_text(encoding="utf-8"))
    sources = set(collect_sources(load_facts())) | catalog_source_ids()
    return {
        "T1_sources": len(sources),
        "T3_crops": len(species.get("plants", [])),
        "T3_fish": len(species.get("fish", [])),
        "T3_markets": len(MARKETS),
    }


def status(value: int, threshold: int) -> str:
    if value >= threshold:
        return "met"
    if value >= NEAR_SHARE * threshold:
        return "near"
    return "not met"


def check() -> dict:
    values = counts()
    rows = [
        {"id": key, "counts": what, "value": values[key], "threshold": limit, "status": status(values[key], limit)}
        for key, (what, limit) in COUNTED.items()
    ]
    return {
        "counted": rows,
        "asked": [{"id": key, "question": q} for key, q in ASKED.items()],
        "threshold_basis": "judgement, not sourced (Tool Triggers note, 2026-12-07)",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the tool-adoption triggers.")
    parser.add_argument("--json", action="store_true", help="Print the result as JSON.")
    args = parser.parse_args()
    result = check()
    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print("Counted triggers (a met or near trigger starts a review, see Project/Tool Triggers):")
    for r in result["counted"]:
        print(f"  {r['id']:<12} {r['value']:>5} of {r['threshold']:<5} {r['status']:<8} {r['counts']}")
    print("Ask at this save point:")
    for r in result["asked"]:
        print(f"  {r['id']:<18} {r['question']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
