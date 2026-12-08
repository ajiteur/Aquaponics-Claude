"""What each truth contributes to: topic, species and market tags.

Every fact in data/knowledge/atomic_facts/ carries a `contributes_to` field:

    "contributes_to": {
        "topics": ["nitrogen-cycle", "ph-alkalinity"],   # first one is the main topic
        "concepts": ["nitrification-acidity"],           # one or more, from CONCEPTS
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
# Concept layer (topic -> concept -> truth): concept slug -> (note name, home topic).
# Curated by reading the truths; add a concept only when several truths share a question.
CONCEPTS = {
    "ammonia-toxicity": ("Ammonia Toxicity (NH3 and TAN)", "nitrogen-cycle"),
    "nitrification": ("Nitrification Rate and Biofilter Sizing", "nitrogen-cycle"),
    "nitrate-removal": ("Nitrate Removal", "nitrogen-cycle"),
    "nitrite-nitrate-limits": ("Nitrite and Nitrate Limits", "nitrogen-cycle"),
    "plant-nitrogen-uptake": ("Plant Nitrogen Uptake", "nitrogen-cycle"),
    "ph-operating-range": ("pH Operating Range", "ph-alkalinity"),
    "nitrification-acidity": ("Acid from Nitrification", "ph-alkalinity"),
    "base-dosing": ("Alkalinity and Base Dosing", "ph-alkalinity"),
    "source-water-alkalinity": ("Source Water Alkalinity", "ph-alkalinity"),
    "ph-nutrient-availability": ("pH and Nutrient Availability", "ph-alkalinity"),
    "dissolved-co2": ("Dissolved CO2", "oxygen-water-quality"),
    "dissolved-oxygen-needs": ("Dissolved Oxygen Needs", "oxygen-water-quality"),
    "oxygen-demand": ("Oxygen Demand and Saturation", "oxygen-water-quality"),
    "suspended-solids": ("Suspended Solids", "oxygen-water-quality"),
    "water-temperature-limits": ("Water Temperature Limits", "oxygen-water-quality"),
    "water-temperature-control": ("Water Temperature Control and Measurement", "oxygen-water-quality"),
    "warm-water-lettuce": ("Lettuce in Warm Water", "plants-light"),
    "fish-feeding-ration": ("Fish Feeding and Ration", "fish-growth-feed"),
    "feed-conversion": ("Feed Conversion (FCR)", "fish-growth-feed"),
    "fish-temperature-response": ("Fish Growth and Temperature", "fish-growth-feed"),
    "fish-production-density": ("Fish Production per Tank Volume", "fish-growth-feed"),
    "fish-life-stages": ("Fish Life Stages and Tank Moves", "fish-growth-feed"),
    "farm-routines-records": ("Farm Routines and Records", "fish-growth-feed"),
    "fish-survival": ("Fish Survival and Deaths", "fish-growth-feed"),
    "fish-diseases": ("Fish Diseases and Parasites", "fish-growth-feed"),
    "basil-yield-harvest": ("Basil Yield and Harvest", "plants-light"),
    "planting-density": ("Planting Density", "plants-light"),
    "seedling-nursery": ("Seedling Nursery and Transplant Readiness", "plants-light"),
    "plant-pests-diseases": ("Plant Pests and Diseases", "plants-light"),
    "daylight-dli": ("Daylight and DLI", "plants-light"),
    "supplemental-lighting": ("Supplemental Lighting", "plants-light"),
    "feed-to-plant-ratio": ("Feed-to-Plant Ratio", "plants-light"),
    "site-climate": ("Site Climate Data", "energy-climate"),
    "greenhouse-heat-demand": ("Greenhouse Heat Demand", "energy-climate"),
    "heating-systems": ("Heating Systems", "energy-climate"),
    "greenhouse-cooling": ("Greenhouse Cooling", "energy-climate"),
    "energy-use": ("Energy Use", "energy-climate"),
    "labour": ("Labour", "costs-economics"),
    "market-prices": ("Market Prices", "costs-economics"),
    "capital-costs": ("Capital Costs and Depreciation", "costs-economics"),
    "farm-economics-evidence": ("Farm Economics Evidence", "costs-economics"),
    "system-sizing": ("System Sizing Ratios", "components-design"),
    "pumps-aeration": ("Pumps and Aeration", "components-design"),
    "greenhouse-structures": ("Greenhouse Structures", "components-design"),
    "maintenance-materials": ("Maintenance and Safe Materials", "components-design"),
    "validation-datasets": ("Validation Datasets", "published-systems"),
    "aquaponics-principles": ("Aquaponics Principles", "system-basics"),
    "growing-methods": ("Growing Methods Compared", "system-basics"),
    "water-use": ("Water Use per kg", "system-basics"),
    "species-legal-status": ("Species Legal Status by Market", "system-basics"),
}
SPECIES_CATALOG = PROJECT_ROOT / "data" / "catalog" / "species_sizing_v0.json"


def load_species(path: Path = SPECIES_CATALOG) -> tuple[dict, dict, set, set]:
    """Species tags come from the species catalog, so a new fish or crop needs no code change here.

    Returns (vault note name by species key, tag keyword regex by key, fish keys, plant keys)."""
    doc = json.loads(path.read_text(encoding="utf-8"))
    names, keywords, kinds = {}, {}, {"fish": set(), "plants": set()}
    for kind in kinds:
        for entry in doc.get(kind, []):
            key = entry["species_key"]
            names[key] = entry["vault_name"]
            keywords[key] = entry["tag_keywords"]
            kinds[kind].add(key)
    return names, keywords, kinds["fish"], kinds["plants"]


SPECIES, SPECIES_KEYWORDS, FISH_SPECIES, PLANT_SPECIES = load_species()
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
    "OWQ": "oxygen-water-quality",
    "VR3": "published-systems",
    "GM": "system-basics",
    "WAT": "system-basics",
    "CARP": "fish-growth-feed",
    "CORI": "plants-light",
    "NUR": "plants-light",
    "FST": "fish-growth-feed",
    "FFP": "fish-growth-feed",
    "MNT": "components-design",
    "RAFT": "components-design",
    "LAB": "costs-economics",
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
        if topic == "fish-growth-feed" and not FISH_SPECIES & set(species):
            continue
        if topic == "plants-light" and not (PLANT_SPECIES & set(species) or re.search(r"\blight|\bdli\b", statement)):
            continue
        secondary.append(topic)
    return {
        "topics": [main] + secondary,
        # Concepts are never guessed: pick them from CONCEPTS by reading the truth.
        "concepts": [],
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
    concepts = tags.get("concepts") or []
    if not concepts:
        problems.append(f"{fid}: no concept")
    problems += [f"{fid}: unknown concept {c!r}" for c in concepts if c not in CONCEPTS]
    problems += [f"{fid}: unknown species {s!r}" for s in tags.get("species") or [] if s not in SPECIES]
    problems += [f"{fid}: unknown market {m!r}" for m in tags.get("markets") or [] if m not in MARKETS]
    if tags.get("tag_basis") not in TAG_BASES:
        problems.append(f"{fid}: tag_basis must be one of {sorted(TAG_BASES)}")
    return problems


# Optional evidence fields, proposed 2026-12-02 (see knowledge-vault/Project/Vault
# Structure Decisions.md). Not populated until Ajit approves the mapping in a batch;
# validated here so they are written consistently once they are.
CERTAINTY_LEVELS = ("high", "moderate", "low", "very_low")          # GRADE
CERTAINTY_DOWNGRADES = ("risk_of_bias", "inconsistency", "indirectness", "imprecision", "publication_bias")
RANKS = ("preferred", "normal", "deprecated")                       # Wikidata-style rank
QUALIFIER_KEYS = ("temperature_c", "ph", "species", "life_stage", "system_type", "location", "scale")


def evidence_field_problems(fact: dict) -> list[str]:
    """Check the optional certainty, rank and qualifiers fields when present."""
    fid = fact.get("fact_id", "?")
    problems = []
    certainty = fact.get("certainty")
    if certainty is not None:
        if certainty.get("level") not in CERTAINTY_LEVELS:
            problems.append(f"{fid}: certainty level must be one of {CERTAINTY_LEVELS}")
        problems += [f"{fid}: unknown certainty downgrade {d!r}" for d in certainty.get("downgrades") or []
                     if (d.get("reason") if isinstance(d, dict) else d) not in CERTAINTY_DOWNGRADES]
    if fact.get("rank") is not None and fact.get("rank") not in RANKS:
        problems.append(f"{fid}: rank must be one of {RANKS}")
    problems += [f"{fid}: unknown qualifier {k!r}" for k in (fact.get("qualifiers") or {}) if k not in QUALIFIER_KEYS]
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
            suggested = suggest_tags(fact)
            if current and current.get("concepts"):
                suggested["concepts"] = current["concepts"]  # concepts are hand-picked; keep them
            if (not current or redo) and current != suggested:
                fact["contributes_to"] = suggested
                filled.append(fact.get("fact_id", "?"))
                changed = True
        if changed:
            write_json_like(path, original, data)
    return filled


def check_all() -> list[str]:
    problems = []
    for path in fact_files():
        for fact in json.loads(path.read_text(encoding="utf-8")).get("facts", []):
            problems += tag_problems(fact) + evidence_field_problems(fact)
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
