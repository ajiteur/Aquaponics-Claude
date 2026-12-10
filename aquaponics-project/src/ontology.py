"""Load and check the project ontology (data/knowledge/ontology/*.yaml).

The ontology says which kinds of things exist (types), how they link (relations), where
their records live, and which fields a new species needs (species template). The files
hold a JSON body (valid YAML 1.2), so this module needs only the standard library.
harvest_saleability.yaml is a separate vocabulary file in full YAML and is not read here.

Usage:
    python src/ontology.py --where fish_species   # where the records of a type live, and its links
    python src/ontology.py --species              # species template report (card / run fields)
"""

from __future__ import annotations

import argparse
import glob
import json
from pathlib import Path

import species_legal
from truth_tags import CONCEPTS

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY_DIR = PROJECT_ROOT / "data" / "knowledge" / "ontology"
ONTOLOGY_FILES = ["organisms", "chemicals", "processes", "infrastructure", "operations", "economics", "risks", "knowledge"]
SPECIES_CATALOG = PROJECT_ROOT / "data" / "catalog" / "species_sizing_v0.json"
LEGAL_REGISTER = PROJECT_ROOT / "data" / "knowledge" / "regulatory" / "species_legal_status_v0.json"
COMPONENTS = PROJECT_ROOT / "data" / "catalog" / "components_v0.json"
MODELS_DIR = PROJECT_ROOT / "data" / "knowledge" / "models"


def read_file(name: str, directory: Path = ONTOLOGY_DIR) -> dict:
    text = (directory / f"{name}.yaml").read_text(encoding="utf-8")
    body = "\n".join(line for line in text.splitlines() if not line.startswith("#"))
    return json.loads(body)


def load(directory: Path = ONTOLOGY_DIR) -> dict:
    """Return {"files": {name: doc}, "types": {id: type + "file"}, "relations": [rel + "file"]}."""
    files = {name: read_file(name, directory) for name in ONTOLOGY_FILES}
    types, relations = {}, []
    for name, doc in files.items():
        for tid, t in doc.get("types", {}).items():
            types[tid] = {**t, "file": name}
        relations += [{**r, "file": name} for r in doc.get("relations", [])]
    return {"files": files, "types": types, "relations": relations}


def _path_exists(ref: str) -> bool:
    path = ref.split("#")[0]
    return bool(glob.glob(str(PROJECT_ROOT / path)))


def _list_at(doc, dotted: str):
    for part in dotted.split("."):
        doc = doc[part]
    return doc


def check(onto: dict | None = None) -> list[str]:
    """Return a list of problems; empty means the ontology and the data agree."""
    onto = onto or load()
    types, problems = onto["types"], []
    seen_rel = set()
    for name, doc in onto["files"].items():
        if doc.get("ontology_file") != name:
            problems.append(f"{name}.yaml: ontology_file is {doc.get('ontology_file')!r}")
    for tid, t in types.items():
        for key in ("label", "definition"):
            if not t.get(key):
                problems.append(f"type {tid}: no {key}")
        if t.get("parent") and t["parent"] not in types:
            problems.append(f"type {tid}: unknown parent {t['parent']!r}")
        problems += [f"type {tid}: unknown concept {c!r}" for c in t.get("concepts", []) if c not in CONCEPTS]
        problems += [f"type {tid}: records_in path not found {p!r}" for p in t.get("records_in", []) if not _path_exists(p)]
        agrovoc = t.get("agrovoc")
        if agrovoc and not agrovoc.startswith("http://aims.fao.org/aos/agrovoc/c_"):
            problems.append(f"type {tid}: agrovoc is not an AGROVOC concept URI")
    for r in onto["relations"]:
        if r["id"] in seen_rel:
            problems.append(f"relation {r['id']}: duplicate id")
        seen_rel.add(r["id"])
        for end in ("from", "to"):
            if r[end] not in types:
                problems.append(f"relation {r['id']}: unknown {end} type {r[end]!r}")
        if r.get("process") and r["process"] not in types:
            problems.append(f"relation {r['id']}: unknown process {r['process']!r}")
        problems += [f"relation {r['id']}: unknown concept {c!r}" for c in r.get("concepts", []) if c not in CONCEPTS]
    mapped = {c for t in types.values() for c in t.get("concepts", [])}
    problems += [f"concept {c!r} maps to no type" for c in CONCEPTS if c not in mapped]
    problems += check_records(types)
    return problems


