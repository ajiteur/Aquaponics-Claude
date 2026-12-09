"""Species legal status by market: a filter that runs before cost and price ranking.

Candidate register, pending review (Approval Batch 056): data/knowledge/regulatory/species_legal_status_v0.json.

    legal_status(species, region)   strictest status over the jurisdiction chain (state -> country -> EU)
    split_pairs(pairs, region)      drop (crop, fish) pairs where either species is banned; flag the rest

A market plugs in through data only: a jurisdiction, its parent and a region_map entry. Rows of a parent apply to
each child unless the child has its own row. 'unknown' (not checked) is flagged, never read as allowed.

Read from official texts where possible; not legal advice.
"""
from __future__ import annotations

import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REGISTER_PATH = PROJECT_ROOT / "data" / "knowledge" / "regulatory" / "species_legal_status_v0.json"
SPECIES_CATALOG = PROJECT_ROOT / "data" / "catalog" / "species_sizing_v0.json"


def load_register(path: Path = REGISTER_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def species_kind(species: str, register: dict, catalog_path: Path = SPECIES_CATALOG) -> str | None:
    """'fish' or 'plant', from the register's species list or the species catalog."""
    own = register.get("species", {}).get(species)
    if isinstance(own, dict) and own.get("kind"):
        return own["kind"]
    cat = json.loads(catalog_path.read_text(encoding="utf-8"))
    for kind, key in (("fish", "fish"), ("plant", "plants")):
        if any(s.get("species_key") == species for s in cat.get(key, [])):
            return kind
    return None


def jurisdiction_chain(region: str, register: dict) -> list[str]:
    """Jurisdiction ids from the most local to the widest, e.g. karnataka -> [IN-KA, IN]. Empty for a region the
    register does not map: legal_status then reports 'unknown', so a new market is never read as 'no rules'."""
    jur = register["jurisdictions"]
    start = register["region_map"].get(region, region if region in jur else None)
    chain = []
    while start:
        chain.append(start)
        start = jur[start].get("parent")
    return chain


def _matches(row: dict, species: str, kind: str | None, activity: str) -> bool:
    if row.get("activity") != activity:
        return False
    if row["species"] == species:
        return True
    return row["species"] == "*" and row.get("kind") == kind and (
        not row.get("applies_to") or species in row["applies_to"])


def legal_status(species: str, region: str, activity: str = "culture", register: dict | None = None) -> dict:
    """Strictest status over the chain. A level with no matching row is 'not checked' there; the result is
    'unknown' only when no level has a row."""
    register = register or load_register()
    ranks = {k: v["rank"] for k, v in register["status_vocabulary"].items() if not k.startswith("_")}
    kind = species_kind(species, register)
    chain = jurisdiction_chain(region, register)
    rows, not_checked = [], ([] if chain else [region])
    for j in chain:
        found = [r for r in register["entries"] if r["jurisdiction"] == j and _matches(r, species, kind, activity)]
        if found:
            rows += found
        else:
            not_checked.append(j)
    status = max((r["status"] for r in rows), key=lambda s: ranks[s], default="unknown")
    vocab = register["status_vocabulary"][status]
    return {"species": species, "region": region, "activity": activity, "status": status, "label": vocab["label"],
            "filter": vocab["filter"], "chain": chain, "not_checked": not_checked,
            "rules": [{"jurisdiction": r["jurisdiction"], "status": r["status"], "rule": r["rule"],
                       "conditions": r.get("conditions", []), "truth_ids": r.get("truth_ids", []),
                       "confidence": r.get("confidence"), "recheck_by": r.get("recheck_by")} for r in rows]}


def split_pairs(pairs: list[tuple], region: str, register: dict | None = None) -> tuple[list[tuple], list[dict]]:
    """pairs: (crop, ..., fish) tuples (crop first, fish last). Returns (kept pairs with a legal block appended,
    excluded pairs with the reason). A pair is excluded when the crop or the fish is banned in the region."""
    register = register or load_register()
    kept, excluded = [], []
    for pair in pairs:
        crop, fish = pair[0], pair[-1]
        legal = {"crop": legal_status(crop, region, register=register),
                 "fish": legal_status(fish, region, register=register) if fish else None}
        banned = [v for v in legal.values() if v and v["filter"] == "drop"]
        if banned:
            excluded.append({"crop": crop, "fish": fish, "region": region,
                             "reason": "; ".join(f"{b['species']} {b['label'].lower()} in {b['chain'][0]}: "
                                                 f"{b['rules'][0]['rule']}" for b in banned),
                             "truth_ids": sorted({t for b in banned for r in b["rules"] for t in r["truth_ids"]})})
        else:
            kept.append((*pair, legal))
    return kept, excluded


def flag_text(legal: dict | None) -> str:
    """One line for a summary: status, where it was not checked."""
    if not legal:
        return "n/a"
    text = legal["label"]
    if legal["not_checked"] and legal["status"] != "unknown":
        text += f" (not checked at {', '.join(legal['not_checked'])})"
    return text
