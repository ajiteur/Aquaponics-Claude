import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import truth_tags  # noqa: E402


class TruthTagsTests(unittest.TestCase):
    def test_every_truth_has_valid_tags(self):
        """Every truth says what it contributes to (AGENTS.md 6A). Fix with: python src/truth_tags.py --fill"""
        self.assertEqual(truth_tags.check_all(), [])

    def test_missing_or_unknown_tags_are_reported(self):
        self.assertEqual(truth_tags.tag_problems({"fact_id": "X"}), ["X: no contributes_to"])
        problems = truth_tags.tag_problems({"fact_id": "X", "contributes_to": {
            "topics": ["moon"], "species": ["koi"], "markets": [], "tag_basis": "keyword_rule"}})
        self.assertIn("X: unknown topic 'moon'", problems)
        self.assertIn("X: unknown species 'koi'", problems)

    def test_suggestion_uses_prefix_then_keywords(self):
        tags = truth_tags.suggest_tags({"fact_id": "FISH_0099", "statement": "Tilapia in Karnataka need pH above 6."})
        self.assertEqual(tags["topics"][0], "fish-growth-feed")
        self.assertIn("ph-alkalinity", tags["topics"])
        self.assertEqual(tags["species"], ["tilapia"])
        self.assertEqual(tags["markets"], ["india"])
        self.assertEqual(tags["tag_basis"], "keyword_rule")

    def test_every_findings_log_entry_is_tagged(self):
        """Each dated Simulation Findings Log entry has a Tags: line in the truth vocabulary."""
        log = PROJECT_ROOT / "knowledge-vault" / "Learnings" / "Simulation Findings Log.md"
        lines = log.read_text(encoding="utf-8").splitlines()
        vocab = ({f"#topic/{t}" for t in truth_tags.TOPICS} | {f"#species/{s}" for s in truth_tags.SPECIES}
                 | {f"#market/{m}" for m in truth_tags.MARKETS})
        for i, line in enumerate(lines):
            if not line.startswith("## 20"):
                continue
            tag_line = next((l for l in lines[i + 1:i + 4] if l.startswith("Tags: ")), None)
            self.assertIsNotNone(tag_line, f"no Tags: line under {line!r}")
            tags = tag_line[len("Tags: "):].split()
            self.assertTrue(any(t.startswith("#topic/") for t in tags), f"no topic under {line!r}")
            self.assertEqual([t for t in tags if t not in vocab], [], line)


if __name__ == "__main__":
    unittest.main()
