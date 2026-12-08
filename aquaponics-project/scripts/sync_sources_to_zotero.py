"""Add repo sources that Zotero does not have yet, through the Zotero web API.

Runs weekly in GitHub Actions (.github/workflows/zotero-sync.yml). The repo stays the
source of truth: this script only adds items, and never edits or deletes one. A source is
"already in Zotero" when an item in the collection has its key (Better BibTeX "Citation
Key" in the Extra field, or the citationKey field) or the same title, case ignored.

Needs the environment variables ZOTERO_USER_ID and ZOTERO_API_KEY (a key with library
and write access). Usage:
    python scripts/sync_sources_to_zotero.py [--collection NAME] [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from export_sources_to_zotero import cite_key, gather  # noqa: E402

API = "https://api.zotero.org"
BATCH = 50  # the API takes at most 50 items per write


def request(method: str, path: str, key: str, body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method, headers={
        "Zotero-API-Key": key, "Zotero-API-Version": "3", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8") or "null"), resp.headers


def get_all(path: str, key: str) -> list[dict]:
    out, start = [], 0
    while True:
        sep = "&" if "?" in path else "?"
        page, headers = request("GET", f"{path}{sep}limit=100&start={start}", key)
        out.extend(page)
        start += len(page)
        if not page or start >= int(headers.get("Total-Results", start)):
            return out


def known(items: list[dict]) -> tuple[set[str], set[str]]:
    keys, titles = set(), set()
    for item in items:
        data = item.get("data", {})
        if data.get("citationKey"):
            keys.add(data["citationKey"])
        keys.update(re.findall(r"^Citation Key:\s*(\S+)", data.get("extra", ""), flags=re.M))
        if data.get("title"):
            titles.add(data["title"].strip().lower())
    return keys, titles


def to_item(source_id: str, item: dict, collection: str) -> dict:
    tags = sorted(item["tiers"]) + sorted(item["types"])
    if not item.get("citation"):
        tags.append("repo_no_citation")
    if cite_key(source_id) != source_id:
        tags.append("repo_bad_source_id")
    return {
        "itemType": "document",
        "title": item.get("citation") or source_id,
        "url": item.get("url", ""),
        "accessDate": item.get("read_date", ""),
        "extra": f"Citation Key: {cite_key(source_id)}",
        "tags": [{"tag": t} for t in tags],
        "collections": [collection],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--collection", default="Aquaponics-Claude")
    parser.add_argument("--dry-run", action="store_true", help="list new sources, write nothing")
    args = parser.parse_args()
    user, key = os.environ.get("ZOTERO_USER_ID"), os.environ.get("ZOTERO_API_KEY")
    if not user or not key:
        print("ZOTERO_USER_ID and ZOTERO_API_KEY must be set.")
        return 2
    base = f"/users/{user}"
    collections = get_all(f"{base}/collections", key)
    match = [c["key"] for c in collections if c["data"]["name"] == args.collection]
    if len(match) != 1:
        print(f"Found {len(match)} collections named {args.collection!r}; need exactly 1.")
        return 2
    keys, titles = known(get_all(f"{base}/collections/{match[0]}/items/top?format=json", key))
    sources = gather()
    new = [sid for sid in sorted(sources)
           if cite_key(sid) not in keys
           and (sources[sid].get("citation") or sid).strip().lower() not in titles]
    print(f"{len(sources)} repo sources, {len(new)} not in Zotero.")
    for sid in new:
        print(f"  new: {sid}")
    if args.dry_run or not new:
        return 0
    failed = 0
    for i in range(0, len(new), BATCH):
        body = [to_item(sid, sources[sid], match[0]) for sid in new[i:i + BATCH]]
        result, _ = request("POST", f"{base}/items", key, body)
        failed += len(result.get("failed", {}))
        for index, error in result.get("failed", {}).items():
            print(f"  failed: {new[i + int(index)]}: {error.get('message')}")
    print(f"Added {len(new) - failed}, failed {failed}.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
