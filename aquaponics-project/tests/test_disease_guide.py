"""Fish and plant disease truths and problem cards (candidates, Approval Batch 053)."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "data" / "knowledge" / "atomic_facts" / "disease_facts.json"
GUIDE = ROOT / "data" / "game" / "problem_guide_v0.json"
QUESTIONS = ROOT / "data" / "knowledge" / "model_tickets" / "open_questions.json"
HEALTH_AREAS = ("fish_health", "plant_health")


class DiseaseGuideTests(unittest.TestCase):
    def setUp(self):
        self.facts = json.loads(FACTS.read_text(encoding="utf-8"))["facts"]
        self.guide = json.loads(GUIDE.read_text(encoding="utf-8"))

    def test_truths_are_candidates_with_reliability(self):
        for f in self.facts:
            # Approval Batch 053 (Ajit, 2026-12-08) accepted these; the rest stay candidates.
            if f["fact_id"] in {'DIS_0002', 'DIS_0003', 'DIS_0004', 'DIS_0005', 'DIS_0006', 'DIS_0007', 'DIS_0011', 'DIS_0013', 'DIS_0014'}:
                self.assertEqual(f["status"], "accepted", f["fact_id"])
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit", f["fact_id"])
            else:
                self.assertEqual(f["status"], "provisional", f["fact_id"])
                self.assertEqual(f["provisional_reason"], "candidate_pending_user_review", f["fact_id"])
            self.assertEqual(f["approval_batch"], "batch_053", f["fact_id"])
            self.assertIn(f["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"), f["fact_id"])
            rm = f["review_metadata"]
            self.assertIn(rm["source_gate"], ("trusted", "conditional"), f["fact_id"])
            self.assertTrue(rm["confidence_reason"], f["fact_id"])
            self.assertIn(rm["corroboration"]["status"], ("corroborated", "single_source", "conflicting"), f["fact_id"])

    def test_every_species_has_a_card(self):
        text = json.dumps([p for p in self.guide["problems"] if p["area"] in HEALTH_AREAS]).lower()
        for word in ("tilapia", "carp", "basil", "lettuce", "coriander"):
            self.assertIn(word, text, word)

    def test_health_cards_cite_a_disease_truth(self):
        cards = [p for p in self.guide["problems"] if p["area"] in HEALTH_AREAS]
        self.assertGreaterEqual(len(cards), 10)
        for p in cards:
            self.assertTrue(p["signs"] and p["causes"], p["problem_id"])
            bases = " ".join(c["basis"] for c in p["countermeasures"])
            self.assertRegex(bases, r"\bDIS_\d{4}\b", p["problem_id"])

    def test_conflicting_truths_have_a_ticket(self):
        tickets = {q["ticket_id"]: q for q in json.loads(QUESTIONS.read_text(encoding="utf-8"))["open_questions"]}
        for f in self.facts:
            if f["review_metadata"]["corroboration"]["status"] == "conflicting":
                self.assertIn("UQ-026", f["review_metadata"]["confidence_reason"], f["fact_id"])
        self.assertIn("UQ-026", tickets)
        for fid in re.findall(r"DIS_\d{4}", tickets["UQ-026"]["issue"]):
            self.assertIn(fid, {f["fact_id"] for f in self.facts})


if __name__ == "__main__":
    unittest.main()