def check_records(types: dict) -> list[str]:
    """Check the data records that a type's record_check names."""
    problems = []
    categories = {t["catalog_category"]: tid for tid, t in types.items() if t.get("catalog_category")}
    for tid, t in types.items():
        rc = t.get("record_check")
        if not rc:
            continue
        doc = json.loads((PROJECT_ROOT / rc["file"]).read_text(encoding="utf-8"))
        for i, rec in enumerate(_list_at(doc, rc["list_path"])):
            rid = rec.get(rc["id_field"], f"#{i}")
            missing = [f for f in rc["required_fields"] if f not in rec]
            if missing:
                problems.append(f"{tid} record {rid}: missing {', '.join(missing)}")
            if rc.get("category_field") and rec.get(rc["category_field"]) not in categories:
                problems.append(f"{tid} record {rid}: category {rec.get(rc['category_field'])!r} has no ontology type")
            for field, vocab_key in rc.get("enum_from", {}).items():
                if rec.get(field) not in doc[vocab_key]:
                    problems.append(f"{tid} record {rid}: {field} {rec.get(field)!r} not in {vocab_key}")
            if rc.get("countermeasure_terms_from"):
                terms = doc[rc["countermeasure_terms_from"]]
                bad = [c.get("term") for c in rec.get("countermeasures", []) if c.get("term") not in terms]
                if bad:
                    problems.append(f"{tid} record {rid}: countermeasure terms {bad} not in {rc['countermeasure_terms_from']}")
    return problems


# ---------------------------------------------------------------- species template

def _price_records() -> list[dict]:
    records = list(json.loads(COMPONENTS.read_text(encoding="utf-8"))["running_inputs"])
    for path in sorted(glob.glob(str(PROJECT_ROOT / "data" / "catalog" / "candidates_batch_*_v0.jsonl"))):
        records += [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    return records


def _profile(kind: str, key: str) -> dict | None:
    path = PROJECT_ROOT / "data" / "knowledge" / "species" / kind / f"{key}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _has_path(doc: dict | None, dotted: str) -> bool:
    for part in dotted.split("."):
        if not isinstance(doc, dict) or doc.get(part) in (None, "", [], {}):
            return False
        doc = doc[part]
    return True


def species_report(onto: dict | None = None) -> dict:
    """Return {species_key: {"kind", "card_missing": [...], "run_missing": [...]}} for every catalog species."""
    onto = onto or load()
    template = onto["files"]["organisms"]["species_template"]
    catalog = json.loads(SPECIES_CATALOG.read_text(encoding="utf-8"))
    legal = json.loads(LEGAL_REGISTER.read_text(encoding="utf-8"))
    prices = _price_records()
    models = {p.name: p.read_text(encoding="utf-8") for p in MODELS_DIR.glob("*.json")}
    report = {}
    for kind in ("fish", "plants"):
        for entry in catalog[kind]:
            key = entry["species_key"]
            profile = _profile(kind, key)
            row = {"kind": kind, "card_missing": [], "run_missing": []}
            for item in template[kind]:
                method, _, arg = item["check"].partition(":")
                if method == "sizing":
                    ok = all(f in (entry.get("sizing") or {}) for f in arg.split(","))
                elif method == "sizing_flag":
                    ok = entry.get(arg) is True
                elif method == "legal_species":
                    ok = bool((legal["species"].get(key) or {}).get(arg))
                elif method == "legal_entries":
                    legal_kind = "fish" if kind == "fish" else "plant"
                    ok = any(species_legal._matches(e, key, legal_kind, e.get("activity")) for e in legal["entries"])
                elif method == "price":
                    words = arg.split(",")
                    ok = any((r.get("species") == key or r.get("input_id", "").startswith(key + "_"))
                             and any(w in r.get("input_id", "") for w in words) for r in prices)
                elif method == "model_mentions":
                    ok = f'"{key}"' in models.get(arg, "")
                elif method == "profile":
                    ok = all(_has_path(profile, p) for p in arg.split(","))
                else:
                    raise ValueError(f"unknown template check {item['check']!r}")
                if not ok:
                    row[f"{item['level']}_missing"].append(item["field"])
            report[key] = row
    return report


def where(type_id: str, onto: dict | None = None) -> str:
    onto = onto or load()
    t = onto["types"][type_id]
    lines = [f"{type_id}: {t['label']} ({t['file']}.yaml)", f"  {t['definition']}"]
    lines += [f"  records: {p}" for p in t.get("records_in", [])]
    for r in onto["relations"]:
        if r["from"] == type_id:
            lines.append(f"  -> {r['label']} {r['to']}")
        if r["to"] == type_id:
            lines.append(f"  <- {r['from']} {r['label']}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--where", metavar="TYPE")
    parser.add_argument("--species", action="store_true")
    args = parser.parse_args()
    onto = load()
    if args.where:
        print(where(args.where, onto))
    elif args.species:
        for key, row in species_report(onto).items():
            print(f"{key:12} {row['kind']:6} card missing: {', '.join(row['card_missing']) or '-'} | run missing: {', '.join(row['run_missing']) or '-'}")
    else:
        problems = check(onto)
        print("\n".join(problems) if problems else f"ontology OK: {len(onto['types'])} types, {len(onto['relations'])} relations")
        raise SystemExit(1 if problems else 0)


if __name__ == "__main__":
    main()
