import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import export_hubs_to_vault as exporter  # noqa: E402


class ExportHubsTests(unittest.TestCase):
    def test_hubs_list_truths_by_canon_tag(self):
        facts = [
            {"fact_id": "A_1", "statement": "x", "contributes_to": {"topics": ["fish-growth-feed"], "species": ["tilapia"], "markets": []}},
            {"fact_id": "B_1", "statement": "y", "contributes_to": {"topics": ["costs-economics"], "species": [], "markets": ["india"]}},
        ]
        self.assertEqual([f["fact_id"] for f in exporter.tagged_facts(facts, "species", "tilapia")], ["A_1"])
        self.assertEqual([f["fact_id"] for f in exporter.tagged_facts(facts, "markets", "india")], ["B_1"])

    def test_hub_links_point_to_existing_truth_notes(self):
        vault = exporter.VAULT_ROOT
        for text in exporter.build_outputs().values():
            for line in text.splitlines():
                if line.startswith("- [[Truths/"):
                    target = line[4:line.index("|")]
                    self.assertTrue((vault / f"{target}.md").exists(), target)
                elif line.startswith("| [[Truths/"):
                    target = line[4:line.index("\\|")]
                    self.assertTrue((vault / f"{target}.md").exists(), target)

    def test_every_hub_is_written(self):
        names = {p.name for p in exporter.build_outputs() if p.parent.name != "Concepts"}
        self.assertEqual(names, {"Tilapia.md", "Common Carp.md", "Basil.md", "Lettuce.md", "Coriander.md", "Species.md",
                                 "Netherlands.md", "India.md", "Markets.md"})

    def test_one_note_per_concept_with_a_table_row_per_truth(self):
        outputs = exporter.build_outputs()
        concepts = {p.stem: text for p, text in outputs.items() if p.parent.name == "Concepts"}
        expected = {name for name, _ in exporter.CONCEPTS.values()} | {"Concepts"}
        self.assertEqual(set(concepts), expected)
        facts = [{"fact_id": "A_1", "statement": "pH 6.5 | 7", "context": {"system": "raft"},
                  "source_metadata": {"source_tier": "tier_1"}, "confidence": "high", "status": "provisional",
                  "contributes_to": {"topics": ["ph-alkalinity"], "concepts": ["ph-operating-range"]}}]
        note = exporter.render_concept_note("ph-operating-range", "pH Operating Range", "ph-alkalinity", facts)
        row = [l for l in note.splitlines() if l.startswith("| [[Truths/")]
        self.assertEqual(len(row), 1)
        self.assertIn("pH 6.5 / 7", row[0])
        self.assertIn("system: raft", row[0])
        self.assertIn("tier_1", row[0])


if __name__ == "__main__":
    unittest.main()
