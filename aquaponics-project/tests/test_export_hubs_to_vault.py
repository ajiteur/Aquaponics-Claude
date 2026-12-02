import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import export_hubs_to_vault as exporter  # noqa: E402


class ExportHubsTests(unittest.TestCase):
    def test_keyword_match_uses_statement_and_context(self):
        facts = [
            {"fact_id": "A", "statement": "Tilapia grew fast.", "domain": "biology"},
            {"fact_id": "B", "statement": "Price per kg.", "context": {"location": "Bengaluru, Karnataka"}},
            {"fact_id": "C", "statement": "Basil yield.", "context": {"location": "De Bilt, Netherlands"}},
        ]
        self.assertEqual([f["fact_id"] for f in exporter.matching_facts(facts, exporter.SPECIES[0][2])], ["A"])
        india = exporter.MARKETS[1][2]
        self.assertEqual([f["fact_id"] for f in exporter.matching_facts(facts, india)], ["B"])

    def test_hub_links_point_to_existing_truth_notes(self):
        outputs = exporter.build_outputs()
        vault = exporter.VAULT_ROOT
        for text in outputs.values():
            for line in text.splitlines():
                if line.startswith("- [[Truths/"):
                    target = line[4:line.index("|")]
                    self.assertTrue((vault / f"{target}.md").exists(), target)

    def test_every_hub_is_written(self):
        names = {p.name for p in exporter.build_outputs()}
        self.assertEqual(names, {"Tilapia.md", "Basil.md", "Lettuce.md", "Species.md",
                                 "Netherlands.md", "India.md", "Markets.md"})

if __name__ == "__main__":
    unittest.main()
