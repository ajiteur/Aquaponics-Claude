"""What each truth contributes to: topic, species and market tags.

Every fact in data/knowledge/atomic_facts/ carries a `contributes_to` field:

    "contributes_to": {
        "topics": ["nitrogen-cycle", "ph-alkalinity"],   # first one is the main topic
        "species": ["tilapia"],                          # empty = not species-specific
        "markets": ["india"],                            # empty = not market-specific
        "tag_basis": "keyword_rule" | "reviewed"
    }

The tags are metadata about where a truth is used, not evidence; they never change a
value. The vault exporters turn them into Obsidian tags and hub links, and
tests/test_truth_tags.py fails if a truth has no valid topic.

Usage:
    python src/truth_tags.py --check          list truths with missing or unknown tags
    python src/truth_tags.py --fill           tag untagged truths by keyword rule
    python src/truth_tags.py --fill --refresh-rule-tags   also redo unreviewed rule tags
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FACTS_DIR = PROJECT_ROOT / "data" / "knowledge" / "atomic_facts"
SKIP_FILES = {"approved_facts_backup.json"}

# Topic slug -> folder / hub name in the vault. Order is the display order.
TOPICS = {
    "nitrogen-cycle": "Nitrogen Cycle",
    "ph-alkalinity": "pH and Alkalinity",
    "oxygen-water-quality": "Oxygen and Water Quality",
    "fish-growth-feed": "Fish Growth and Feed",
    "plants-light": "Plants and Light",
    "energy-climate": "Energy and Climate",
    "costs-economics": "Costs and Economics",
    "components-design": "Components and Design",
    "published-systems": "Published Systems",
    "system-basics": "System Basics",
}
SPECIES = {"tilapia": "Tilapia", "basil": "Basil", "lettuce": "Lettuce"}
MARKETS = {"netherlands": "Netherlands", "india": "India"}
TAG_BASES = {"keyword_rule", "reviewed"}

# Main topic by fact-id prefix; the older mixed prefixes fall through to keywords.
TOPIC_BY_PREFIX = {
    "FISH": "fish-growth-feed",
    "CROP": "plants-light",
    "BYR": "plants-light",
    "SLM": "plants-light",
    "HEAT": "energy-climate",
    "UE": "costs-economics",
    "CD": "components-design",
    "NITR": "nitrogen-cycle",
    "PHB": "ph-alkalinity",
    "VR3": "published-systems",
}
TOPIC_KEYWORDS = [
    ("ph-alkalinity", r"\bph\b|alkalin|acid|\bbases?\b|carbonate|hydrogen ion|buffer"),
    ("nitrogen-cycle", r"ammonia|nitrif|nitrite|nitrate|\btan\b|nh3|nitrogen"),
    ("oxygen-water-quality", r"oxygen|\bdo\b|aerat|solids|water quality"),
    ("fish-growth-feed", r"tilapia|\bfish\b|\bfeed|\bfcr\b"),
    ("plants-light", r"\bplants?\b|basil|lettuce|nutrient|\bcrop|\blight|\bdli\b"),
    ("energy-climate", r"heat|greenhouse|glasshouse|polyhouse|cooling|electricity|\bgas\b|energy"),
    ("costs-economics", r"cost|price|labou?r|revenue|\brs\b|\beur\b|€|₹|wage"),
]
DEFAULT_TOPIC = "system-basics"
SPECIES_KEYWORDS = {
    "tilapia": r"tilapia",
    "basil": r"basil",
    "lettuce": r"lettuce",
}
MARKET_KEYWORDS = {
    "netherlands": r"\bnetherlands\b|\bdutch\b|\bde bilt\b|\bbleiswijk\b|\bwageningen\b",
    "india": r"\bindia\b|\bindian\b|\bkarnataka\b|\bbengaluru\b|\bbangalore\b|\btamil nadu\b|\bandhra\b"
             r"|\btelangana\b|\bchennai\b|\bkerala\b|\bmidh\b|\bkerc\b|\bbwssb\b|\bnfdb\b",
}


def fact_text(fact: dict) -> str:
    context = fact.get("context") or {}
    parts = [fact.get("statement", "")]
    parts.extend(str(v) for v in context.values() if v is not None)
    return " ".join(parts).lower()


def suggest_tags(fact: dict) -> dict:
    """Keyword-rule tags for a fact. A reviewer can correct them and set tag_basis 'reviewed'."""
    fact_id = fact.get("fact_id", "")
    prefix = fact_id.rsplit("_", 1)[0] if "_" in fact_id else fact_id
    statement = fact.get("statement", "").lower()
    matched = [t for t, pattern in TOPIC_KEYWORDS if re.search(pattern, statement)]
    main = TOPIC_BY_PREFIX.get(prefix) or (matched[0] if matched else DEFAULT_TOPIC)
    text = fact_text(fact)
    species = [s for s, pattern in SPECIES_KEYWORDS.items() if re.search(pattern, text)]
    # A passing mention of "feed" or "plants" is not enough for a second topic: the fish
    # and plant topics are added only when the truth is about a named species (or light).
    secondary = []
    for topic in matched:
        if topic == main:
            continue
        if topic == "fish-growth-feed" and "tilapia" not in species:
            continue
        if topic == "plants-light" and not ({"basil", "lettuce"} & set(species) or re.search(r"\blight|\bdli\b", statement)):
            continue
        secondary.append(topic)
    return {
        "topics": [main] + secondary,
        "species": species,
        "markets": [m for m, pattern in MARKET_KEYWORDS.items() if re.search(pattern, text)],
        "tag_basis": "keyword_rule",
    }


def tags_of(fact: dict) -> dict:
    """The fact's recorded tags; never guessed here."""
    return fact.get("contributes_to") or {}


