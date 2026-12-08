"""Zotero sync: dedupe by key or title, and item shape. No network."""
import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
spec = importlib.util.spec_from_file_location("sync_sources_to_zotero", ROOT / "scripts" / "sync_sources_to_zotero.py")
szs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(szs)


class SyncTests(unittest.TestCase):
    def test_known_reads_extra_field_and_title(self):
        items = [{"data": {"extra": "Citation Key: a_2020\nother", "title": "Some Title"}},
                 {"data": {"citationKey": "b_2021", "title": ""}}]
        keys, titles = szs.known(items)
        self.assertEqual(keys, {"a_2020", "b_2021"})
        self.assertEqual(titles, {"some title"})

    def test_item_pins_the_key_and_keeps_gaps_missing(self):
        item = szs.to_item("x (Y)", {"tiers": {"tier_2"}, "types": set()}, "COLL")
        self.assertEqual(item["extra"], "Citation Key: x_Y")
        self.assertEqual(item["title"], "x (Y)")
        self.assertEqual(item["url"], "")
        self.assertEqual(item["collections"], ["COLL"])
        self.assertEqual([t["tag"] for t in item["tags"]], ["tier_2", "repo_no_citation", "repo_bad_source_id"])

    def test_missing_credentials_stop_the_run(self):
        import os
        saved = {k: os.environ.pop(k, None) for k in ("ZOTERO_USER_ID", "ZOTERO_API_KEY")}
        try:
            sys.argv = ["x"]
            self.assertEqual(szs.main(), 2)
        finally:
            for k, v in saved.items():
                if v is not None:
                    os.environ[k] = v


if __name__ == "__main__":
    unittest.main()
