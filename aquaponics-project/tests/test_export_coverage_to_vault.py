import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import export_coverage_to_vault as exporter  # noqa: E402
from export_truths_to_vault import load_facts  # noqa: E402


class ExportCoverageTests(unittest.TestCase):
    def setUp(self):
        self.facts = [f for f, _ in load_facts()]

    def test_every_thin_node_has_a_reason(self):
        """A topic, concept, species or market with under 3 truths, or an empty April file, says why.
        Fix by adding a reason to THIN_REASONS in src/export_coverage_to_vault.py."""
        missing = [k for k in exporter.thin_nodes(self.facts) if k not in exporter.THIN_REASONS]
        self.assertEqual(missing, [])

    def test_no_stale_reasons(self):
        """A reason for a node that is no longer thin should be removed."""
        thin = set(exporter.thin_nodes(self.facts))
        self.assertEqual([k for k in exporter.THIN_REASONS if k not in thin], [])

    def test_note_lists_every_concept(self):
        text = exporter.render(self.facts)
        for name, _ in exporter.CONCEPTS.values():
            self.assertIn(f"[[Concepts/{name}\\|{name}]]", text)


if __name__ == "__main__":
    unittest.main()
