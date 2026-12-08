"""Tool-adoption trigger check: counts, status rule, and the note lists every trigger."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTE = ROOT / "knowledge-vault" / "Project" / "Tool Triggers.md"

spec = importlib.util.spec_from_file_location("check_tool_triggers", ROOT / "scripts" / "check_tool_triggers.py")
ctt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ctt)


class StatusTests(unittest.TestCase):
    def test_status_bands(self):
        self.assertEqual(ctt.status(500, 500), "met")
        self.assertEqual(ctt.status(400, 500), "near")
        self.assertEqual(ctt.status(399, 500), "not met")


class CountTests(unittest.TestCase):
    def test_counts_match_the_catalogs(self):
        result = ctt.check()
        values = {r["id"]: r["value"] for r in result["counted"]}
        self.assertEqual(set(values), set(ctt.COUNTED))
        self.assertGreaterEqual(values["T3_crops"], 2)  # basil and lettuce at least
        self.assertGreaterEqual(values["T3_fish"], 1)  # tilapia at least
        self.assertGreater(values["T1_sources"], 0)
        self.assertIn("judgement", result["threshold_basis"])


class NoteTests(unittest.TestCase):
    def test_note_names_every_trigger_and_threshold(self):
        text = NOTE.read_text(encoding="utf-8")
        for key in list(ctt.COUNTED) + list(ctt.ASKED):
            self.assertIn(key.split("_")[0] + " ", text, key)
        for _, limit in ctt.COUNTED.values():
            self.assertIn(str(limit), text)
        self.assertIn("scripts/check_tool_triggers.py", text)


if __name__ == "__main__":
    unittest.main()
