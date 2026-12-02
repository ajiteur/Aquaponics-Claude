"""Export atomic facts to Obsidian as one note per truth.

Reads every fact file in data/knowledge/atomic_facts/ (except backups) and writes:

    knowledge-vault/Truths/Truths.md                      hub: counts and links
    knowledge-vault/Truths/<Topic>/<Topic>.md             topic index
    knowledge-vault/Truths/<Topic>/<ID> <statement>.md    one note per truth

Truths are filed by topic (see topic_folder); the recorded domain stays in each
note's properties.

The JSON files stay the source of truth. This script only rewrites files inside
knowledge-vault/Truths/, and removes truth notes there whose fact no longer
exists. It never touches other vault notes.

Usage:
    python src/export_truths_to_vault.py [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from truth_tags import CONCEPTS, MARKETS, SPECIES, TOPICS, main_topic_name, tag_problems, tags_of

# Explainer notes each topic hub links to. pH is no longer auto-linked from every truth
# statement (it made the explainer a second pH hub); the pH topic links it instead.
TOPIC_EXPLAINERS = {
    "Nitrogen Cycle": ["Reference/Explainers/Nitrification", "Reference/Explainers/TAN",
                       "Reference/Explainers/Unionized Ammonia NH3"],
    "pH and Alkalinity": ["Reference/Explainers/pH"],
}

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FACTS_DIR = PROJECT_ROOT / "data" / "knowledge" / "atomic_facts"
VAULT_ROOT = PROJECT_ROOT / "knowledge-vault"
TRUTHS_ROOT = VAULT_ROOT / "Truths"

SKIP_FILES = {"approved_facts_backup.json"}

DOMAIN_FOLDERS = {
    "water_chemistry": "Water Chemistry",
    "biology": "Biology",
    "system_design": "System Design",
    "operations": "Operations",
    "risk": "Risk",
    "business": "Business",
}

# Terms linked to existing explainer notes on first mention in a statement.
EXPLAINER_LINKS = [
    (r"\bnitrification\b", "Reference/Explainers/Nitrification"),
    (r"\bunionized ammonia\b|\bNH3\b", "Reference/Explainers/Unionized Ammonia NH3"),
    (r"\bTAN\b", "Reference/Explainers/TAN"),
]

STATUS_LABELS = {
    "accepted": "Accepted",
    "provisional": "Candidate",
}

INVALID_FILENAME_CHARS = r'[\\/:*?"<>|#^\[\]]'


def note_title(fact: dict, max_len: int = 70) -> str:
    statement = fact.get("statement", "").replace("/", " per ")
    statement = re.sub(INVALID_FILENAME_CHARS, "", statement)
    statement = re.sub(r"\s+", " ", statement).strip().rstrip(".")
    if len(statement) > max_len:
        statement = statement[:max_len].rsplit(" ", 1)[0]
    return f"{fact['fact_id']} {statement}".strip()


def link_explainers(statement: str) -> str:
    """Link the first mention of each explainer term, skipping text already inside a link."""
    for pattern, target in EXPLAINER_LINKS:
        link_spans = [m.span() for m in re.finditer(r"\[\[.*?\]\]", statement)]
        for match in re.finditer(pattern, statement):
            if any(start <= match.start() < end for start, end in link_spans):
                continue
            text = match.group(0)
            statement = statement[: match.start()] + f"[[{target}|{text}]]" + statement[match.end():]
            break
    return statement


def yaml_value(value) -> str:
    if value is None:
        return "null"
    return json.dumps(str(value), ensure_ascii=False)


def load_facts() -> list[tuple[dict, Path]]:
    loaded = []
    seen_ids = set()
    for path in sorted(FACTS_DIR.glob("*.json")):
        if path.name in SKIP_FILES:
            continue
        doc = json.loads(path.read_text(encoding="utf-8"))
        for fact in doc.get("facts", []):
            fact_id = fact.get("fact_id")
            if not fact_id or fact_id in seen_ids:
                continue
            seen_ids.add(fact_id)
            loaded.append((fact, path))
    return loaded


def domain_label(fact: dict) -> str:
    """The fact's recorded domain (biology, business ...), kept in each note's properties."""
    domain = fact.get("domain", "unknown")
    return DOMAIN_FOLDERS.get(domain, domain.replace("_", " ").title())


def domain_folder(fact: dict) -> str:
    """Folder of a truth note: its main topic from `contributes_to` (src/truth_tags.py).
    Kept under this name for the other exporters."""
    return main_topic_name(fact)


def contribution_links(fact: dict) -> list[str]:
    """Wikilinks to every topic, species and market hub the truth contributes to."""
    tags = tags_of(fact)
    links = [f"[[Truths/{TOPICS[t]}/{TOPICS[t]}|{TOPICS[t]}]]" for t in tags.get("topics") or [] if t in TOPICS]
    links += [f"[[Concepts/{CONCEPTS[c][0]}|{CONCEPTS[c][0]}]]" for c in tags.get("concepts") or [] if c in CONCEPTS]
    links += [f"[[Species/{SPECIES[s]}|{SPECIES[s]}]]" for s in tags.get("species") or [] if s in SPECIES]
    links += [f"[[Markets/{MARKETS[m]}|{MARKETS[m]}]]" for m in tags.get("markets") or [] if m in MARKETS]
    return links


def contribution_tags(fact: dict) -> list[str]:
    """Obsidian tags: topic/<slug>, species/<name>, market/<name>."""
    tags = tags_of(fact)
    out = [f"topic/{t}" for t in tags.get("topics") or []]
    out += [f"concept/{c}" for c in tags.get("concepts") or []]
    out += [f"species/{s}" for s in tags.get("species") or []]
    out += [f"market/{m}" for m in tags.get("markets") or []]
    return out


def format_certainty(value) -> str:
    if not value:
        return "not recorded"
    downgrades = [d.get("reason") + (f" ({d['note']})" if d.get("note") else "") if isinstance(d, dict) else str(d)
                  for d in value.get("downgrades") or []]
    text = str(value.get("level", "not recorded")).replace("_", " ")
    return text + (f"; downgraded for {', '.join(downgrades)}" if downgrades else "")


def format_qualifiers(value) -> str:
    if not value:
        return "not recorded"
    return ", ".join(f"{k.replace('_', ' ')} {v}" for k, v in value.items())


def format_corroboration(value) -> str:
    """Corroborating source ids, or the recorded status (e.g. single_source)."""
    if not value:
        return "not recorded"
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        ids = value.get("source_ids") or []
        status = value.get("status")
        parts = [status] if status else []
        if ids:
            parts.append(", ".join(f"`{i}`" for i in ids))
        return "; ".join(parts) or "not recorded"
    return ", ".join(f"`{i}`" for i in value)


def approval_sentence(approval: dict) -> str:
    who = approval.get("approved_by") or "not recorded"
    when = approval.get("approved_date_local") or "date not recorded"
    return f"Approved by {who} on {when}."


def approval_status_line(status: str, approval: dict) -> str:
    """One line saying whether, by whom and when a truth was approved."""
    if approval:
        if status == "accepted":
            return f"Accepted. {approval_sentence(approval)}"
        return f"Approved for scenario use only, still a candidate. {approval_sentence(approval)}"
    if status == "accepted":
        return "Accepted before approvals were recorded per truth: who and when are not recorded."
    return "Not yet approved."


def render_truth(fact: dict, source_path: Path) -> str:
    folder = domain_folder(fact)
    status = fact.get("status", "unknown")
    source = fact.get("source_metadata", {})
    review = fact.get("review_metadata", {})
    approval = review.get("approval") or {}
    lines = [
        "---",
        f"fact_id: {yaml_value(fact.get('fact_id'))}",
        f"domain: {yaml_value(fact.get('domain'))}",
        f"topic: {yaml_value(folder)}",
        f"type: {yaml_value(fact.get('type'))}",
        f"confidence: {yaml_value(fact.get('confidence'))}",
        f"status: {yaml_value(status)}",
        f"source_id: {yaml_value(source.get('source_id'))}",
        f"source_tier: {yaml_value(source.get('source_tier'))}",
        f"source_gate: {yaml_value(review.get('source_gate'))}",
        f"source_file: {yaml_value(source_path.relative_to(PROJECT_ROOT).as_posix())}",
        f"approved_by: {yaml_value(approval.get('approved_by'))}",
        f"approved_date: {yaml_value(approval.get('approved_date_local'))}",
        "tags:",
        "  - truth",
        f"  - {fact.get('domain', 'unknown')}",
        f"  - {STATUS_LABELS.get(status, status).lower()}",
        *[f"  - {t}" for t in contribution_tags(fact)],
        "---",
        "",
        f"# {fact['fact_id']}",
        "",
        f"> {link_explainers(fact.get('statement', ''))}",
        "",
    ]
    if status == "provisional":
        reason = fact.get("provisional_reason", "not recorded")
        if approval:
            lines += [
                f"**Candidate truth, approved for scenario use.** {approval_sentence(approval)} "
                f"It stays a candidate until it is accepted as a truth (`{reason}`).",
                "",
            ]
        else:
            lines += [f"**Candidate truth.** Not yet approved (`{reason}`).", ""]
    if fact.get("note"):
        lines += [f"Note: {fact['note']}", ""]
    context = fact.get("context")
    if context:
        lines.append("## Context")
        lines.append("")
        lines += [f"- {k.replace('_', ' ')}: {v}" for k, v in context.items()]
        lines.append("")
    lines += [
        "## Source",
        "",
        f"- Source ID: `{source.get('source_id', 'unknown')}`",
        f"- Section: `{source.get('section_id', 'unknown')}`",
        f"- Source type: `{source.get('source_type', 'unknown')}`",
        "",
        "## Reliability",
        "",
        f"- Source tier: {source.get('source_tier') or 'not recorded'}",
        f"- Source gate: {review.get('source_gate') or 'not recorded'}"
        + (f" ({review['source_gate_reason']})" if review.get("source_gate_reason") else ""),
        f"- Confidence: {fact.get('confidence') or 'not recorded'}"
        + (f". Reason: {review['confidence_reason']}" if review.get("confidence_reason") else ". Reason: not recorded"),
        f"- Corroboration: {format_corroboration(review.get('corroboration'))}",
        f"- Certainty (GRADE): {format_certainty(fact.get('certainty'))}",
        f"- Rank: {fact.get('rank') or 'not recorded'}",
        f"- Qualifiers: {format_qualifiers(fact.get('qualifiers'))}",
    ]
    if review.get("source_tier_reason"):
        lines.append(f"- Why this tier: {review['source_tier_reason']}")
    if review.get("cross_check_note"):
        lines.append(f"- Cross-check: {review['cross_check_note']}")
    backfill = review.get("reliability_backfill") or {}
    if backfill:
        accepted = (backfill.get("approval") or {}) if backfill.get("status") == "accepted_by_user" else {}
        tail = (f"accepted by {accepted.get('approved_by', 'not recorded')} on "
                f"{accepted.get('approved_date_local', 'date not recorded')}") if accepted else "waiting for Ajit's review"
        lines.append(
            f"- Reliability check added {backfill.get('date_local', 'date not recorded')} by "
            f"{backfill.get('by', 'not recorded')}; {tail}."
        )
    lines += [
        "",
        "## Approval",
        "",
        f"- {approval_status_line(status, approval)}",
    ]
    if approval.get("scope"):
        lines.append(f"- Scope: {approval['scope']}")
    if approval.get("record"):
        lines.append(f"- Record: {approval['record']}")
    change = review.get("status_change") or {}
    if change:
        lines.append(
            f"- Status changed from {change.get('from_status', 'not recorded')} to {change.get('to_status', 'not recorded')} "
            f"by {change.get('changed_by', 'not recorded')} on {change.get('date_local', 'date not recorded')}: "
            f"{change.get('scope', '')}. Record: {change.get('record', 'not recorded')}"
        )
    lines += [
        "",
        "## Contributes to",
        "",
        *[f"- {link}" for link in contribution_links(fact)],
        "",
    ]
    return "\n".join(lines)


def index_approval_tag(fact: dict) -> str:
    if fact.get("status") == "provisional" and (fact.get("review_metadata") or {}).get("approval"):
        return " (approved for scenario use)"
    return ""


def render_domain_index(folder: str, entries: list[tuple[dict, str]],
                        also: list[tuple[dict, str]] | None = None) -> str:
    also = also or []
    lines = [f"# {folder}", "", "Generated by `src/export_truths_to_vault.py`. Do not edit by hand.", ""]
    topic_slug = next((k for k, v in TOPICS.items() if v == folder), None)
    concepts = [name for name, topic in CONCEPTS.values() if topic == topic_slug]
    if concepts:
        lines += ["## Concepts", "", "Start here: each concept note gathers the truths that answer one question, in a table.", ""]
        lines += [f"- [[Concepts/{name}|{name}]]" for name in concepts]
        lines.append("")
    if TOPIC_EXPLAINERS.get(folder):
        lines += ["## Explainers", ""]
        lines += [f"- [[{p}|{p.rsplit('/', 1)[-1]}]]" for p in TOPIC_EXPLAINERS[folder]]
        lines.append("")
    for label_status, label in (("accepted", "Accepted truths"), ("provisional", "Candidate truths")):
        group = [(f, t) for f, t in entries if f.get("status") == label_status]
        if not group:
            continue
        lines += [f"## {label} ({len(group)})", ""]
        lines += [f"- [[Truths/{folder}/{t}|{f['fact_id']}]]: {f.get('statement', '')}{index_approval_tag(f)}"
                  for f, t in group]
        lines.append("")
    other = [(f, t) for f, t in entries if f.get("status") not in ("accepted", "provisional")]
    if other:
        lines += [f"## Other ({len(other)})", ""]
        lines += [f"- [[Truths/{folder}/{t}|{f['fact_id']}]] ({f.get('status')})" for f, t in other]
        lines.append("")
    if also:
        lines += [f"## Also relevant here ({len(also)})", "", "Filed under another topic, but tagged with this one too.", ""]
        lines += [f"- [[Truths/{domain_folder(f)}/{t}|{f['fact_id']}]]: {f.get('statement', '')}" for f, t in also]
        lines.append("")
    lines += ["## Related Notes", "", "- [[Truths/Truths|Truths]]", ""]
    return "\n".join(lines)


def render_hub(by_folder: dict[str, list[tuple[dict, str]]]) -> str:
    total = sum(len(v) for v in by_folder.values())
    accepted = sum(1 for v in by_folder.values() for f, _ in v if f.get("status") == "accepted")
    lines = [
        "# Truths",
        "",
        "Generated by `src/export_truths_to_vault.py`. Do not edit by hand: change the JSON in",
        "`data/knowledge/atomic_facts/` and re-run the export.",
        "",
        f"**{total} truths**: {accepted} accepted, {total - accepted} candidate or other.",
        "",
        "Accepted truths are evidence-backed and reviewed. Candidate truths are sourced but",
        "wait for review. Simulation results and decisions are not truths: see",
        "[[Learnings/Simulation Findings Log|Simulation Findings Log]] and",
        "[[Project/Decisions Log|Decisions Log]].",
        "",
        "## By topic",
        "",
    ]
    for folder in by_folder:
        entries = by_folder[folder]
        n_acc = sum(1 for f, _ in entries if f.get("status") == "accepted")
        lines.append(f"- [[Truths/{folder}/{folder}|{folder}]]: {len(entries)} filed here ({n_acc} accepted)")
    lines += [
        "",
        "Every truth is tagged with what it contributes to (`contributes_to` in the JSON): one or more",
        "topics (the first one picks its folder), and the species and markets it is about. The tags show",
        "as `#topic/...`, `#species/...` and `#market/...` and as links to the topic,",
        "[[Species/Species|Species]] and [[Markets/Markets|Markets]] hubs. Source, domain, tier and",
        "status are in each note's properties.",
        "",
        "## Related Notes",
        "",
        "- [[Home|Home]]",
        "",
    ]
    return "\n".join(lines)


def build_outputs() -> dict[Path, str]:
    outputs: dict[Path, str] = {}
    by_folder: dict[str, list[tuple[dict, str]]] = {folder: [] for folder in TOPICS.values()}
    also_by_folder: dict[str, list[tuple[dict, str]]] = {folder: [] for folder in TOPICS.values()}
    problems = [p for fact, _ in load_facts() for p in tag_problems(fact)]
    if problems:
        raise SystemExit("Untagged or wrongly tagged truths (run python src/truth_tags.py --fill):\n" + "\n".join(problems))
    for fact, path in load_facts():
        folder = domain_folder(fact)
        title = note_title(fact)
        by_folder[folder].append((fact, title))
        for topic in (tags_of(fact).get("topics") or [])[1:]:
            also_by_folder[TOPICS[topic]].append((fact, title))
        outputs[TRUTHS_ROOT / folder / f"{title}.md"] = render_truth(fact, path)
    for folder in TOPICS.values():
        outputs[TRUTHS_ROOT / folder / f"{folder}.md"] = render_domain_index(folder, by_folder[folder], also_by_folder[folder])
    outputs[TRUTHS_ROOT / "Truths.md"] = render_hub(by_folder)
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description="Export atomic facts as one Obsidian note per truth.")
    parser.add_argument("--dry-run", action="store_true", help="List what would change without writing.")
    args = parser.parse_args()

    outputs = build_outputs()
    existing = set(TRUTHS_ROOT.rglob("*.md")) if TRUTHS_ROOT.exists() else set()
    stale = sorted(existing - set(outputs))
    changed = [p for p, text in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != text]

    if not args.dry_run:
        for path in changed:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(outputs[path], encoding="utf-8")
        for path in stale:
            path.unlink()

    print(json.dumps({
        "mode": "dry_run" if args.dry_run else "apply",
        "notes_total": len(outputs),
        "notes_written" if not args.dry_run else "notes_to_write": len(changed),
        "stale_notes_removed" if not args.dry_run else "stale_notes_to_remove": [str(p.relative_to(VAULT_ROOT)) for p in stale],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
