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

    def test_concept_is_required_and_known(self):
        base = {"topics": ["ph-alkalinity"], "species": [], "markets": [], "tag_basis": "reviewed"}
        self.assertIn("X: no concept", truth_tags.tag_problems({"fact_id": "X", "contributes_to": dict(base)}))
        problems = truth_tags.tag_problems({"fact_id": "X", "contributes_to": dict(base, concepts=["moon-ph"])})
        self.assertEqual(problems, ["X: unknown concept 'moon-ph'"])
        self.assertEqual(truth_tags.tag_problems({"fact_id": "X", "contributes_to": dict(base, concepts=["ph-operating-range"])}), [])

    def test_every_concept_has_a_known_topic_and_is_used(self):
        used = set()
        for path in truth_tags.fact_files():
            import json
            for fact in json.loads(path.read_text(encoding="utf-8")).get("facts", []):
                used |= set(truth_tags.tags_of(fact).get("concepts") or [])
        for slug, (_, topic) in truth_tags.CONCEPTS.items():
            self.assertIn(topic, truth_tags.TOPICS, slug)
            self.assertIn(slug, used, f"concept {slug} has no truths")

    def test_evidence_fields_are_checked_when_present(self):
        self.assertEqual(truth_tags.evidence_field_problems({"fact_id": "X"}), [])
        good = {"fact_id": "X", "rank": "preferred", "qualifiers": {"temperature_c": "26-30"},
                "certainty": {"level": "moderate", "downgrades": [{"reason": "imprecision", "note": "one trial"}]}}
        self.assertEqual(truth_tags.evidence_field_problems(good), [])
        bad = {"fact_id": "X", "rank": "best", "qualifiers": {"colour": "red"},
               "certainty": {"level": "medium", "downgrades": ["bad_luck"]}}
        self.assertEqual(len(truth_tags.evidence_field_problems(bad)), 4)

    def test_suggestion_never_guesses_concepts(self):
        self.assertEqual(truth_tags.suggest_tags({"fact_id": "PHB_0099", "statement": "pH fell."})["concepts"], [])

    def test_suggestion_uses_prefix_then_keywords(self):
        tags = truth_tags.suggest_tags({"fact_id": "FISH_0099", "statement": "Tilapia in Karnataka need pH above 6."})
        self.assertEqual(tags["topics"][0], "fish-growth-feed")
        self.assertIn("ph-alkalinity", tags["topics"])
        self.assertEqual(tags["species"], ["tilapia"])
        self.assertEqual(tags["markets"], ["india"])
        self.assertEqual(tags["tag_basis"], "keyword_rule")

    def test_species_vocabulary_comes_from_the_catalog(self):
        """A new fish or crop is a catalog entry, not a code change (vault_name, tag_keywords)."""
        import json
        catalog = json.loads(truth_tags.SPECIES_CATALOG.read_text(encoding="utf-8"))
        self.assertEqual(set(truth_tags.SPECIES), {e["species_key"] for e in catalog["fish"] + catalog["plants"]})
        self.assertIn("common_carp", truth_tags.FISH_SPECIES)
        self.assertIn("coriander", truth_tags.PLANT_SPECIES)
        tags = truth_tags.suggest_tags({"fact_id": "X_1", "statement": "Common carp FCR was 1.5 on fish feed."})
        self.assertEqual(tags["species"], ["common_carp"])
        self.assertIn("fish-growth-feed", tags["topics"])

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
