"""Export every source the repo cites to one BibTeX file for import into Zotero.

The repo stays the source of truth. Zotero is a reading and citing copy. Each entry key
is the repo source_id, so a Zotero citation key matches the id in the truths. The file
holds only what the repo records (citation, url, tier, type, read date). A missing field
stays missing: an entry with no citation gets the source_id as its title and a note.

Usage:
    python scripts/export_sources_to_zotero.py [--out PATH] [--new-since OLD.bib]
--new-since writes only the sources whose key is not in OLD.bib (the last import), so a
re-import adds new sources and makes no duplicates.
Default output: zotero/Aquaponics-Claude.bib (the file name becomes the collection name).
Install the Better BibTeX plugin in Zotero BEFORE the import. Only its importer keeps the
keys; the plain Zotero import lets Better BibTeX make new keys (seen 2026-12-08).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from export_registers_to_vault import collect_sources  # noqa: E402
from export_truths_to_vault import load_facts  # noqa: E402

CATALOG_DIR = PROJECT_ROOT / "data" / "catalog"
DEFAULT_OUT = PROJECT_ROOT / "zotero" / "Aquaponics-Claude.bib"


def gather() -> dict[str, dict]:
    """source_id -> {citation, url, tiers, types, read_date}, from truths and catalogs."""
    facts = load_facts()
    out: dict[str, dict] = {}
    for source_id, info in collect_sources(facts).items():
        out[source_id] = {"tiers": set(info["tiers"]), "types": set(info["types"])}
    for fact, _ in facts:
        meta = fact.get("source_metadata") or {}
        item = out.get(meta.get("source_id"))
        if item is None:
            continue
        for key in ("citation", "url"):
            if meta.get(key) and not item.get(key):
                item[key] = meta[key]
    for path in sorted(CATALOG_DIR.glob("*.json")):
        sources = json.loads(path.read_text(encoding="utf-8")).get("sources")
        if not isinstance(sources, dict):
            continue
        for source_id, meta in sources.items():
            item = out.setdefault(source_id, {"tiers": set(), "types": set()})
            meta = meta if isinstance(meta, dict) else {}
            if meta.get("source_tier"):
                item["tiers"].add(meta["source_tier"])
            for key in ("citation", "url", "read_date"):
                if meta.get(key) and not item.get(key):
                    item[key] = meta[key]
    return out


def escape(text: str) -> str:
    """Escape BibTeX special characters; keep plain text readable in Zotero."""
    for char in ("\\", "{", "}"):
        text = text.replace(char, "\\" + char)
    for char in ("&", "%", "$", "#", "_"):
        text = text.replace(char, "\\" + char)
    return " ".join(text.split())


def cite_key(source_id: str) -> str:
    """BibTeX-safe key. Characters a key cannot hold become underscores."""
    return re.sub(r"[^A-Za-z0-9_.:-]+", "_", source_id).strip("_")


def entry(source_id: str, item: dict) -> str:
    title = item.get("citation") or source_id
    tags = sorted(item["tiers"]) + sorted(item["types"])
    notes = []
    if not item.get("citation"):
        notes.append("No citation recorded in the repo; title is the repo source_id.")
        tags.append("repo_no_citation")
    if cite_key(source_id) != source_id:
        notes.append(f"Repo source_id is '{source_id}'; the key replaces characters a key cannot hold.")
        tags.append("repo_bad_source_id")
    fields = [("title", "{{" + escape(title) + "}}")]  # double braces keep the case
    if item.get("url"):
        fields.append(("url", "{" + item["url"] + "}"))
    if item.get("read_date"):
        fields.append(("urldate", "{" + item["read_date"] + "}"))
    if tags:
        fields.append(("keywords", "{" + escape(", ".join(tags)) + "}"))
    if notes:
        fields.append(("note", "{" + escape(" ".join(notes)) + "}"))
    body = ",\n".join(f"  {name} = {value}" for name, value in fields)
    return f"@misc{{{cite_key(source_id)},\n{body}\n}}\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--new-since", type=Path, help="last imported .bib; skip its keys")
    args = parser.parse_args()
    sources = gather()
    if args.new_since:
        old = set(re.findall(r"^@\w+\{([^,]+),", args.new_since.read_text(encoding="utf-8"), flags=re.M))
        sources = {sid: item for sid, item in sources.items() if cite_key(sid) not in old}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(entry(sid, sources[sid]) for sid in sorted(sources))
    args.out.write_text(text, encoding="utf-8")
    with_citation = sum(1 for s in sources.values() if s.get("citation"))
    with_url = sum(1 for s in sources.values() if s.get("url"))
    print(f"{len(sources)} sources -> {args.out}")
    print(f"  with citation: {with_citation}, with url: {with_url}")
    for sid in sorted(s for s in sources if cite_key(s) != s):
        print(f"  source_id is not a valid key, exported as {cite_key(sid)}: {sid!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
