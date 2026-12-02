"""Export a coverage map of the knowledge vault: which nodes are growing and which are thin.

Counts come from canon tags (`contributes_to`, see src/truth_tags.py). A node with
fewer than THIN_BELOW truths, or an empty accepted-facts file, is "thin" and must
have a written reason in THIN_REASONS below. tests/test_export_coverage_to_vault.py
fails when a thin node has no reason, or a reason is kept for a node that is no
longer thin. Writes:

    knowledge-vault/Learnings/Knowledge Coverage.md

Usage:
    python src/export_coverage_to_vault.py [--dry-run]
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from export_truths_to_vault import load_facts
from truth_tags import CONCEPTS, MARKETS, SPECIES, TOPICS, tags_of

PROJECT_ROOT = Path(__file__).resolve().parent.parent
VAULT_ROOT = PROJECT_ROOT / "knowledge-vault"
NOTE_PATH = VAULT_ROOT / "Learnings" / "Knowledge Coverage.md"
FACTS_DIR = PROJECT_ROOT / "data" / "knowledge" / "atomic_facts"
APRIL_FILES = ["atomic_facts_core.json", "parameter_ranges.json", "warnings_and_cautions.json", "operational_guidance.json"]
THIN_BELOW = 3

# Why a node is thin. Keys: "topic:<slug>", "concept:<slug>", "species:<slug>",
# "market:<slug>", "file:<name>". Written by hand; state what is known, never guess.
THIN_REASONS = {
    "file:operational_guidance.json": (
        "Holds accepted operational guidance only, and none has been accepted yet. The two candidates "
        "(PROV_GUIDE_0001, PROV_GUIDE_0002, base dosing) sit in provisional_operational_guidance.json. Guidance "
        "found since April (dosing, sizing, feeding) was filed by topic, not in this April file."
    ),
    "topic:oxygen-water-quality": (
        "Oxygen knowledge has not been written as truths yet. The tilapia minimum dissolved oxygen (5.0 mg/L, "
        "SRAC 282, Tier 1) lives in the species evidence profile (data/knowledge/species_evidence/fish/), which "
        "the vault does not show as truths. There is no aeration or oxygen-transfer model (open question UQ-006), "
        "and the MVP only reports measured DO as context. The one truth here (PHB_0012, CO2) came from the pH "
        "research. Worth a research pass: DO, CO2 and solids are core water-quality inputs."
    ),
    "concept:dissolved-co2": (
        "One lab study (PHB_0012), found while researching pH. No CO2 build-up or degassing model exists yet."
    ),
    "concept:pumps-aeration": (
        "Only the UVI pump and blower sizes (CD_0003). Pump and blower prices are in the Component Catalog, not "
        "truths; aeration energy is open question UQ-006."
    ),
    "concept:farm-economics-evidence": (
        "Two general findings (UE_0009 survey, UE_0010 SRAC review). Economics is handled as labelled scenario "
        "estimates (AGENTS.md 1C), and per-item costs sit in Labour, Market Prices and Capital Costs."
    ),
    "concept:feed-to-plant-ratio": (
        "Only UVI figures so far (CROP_0006, CROP_0007). Other systems' feed-to-plant ratios have not been "
        "extracted into canon."
    ),
    "concept:greenhouse-cooling": (
        "Two Indian polyhouse sources (HEAT_0009, HEAT_0010). Dutch greenhouse cooling has not been "
        "researched yet."
    ),
    "concept:greenhouse-structures": (
        "Two reference costs (CD_0007 Venlo, CD_0010 India norms). Structure prices per market are in the Component "
        "Catalog, not truths."
    ),
    "concept:supplemental-lighting": (
        "Two trials (SLM_0004 basil response, SLM_0005 light loss). Lamp prices are in the Component Catalog."
    ),
}


def count_nodes(facts: list[dict]) -> dict[str, Counter]:
    counts = {"topic_main": Counter(), "topic": Counter(), "concept": Counter(), "species": Counter(),
              "market": Counter(), "accepted_concept": Counter(), "accepted_topic": Counter(),
              "single_topic": Counter()}
    for fact in facts:
        tags = tags_of(fact)
        topics = tags.get("topics") or []
        accepted = fact.get("status") == "accepted"
        single = ((fact.get("review_metadata") or {}).get("corroboration") or {}).get("status") == "single_source"
        if topics:
            counts["topic_main"][topics[0]] += 1
        for t in topics:
            counts["topic"][t] += 1
            counts["accepted_topic"][t] += accepted
            counts["single_topic"][t] += single
        for c in tags.get("concepts") or []:
            counts["concept"][c] += 1
            counts["accepted_concept"][c] += accepted
        for s in tags.get("species") or []:
            counts["species"][s] += 1
        for m in tags.get("markets") or []:
            counts["market"][m] += 1
    return counts


def april_file_counts() -> dict[str, int]:
    out = {}
    for name in APRIL_FILES:
        path = FACTS_DIR / name
        data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        out[name] = len(data.get("facts", []))
    return out


def thin_nodes(facts: list[dict]) -> list[str]:
    counts = count_nodes(facts)
    keys = [f"topic:{t}" for t in TOPICS if counts["topic"][t] < THIN_BELOW]
    keys += [f"concept:{c}" for c in CONCEPTS if counts["concept"][c] < THIN_BELOW]
    keys += [f"species:{s}" for s in SPECIES if counts["species"][s] < THIN_BELOW]
    keys += [f"market:{m}" for m in MARKETS if counts["market"][m] < THIN_BELOW]
    keys += [f"file:{n}" for n, k in april_file_counts().items() if k == 0]
    return keys


def node_link(key: str) -> str:
    kind, slug = key.split(":", 1)
    if kind == "topic":
        name = TOPICS[slug]
        return f"[[Truths/{name}/{name}|{name}]]"
    if kind == "concept":
        name = CONCEPTS[slug][0]
        return f"[[Concepts/{name}|{name}]]"
    if kind == "species":
        return f"[[Species/{slug.capitalize()}|{slug.capitalize()}]]"
    if kind == "market":
        return f"[[Markets/{slug.capitalize()}|{slug.capitalize()}]]"
    if slug == "operational_guidance.json":
        return "[[Atomic Truths/Operational Guidance Atomic Truths|Operational Guidance Atomic Truths]]"
    return f"`{slug}`"


def render(facts: list[dict]) -> str:
    counts = count_nodes(facts)
    lines = [
        "# Knowledge Coverage",
        "",
        "Generated by `python src/export_coverage_to_vault.py`. Do not edit by hand.",
        "",
        f"Where the {len(facts)} truths sit, so you can see which areas are growing and which are thin. "
        f"A node with fewer than {THIN_BELOW} truths is thin and has a written reason below. Counts come from "
        "each truth's tags in canon; a truth tagged with two topics counts in both.",
        "",
        "## Thin or empty nodes and why",
        "",
        "| Node | Truths | Why |",
        "|---|---|---|",
    ]
    april = april_file_counts()
    for key in thin_nodes(facts):
        kind, slug = key.split(":", 1)
        n = april[slug] if kind == "file" else counts[kind][slug]
        lines.append(f"| {node_link(key).replace('|', chr(92) + '|')} | {n} | {THIN_REASONS.get(key, 'No reason written yet.')} |")
    lines += [
        "",
        "## Topics",
        "",
        "| Topic | Main topic of | Tagged | Accepted | Single source |",
        "|---|---|---|---|---|",
    ]
    for slug, name in TOPICS.items():
        lines.append(f"| [[Truths/{name}/{name}\\|{name}]] | {counts['topic_main'][slug]} | {counts['topic'][slug]} | "
                     f"{counts['accepted_topic'][slug]} | {counts['single_topic'][slug]} |")
    lines += ["", "## Concepts, smallest first", "", "| Concept | Topic | Truths | Accepted |", "|---|---|---|---|"]
    for slug, (name, topic) in sorted(CONCEPTS.items(), key=lambda kv: (counts["concept"][kv[0]], kv[1][0])):
        lines.append(f"| [[Concepts/{name}\\|{name}]] | {TOPICS[topic]} | {counts['concept'][slug]} | "
                     f"{counts['accepted_concept'][slug]} |")
    lines += ["", "## Species and markets", "", "| Hub | Truths |", "|---|---|"]
    lines += [f"| [[Species/{s.capitalize()}\\|{s.capitalize()}]] | {counts['species'][s]} |" for s in SPECIES]
    lines += [f"| [[Markets/{m.capitalize()}\\|{m.capitalize()}]] | {counts['market'][m]} |" for m in MARKETS]
    lines += [
        "",
        "## Related Notes",
        "",
        "- [[Home|Home]]",
        "- [[Concepts/Concepts|Concepts]]",
        "- [[Learnings/Learnings|Learnings]]",
        "- [[Learnings/contradictions_log|Open Questions and Contradictions]]",
        "",
    ]
    return "\n".join(lines)


def build_outputs() -> dict[Path, str]:
    return {NOTE_PATH: render([f for f, _ in load_facts()])}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="report what would change without writing")
    args = parser.parse_args()
    changed = []
    for path, text in build_outputs().items():
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != text:
            changed.append(str(path.relative_to(VAULT_ROOT)))
            if not args.dry_run:
                path.write_text(text, encoding="utf-8")
    print(json.dumps({"notes_to_write" if args.dry_run else "notes_written": changed}, indent=2))


if __name__ == "__main__":
    main()
