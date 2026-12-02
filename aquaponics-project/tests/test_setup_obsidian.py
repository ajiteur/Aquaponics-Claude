import json
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import setup_obsidian  # noqa: E402


class SetupObsidianTests(unittest.TestCase):
    def test_defaults_are_valid_json_and_hide_truths(self):
        graph = json.loads((setup_obsidian.DEFAULTS_DIR / "graph.json").read_text(encoding="utf-8"))
        self.assertEqual(graph["search"], "-tag:#truth")

    def test_copies_missing_files_and_keeps_local_ones_unless_forced(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / ".obsidian"
            first = setup_obsidian.setup(target=target)
            self.assertIn("graph.json", first)
            (target / "graph.json").write_text("{}", encoding="utf-8")
            self.assertEqual(setup_obsidian.setup(target=target), [])
            self.assertEqual((target / "graph.json").read_text(encoding="utf-8"), "{}")
            setup_obsidian.setup(force=True, target=target)
            self.assertNotEqual((target / "graph.json").read_text(encoding="utf-8"), "{}")


if __name__ == "__main__":
    unittest.main()
