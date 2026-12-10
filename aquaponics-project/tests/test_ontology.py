import copy
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import export_ontology  # noqa: E402
import ontology  # noqa: E402


class OntologyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.onto = ontology.load()

    def test_ontology_and_data_agree(self):
        """Every type, relation, concept and checked record is consistent. Run python src/ontology.py for the list."""
        self.assertEqual(ontology.check(self.onto), [])

    def test_unknown_relation_end_fails(self):
        onto = copy.deepcopy(self.onto)
        onto["relations"].append({"id": "x_eats_y", "from": "fish_species", "to": "no_such_type", "label": "eats"})
        self.assertTrue(any("no_such_type" in p for p in ontology.check(onto)))

    def test_unknown_concept_fails(self):
        onto = copy.deepcopy(self.onto)
        onto["types"]["nitrate"]["concepts"] = ["no-such-concept"]
        self.assertTrue(any("no-such-concept" in p for p in ontology.check(onto)))

    def test_missing_record_field_fails(self):
        types = copy.deepcopy(self.onto["types"])
        types["fish_species"]["record_check"]["required_fields"].append("no_such_field")
        self.assertTrue(any("no_such_field" in p for p in ontology.check_records(types)))

    def test_every_component_category_has_a_type(self):
        types = copy.deepcopy(self.onto["types"])
        del types["fish_tank"]
        self.assertTrue(any("category 'fish_tank'" in p for p in ontology.check_records(types)))

    def test_reference_species_have_every_field(self):
        """Tilapia, basil and lettuce run end to end, so the template must find all their fields."""
        report = ontology.species_report(self.onto)
        for key in ("tilapia", "basil", "lettuce"):
            self.assertEqual(report[key]["card_missing"] + report[key]["run_missing"], [], key)

    def test_every_catalog_species_has_card_fields(self):
        """A species in the catalog needs all card fields (sizing, scientific name, legal row, prices)."""
        report = ontology.species_report(self.onto)
        self.assertEqual({k: r["card_missing"] for k, r in report.items() if r["card_missing"]}, {})

    def test_generated_outputs_are_current(self):
        """Run python src/export_ontology.py after an ontology or species-catalog change."""
        for path, text in export_ontology.build_outputs(self.onto).items():
            self.assertTrue(path.exists(), path)
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"stale: {path}")

    def test_owl_has_every_type_and_relation(self):
        ttl = export_ontology.render_ttl(self.onto)
        for tid in self.onto["types"]:
            self.assertIn(f"aq:{export_ontology.class_name(tid)} a owl:Class", ttl)
        for rel in self.onto["relations"]:
            self.assertIn(f"aq:{export_ontology.prop_name(rel['id'])} a owl:ObjectProperty", ttl)


if __name__ == "__main__":
    unittest.main()
