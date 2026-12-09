"""Tests for the common carp feeding plan (UQ-025, Approval Batch 047 candidates)."""

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import feeding_schedule as fsch  # noqa: E402

FACTS = {f["fact_id"]: f for f in json.loads(
    (ROOT / "data/knowledge/atomic_facts/fish_feeding_facts.json").read_text(encoding="utf-8"))["facts"]}


def plan(weight, temp, do=None, count=100):
    return fsch.daily_plan("fish_common_carp", weight, count, temp, do)


class CarpRationTests(unittest.TestCase):
    def test_table_matches_huisman_at_23c(self):
        # Huisman 1974 at 23 C: 10, 8, 5, 4 %; the table (23-26 C row) is within 2 points.
        # The plan itself is capped at the growth model's intake capacity (Batch 057), so check the table.
        table = fsch.load_model()["species"]["common_carp"]["ration"]
        for weight, huisman in ((5.0, 10.0), (15.0, 8.0), (60.0, 5.0), (500.0, 4.0)):
            self.assertLessEqual(abs(fsch.carp_table_pct(weight, 23.0, table) - huisman), 2.0)

    def test_efficient_low_case_where_sourced(self):
        self.assertEqual(plan(15.0, 23.0)["efficient_ration_pct_bw"], 3.0)
        self.assertEqual(plan(30.0, 17.0)["efficient_ration_pct_bw"], 2.0)
        self.assertIsNone(plan(200.0, 23.0)["efficient_ration_pct_bw"])

    def test_confidence_stays_low_until_approved(self):
        self.assertEqual(plan(30.0, 24.0)["confidence"], "low")


class CarpOxygenTests(unittest.TestCase):
    def test_stop_at_2_mg_l(self):
        p = plan(60.0, 24.0, do=2.0)
        self.assertEqual(p["status"], "stopped")
        self.assertEqual(p["feed_kg_per_day"], 0.0)

    def test_cap_below_3_mg_l(self):
        p = plan(60.0, 24.0, do=2.5)
        self.assertEqual(p["ration_pct_bw"], 1.0)
        self.assertEqual(p["status"], "reduced")

    def test_no_cut_at_good_do(self):
        self.assertEqual(plan(60.0, 24.0, do=6.0)["ration_pct_bw"], plan(60.0, 24.0)["ration_pct_bw"])


class CarpMealsAndPelletTests(unittest.TestCase):
    def test_meals_by_size(self):
        self.assertEqual(plan(20.0, 24.0)["meals_per_day"], 5)
        self.assertEqual(plan(200.0, 24.0)["meals_per_day"], 3)

    def test_few_meals_warning(self):
        reasons = plan(200.0, 24.0)["reasons"]  # 5 % ration in 3 meals
        self.assertTrue(any("FEED_0010" in r and "meals" in r for r in reasons))

    def test_pellet_by_weight(self):
        self.assertIn("2 mm", plan(30.0, 24.0)["pellet"])
        self.assertIn("4-6 mm", plan(800.0, 24.0)["pellet"])
        self.assertIsNotNone(plan(0.5, 24.0)["pellet"])


class CarpEvidenceTests(unittest.TestCase):
    def test_every_carp_fact_id_exists(self):
        carp = fsch.load_model()["species"]["common_carp"]
        text = json.dumps(carp)
        ids = set(re.findall(r"FEED_\d{4}", text))
        self.assertTrue(ids)
        self.assertTrue(ids <= set(FACTS), ids - set(FACTS))

    def test_new_truths_are_candidates_with_reliability(self):
        for n in range(13, 22):
            f = FACTS[f"FEED_{n:04d}"]
            # Approval Batch 047 (2026-12-06) accepted 7 of the 9; the rest stay candidates.
            if n in (13, 14, 15, 16, 17, 19, 20):
                self.assertEqual(f["status"], "accepted")
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit")
            else:
                self.assertEqual(f["status"], "provisional")
            self.assertIn(f["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))
            self.assertIn(f["review_metadata"]["corroboration"]["status"], ("corroborated", "single_source", "conflicting"))


if __name__ == "__main__":
    unittest.main()