def tag_problems(fact: dict) -> list[str]:
    tags = tags_of(fact)
    fid = fact.get("fact_id", "?")
    if not tags:
        return [f"{fid}: no contributes_to"]
    problems = []
    topics = tags.get("topics") or []
    if not topics:
        problems.append(f"{fid}: no topic")
    problems += [f"{fid}: unknown topic {t!r}" for t in topics if t not in TOPICS]
    problems += [f"{fid}: unknown species {s!r}" for s in tags.get("species") or [] if s not in SPECIES]
    problems += [f"{fid}: unknown market {m!r}" for m in tags.get("markets") or [] if m not in MARKETS]
    if tags.get("tag_basis") not in TAG_BASES:
        problems.append(f"{fid}: tag_basis must be one of {sorted(TAG_BASES)}")
    return problems


def main_topic_name(fact: dict) -> str:
    topics = tags_of(fact).get("topics") or [DEFAULT_TOPIC]
    return TOPICS.get(topics[0], TOPICS[DEFAULT_TOPIC])


def fact_files() -> list[Path]:
    return [p for p in sorted(FACTS_DIR.glob("*.json")) if p.name not in SKIP_FILES]


def write_json_like(path: Path, original: str, data: dict) -> None:
    """Rewrite a fact file keeping its indent, escaping style and trailing newline."""
    ascii_only = json.dumps(json.loads(original), indent=2, ensure_ascii=False) not in (original, original.rstrip("\n"))
    text = json.dumps(data, indent=2, ensure_ascii=ascii_only)
    if original.endswith("\n"):
        text += "\n"
    path.write_text(text, encoding="utf-8")


def fill_missing(refresh_rule_tags: bool = False) -> list[str]:
    """Tag untagged truths; with refresh_rule_tags, also redo tags still on the keyword rule.
    Tags marked "reviewed" are never touched."""
    filled = []
    for path in fact_files():
        original = path.read_text(encoding="utf-8")
        data = json.loads(original)
        changed = False
        for fact in data.get("facts", []):
            current = fact.get("contributes_to")
            redo = refresh_rule_tags and current and current.get("tag_basis") == "keyword_rule"
            if (not current or redo) and current != suggest_tags(fact):
                fact["contributes_to"] = suggest_tags(fact)
                filled.append(fact.get("fact_id", "?"))
                changed = True
        if changed:
            write_json_like(path, original, data)
    return filled


def check_all() -> list[str]:
    problems = []
    for path in fact_files():
        for fact in json.loads(path.read_text(encoding="utf-8")).get("facts", []):
            problems += tag_problems(fact)
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--fill", action="store_true", help="tag untagged truths by keyword rule")
    parser.add_argument("--refresh-rule-tags", action="store_true",
                        help="with --fill, also redo tags still on the keyword rule (reviewed tags are kept)")
    args = parser.parse_args()
    if args.fill:
        print(json.dumps({"tagged_by_keyword_rule": fill_missing(args.refresh_rule_tags)}, indent=2))
    problems = check_all()
    print(json.dumps({"problems": problems}, indent=2))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
