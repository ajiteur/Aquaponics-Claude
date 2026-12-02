import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import export_truths_to_vault as exporter  # noqa: E402


class ExportTruthsTests(unittest.TestCase):
    def test_note_title_is_filename_safe(self):
        title = exporter.note_title({"fact_id": "X_1", "statement": "Yield was 2.0 kg/m2: high? [yes]."})
        self.assertEqual(title, "X_1 Yield was 2.0 kg per m2 high yes")

    def test_link_explainers_links_first_mention_only(self):
        out = exporter.link_explainers("pH affects TAN; TAN again.")
        self.assertEqual(out.count("[[Reference/Explainers/TAN|TAN]]"), 1)
        # pH is linked from the pH and Alkalinity hub, not from every truth (one pH centre in the graph)
        self.assertNotIn("Explainers/pH", out)

    def test_every_fact_gets_one_note_and_hub_exists(self):
        outputs = exporter.build_outputs()
        facts = exporter.load_facts()
        truth_notes = [p for p in outputs if p.parent != exporter.TRUTHS_ROOT and p.stem != p.parent.name]
        self.assertEqual(len(truth_notes), len(facts))
        self.assertIn(exporter.TRUTHS_ROOT / "Truths.md", outputs)

    def test_candidate_truth_is_marked(self):
        fact = {"fact_id": "T_1", "statement": "x", "domain": "biology", "status": "provisional",
                "provisional_reason": "candidate_pending_user_review"}
        candidate = exporter.render_truth(fact, exporter.FACTS_DIR / "example.json")
        self.assertIn('status: "provisional"', candidate)
        self.assertIn("**Candidate truth.**", candidate)

    def test_reliability_is_shown_and_gaps_are_visible(self):
        fact = {"fact_id": "T_2", "statement": "x", "domain": "biology", "status": "provisional",
                "confidence": "medium",
                "source_metadata": {"source_id": "s1", "source_tier": "tier_1"},
                "review_metadata": {"source_gate": "trusted", "confidence_reason": "one extension guide",
                                    "corroboration": {"status": "corroborated", "source_ids": ["s2"]}}}
        note = exporter.render_truth(fact, exporter.FACTS_DIR / "example.json")
        self.assertIn('source_tier: "tier_1"', note)
        self.assertIn("- Corroboration: corroborated; `s2`", note)
        self.assertIn("Reason: one extension guide", note)
        bare = exporter.render_truth({"fact_id": "T_3", "statement": "x", "domain": "biology"},
                                     exporter.FACTS_DIR / "example.json")
        self.assertIn("- Source tier: not recorded", bare)
        self.assertIn("- Corroboration: not recorded", bare)

    def test_approval_is_shown(self):
        approval = {"approved_by": "Ajit", "approved_date_local": "2026-12-01",
                    "scope": "scenario use only", "record": "Batch 008"}
        scenario = {"fact_id": "T_4", "statement": "x", "domain": "biology", "status": "provisional",
                    "provisional_reason": "single_source_approved_for_scenario_use",
                    "review_metadata": {"approval": approval}}
        note = exporter.render_truth(scenario, exporter.FACTS_DIR / "example.json")
        self.assertNotIn("Not yet approved", note)
        self.assertIn("approved for scenario use", note)
        self.assertIn("Approved by Ajit on 2026-12-01.", note)
        self.assertIn('approved_by: "Ajit"', note)
        self.assertIn("- Record: Batch 008", note)
        accepted = dict(scenario, status="accepted")
        self.assertIn("- Accepted. Approved by Ajit on 2026-12-01.",
                      exporter.render_truth(accepted, exporter.FACTS_DIR / "example.json"))
        legacy = {"fact_id": "T_5", "statement": "x", "domain": "biology", "status": "accepted"}
        self.assertIn("who and when are not recorded",
                      exporter.render_truth(legacy, exporter.FACTS_DIR / "example.json"))
        pending = {"fact_id": "T_6", "statement": "x", "domain": "biology", "status": "provisional"}
        self.assertIn("- Not yet approved.", exporter.render_truth(pending, exporter.FACTS_DIR / "example.json"))


    def test_cross_check_and_backfill_are_shown(self):
        fact = {"fact_id": "T_7", "statement": "x", "domain": "biology", "status": "accepted",
                "review_metadata": {"cross_check_note": "Checked against FA031.",
                                    "source_tier_reason": "University extension.",
                                    "reliability_backfill": {"date_local": "2026-12-01", "by": "Claude"}}}
        note = exporter.render_truth(fact, exporter.FACTS_DIR / "example.json")
        self.assertIn("- Cross-check: Checked against FA031.", note)
        self.assertIn("- Why this tier: University extension.", note)
        self.assertIn("Reliability check added 2026-12-01 by Claude; waiting for Ajit's review.", note)


    def test_status_change_and_accepted_backfill_are_shown(self):
        fact = {"fact_id": "T_8", "statement": "x", "domain": "biology", "status": "provisional",
                "review_metadata": {
                    "status_change": {"changed_by": "Ajit", "date_local": "2026-12-01", "from_status": "accepted",
                                      "to_status": "provisional", "scope": "single source", "record": "Batch 009 B1"},
                    "reliability_backfill": {"date_local": "2026-12-01", "by": "Claude", "status": "accepted_by_user",
                                             "approval": {"approved_by": "Ajit", "approved_date_local": "2026-12-01"}}}}
        note = exporter.render_truth(fact, exporter.FACTS_DIR / "example.json")
        self.assertIn("- Status changed from accepted to provisional by Ajit on 2026-12-01: single source. Record: Batch 009 B1", note)
        self.assertIn("by Claude; accepted by Ajit on 2026-12-01.", note)


if __name__ == "__main__":
    unittest.main()
