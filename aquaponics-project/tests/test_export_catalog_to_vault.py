import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import export_catalog_to_vault as exporter  # noqa: E402


class ExportCatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(exporter.CATALOG_PATH.read_text(encoding="utf-8"))

    def test_every_part_and_running_input_is_listed(self):
        note = exporter.render_catalog_note(self.catalog)
        for part in self.catalog["components"]:
            self.assertIn(f"`{part['component_id']}`", note)
        running = exporter.render_running_note(self.catalog)
        for item in self.catalog["running_inputs"]:
            self.assertIn(f"`{item['input_id']}`", running)

    def test_missing_values_say_not_recorded(self):
        part = {"component_id": "x", "role": "pump", "region": "india", "name": "X"}
        note = exporter.render_catalog_note({"components": [part]})
        self.assertIn("| X (`x`) | india | not recorded | not recorded | not recorded |", note)

    def test_range_formatting_keeps_small_prices(self):
        self.assertEqual(exporter.fmt_range({"low": 0.00052, "high": 0.00052}), "0.00052")
        self.assertEqual(exporter.fmt_range({"low": 2, "high": 3.5}, "EUR", "m2"), "EUR 2 to 3.50 per unit (m2)")

    def test_vault_notes_are_in_sync(self):
        rendered = {
            exporter.CATALOG_NOTE_PATH: exporter.render_catalog_note(self.catalog),
            exporter.RUNNING_NOTE_PATH: exporter.render_running_note(self.catalog),
            exporter.COMPONENTS_HUB_PATH: exporter.render_components_hub(self.catalog),
        }
        for path, text in rendered.items():
            self.assertEqual(path.read_text(encoding="utf-8"), text,
                             f"{path.name} is stale: run python src/export_catalog_to_vault.py")


if __name__ == "__main__":
    unittest.main()
