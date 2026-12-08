"""Zotero export: one BibTeX entry per counted source, keyed by the repo source_id."""
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ezs = load("export_sources_to_zotero")
ctt = load("check_tool_triggers")


class ExportTests(unittest.TestCase):
    def test_one_entry_per_counted_source(self):
        sources = ezs.gather()
        counted = {r["id"]: r["value"] for r in ctt.check()["counted"]}["T1_sources"]
        self.assertEqual(len(sources), counted)
        text = "".join(ezs.entry(sid, sources[sid]) for sid in sorted(sources))
        keys = re.findall(r"^@misc\{([^,]+),", text, flags=re.M)
        self.assertEqual(keys, [ezs.cite_key(sid) for sid in sorted(sources)])
        self.assertEqual(len(set(keys)), len(keys))

    def test_missing_citation_is_marked_not_guessed(self):
        text = ezs.entry("x_2020", {"tiers": set(), "types": set()})
        self.assertIn("title = {{x\\_2020}}", text)
        self.assertIn("repo\\_no\\_citation", text)
        self.assertNotIn("url", text)

    def test_bad_source_id_gets_a_safe_key(self):
        text = ezs.entry("pack_x (UC Davis)", {"tiers": set(), "types": set(), "citation": "C"})
        self.assertTrue(text.startswith("@misc{pack_x_UC_Davis,"))
        self.assertIn("repo\\_bad\\_source\\_id", text)

    def test_special_characters_are_escaped(self):
        text = ezs.entry("a", {"tiers": set(), "types": set(), "citation": "A & B {x} 50%"})
        self.assertIn("A \\& B \\{x\\} 50\\%", text)


if __name__ == "__main__":
    unittest.main()
