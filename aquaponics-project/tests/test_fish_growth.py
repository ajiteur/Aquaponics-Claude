import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import fish_growth as fg  # noqa: E402

CANON = PROJECT_ROOT / "data/knowledge/species/fish/tilapia.json"


class RecordTests(unittest.TestCase):
    def test_runtime_matches_canon_and_is_candidate(self):
        canon = json.loads(CANON.read_text(encoding="utf-8"))["growth_feed_model"]
        self.assertEqual(fg.load_model(), canon)
        self.assertEqual(canon["status"], "candidate_pending_user_review")
        self.assertEqual(canon["approval_batch"], "pending_batch_003")
        for key in ("feed_conversion_ratio", "feeding_rate_pct_body_weight_by_size", "temperature_response"):
            meta = canon[key]["review_metadata"]
            for field in ("source_gate", "confidence", "confidence_reason", "corroboration"):
                self.assertIn(field, meta, key)


class FactorTests(unittest.TestCase):
    def setUp(self):
        self.model = fg.load_model()

    def test_temperature_points(self):
        self.assertEqual(fg.temperature_factor(16.0, self.model), 0.0)
        self.assertEqual(fg.temperature_factor(17.0, self.model), 0.0)
        self.assertAlmostEqual(fg.temperature_factor(22.0, self.model), 0.674)
        self.assertAlmostEqual(fg.temperature_factor(37.0, self.model), 0.745)
        self.assertEqual(fg.temperature_factor(28.0, self.model), 1.0)
        self.assertEqual(fg.temperature_factor(32.0, self.model), 1.0)
        self.assertEqual(fg.temperature_factor(40.0, self.model), 0.0)

    def test_feeding_table(self):
        self.assertEqual(fg.feeding_rate_pct(0.2, self.model), 17.5)
        self.assertEqual(fg.feeding_rate_pct(100.0, self.model, "low"), 1.5)
        self.assertEqual(fg.feeding_rate_pct(500.0, self.model, "high"), 3.0)

    def test_gain_uses_fcr_and_temperature(self):
        self.assertAlmostEqual(fg.daily_gain_kg(1.7, 28.0, self.model), 1.0)
        self.assertAlmostEqual(fg.daily_gain_kg(1.7, 22.0, self.model), 0.674)
        self.assertEqual(fg.daily_gain_kg(1.7, 15.0, self.model), 0.0)


class IntakeLimitedTests(unittest.TestCase):
    def setUp(self):
        self.model = fg.load_model()

    def test_default_structure_and_candidate_metadata(self):
        self.assertEqual(fg.structure(self.model), "intake_limited_maintenance")
        rr = self.model["ration_response"]
        self.assertEqual(rr["status"], "candidate_pending_user_review")
        for key in ("marginal_fcr", "maintenance_feed", "maintenance_temperature_scaling", "intake_capacity"):
            meta = rr[key]["review_metadata"]
            for field in ("source_gate", "confidence", "confidence_reason", "corroboration"):
                self.assertIn(field, meta, key)

    def test_upkeep_scales_with_weight_and_temperature(self):
        m28 = fg.maintenance_feed_g(1000.0, 28.0, self.model)
        self.assertAlmostEqual(m28, 1.4)
        self.assertGreater(m28, fg.maintenance_feed_g(1000.0, 22.0, self.model))
        self.assertAlmostEqual(fg.maintenance_feed_g(100.0, 28.0, self.model), 1.4 * 0.1 ** 0.8)

    def test_small_ration_converts_worse_than_large(self):
        small = fg.fish_day(1.0, 200.0, 28.0, self.model)
        large = fg.fish_day(4.0, 200.0, 28.0, self.model)
        self.assertGreater(1.0 / small["gain_g"], 4.0 / large["gain_g"])

    def test_cool_water_cuts_appetite_not_conversion(self):
        warm = fg.fish_day(1.0, 200.0, 28.0, self.model)
        cool = fg.fish_day(1.0, 200.0, 22.0, self.model)
        # a ration below appetite is eaten in full at both temperatures and converts a little better in cool water
        self.assertEqual(cool["uneaten_g"], 0.0)
        self.assertGreaterEqual(cool["gain_g"], warm["gain_g"])
        big = fg.fish_day(10.0, 200.0, 22.0, self.model)
        self.assertAlmostEqual(big["eaten_g"], 200.0 * 3.0 / 100.0 * fg.temperature_factor(22.0, self.model))
        self.assertGreater(big["uneaten_g"], 0.0)

    def test_no_feeding_below_17_c(self):
        d = fg.fish_day(2.0, 200.0, 16.0, self.model)
        self.assertEqual(d["eaten_g"], 0.0)
        self.assertLess(d["gain_g"], 0.0)

    def test_batch_gain_matches_per_fish(self):
        b = fg.batch_gain_kg(0.4, 200, 100.0, 26.0, self.model)
        d = fg.fish_day(2.0, 100.0, 26.0, self.model)
        self.assertAlmostEqual(b["gain_kg"], d["gain_g"] * 200 / 1000.0)
        self.assertEqual(b["structure"], "intake_limited_maintenance")


class OxygenTests(unittest.TestCase):
    def setUp(self):
        self.model = fg.load_model()

    def test_oxygen_block_is_candidate_with_reliability_fields(self):
        ox = self.model["oxygen_response"]
        self.assertEqual(ox["status"], "candidate_pending_user_review")
        for field in ("source_gate", "confidence", "confidence_reason", "corroboration"):
            self.assertIn(field, ox["review_metadata"])

    def test_incipient_do_rises_with_weight(self):
        self.assertEqual(fg.incipient_do_mg_l(50.0, self.model), 3.0)
        self.assertEqual(fg.incipient_do_mg_l(400.0, self.model), 5.5)
        self.assertAlmostEqual(fg.incipient_do_mg_l(150.0, self.model), 4.25)

    def test_factor_shape(self):
        m = self.model
        self.assertEqual(fg.oxygen_factor(None, 300.0, m), 1.0)
        self.assertEqual(fg.oxygen_factor(6.0, 300.0, m), 1.0)
        self.assertEqual(fg.oxygen_factor(3.5, 50.0, m), 1.0)
        self.assertAlmostEqual(fg.oxygen_factor(1.5, 50.0, m), 0.6)
        self.assertEqual(fg.oxygen_factor(0.5, 50.0, m), 0.0)
        self.assertLess(fg.oxygen_factor(3.5, 300.0, m), 1.0)
        self.assertLess(fg.oxygen_factor(3.5, 300.0, m), fg.oxygen_factor(4.5, 300.0, m))

    def test_low_do_cuts_appetite_not_upkeep(self):
        hi = fg.fish_day(20.0, 300.0, 28.0, self.model, do_mg_l=6.0)
        lo = fg.fish_day(20.0, 300.0, 28.0, self.model, do_mg_l=3.0)
        self.assertLess(lo["eaten_g"], hi["eaten_g"])
        self.assertEqual(lo["maintenance_feed_g"], hi["maintenance_feed_g"])
        self.assertLess(lo["gain_g"], hi["gain_g"])

    def test_no_do_given_matches_previous_behaviour(self):
        a = fg.fish_day(5.0, 100.0, 26.0, self.model)
        b = fg.fish_day(5.0, 100.0, 26.0, self.model, do_mg_l=None)
        self.assertEqual(a["gain_g"], b["gain_g"])


class AmmoniaTests(unittest.TestCase):
    def setUp(self):
        self.model = fg.load_model()

    def test_ammonia_block_is_candidate_with_reliability_fields(self):
        am = self.model["ammonia_response"]
        self.assertEqual(am["status"], "candidate_pending_user_review")
        for field in ("source_gate", "confidence", "confidence_reason", "corroboration"):
            self.assertIn(field, am["review_metadata"])

    def test_factor_shape(self):
        m = self.model
        self.assertEqual(fg.ammonia_factor(None, m), 1.0)
        self.assertEqual(fg.ammonia_factor(0.002, m), 1.0)
        self.assertEqual(fg.ammonia_factor(0.068, m), 1.0)
        self.assertAlmostEqual(fg.ammonia_factor(0.88, m), 0.48)
        self.assertAlmostEqual(fg.ammonia_factor(2.0, m), 0.48)
        mid = fg.ammonia_factor(0.474, m)
        self.assertAlmostEqual(mid, 0.74, places=3)

    def test_sensitivity_cases(self):
        m = self.model
        self.assertEqual(fg.ammonia_factor(0.5, m, case="off"), 1.0)
        self.assertAlmostEqual(fg.ammonia_factor(0.1, m, case="steep_el_sherif_2008"), 0.72)
        self.assertAlmostEqual(fg.ammonia_factor(0.3, m, case="steep_el_sherif_2008"), 0.42)

    def test_ammonia_cuts_appetite_not_upkeep(self):
        clean = fg.fish_day(20.0, 100.0, 28.0, self.model, nh3_n_mg_l=0.01)
        foul = fg.fish_day(20.0, 100.0, 28.0, self.model, nh3_n_mg_l=0.5)
        self.assertLess(foul["eaten_g"], clean["eaten_g"])
        self.assertEqual(foul["maintenance_feed_g"], clean["maintenance_feed_g"])
        self.assertLess(foul["gain_g"], clean["gain_g"])
        self.assertLess(foul["ammonia_factor"], 1.0)

    def test_small_unit_water_quality_leaves_growth_unchanged(self):
        # Hadjeb 2026 measured TAN 0.034 to 0.037 mg/L at pH 6.75 to 7.8: under 0.002 mg NH3-N/L (UQ-023)
        self.assertEqual(fg.ammonia_factor(0.0015, self.model), 1.0)


class UviCheckTests(unittest.TestCase):
    def test_table_range_brackets_uvi_at_uvi_temperatures(self):
        check = fg.uvi_check()
        cases = check["cases"]
        low = cases["low_feed_uvi_seasonal_24_to_29c_mean_over_year"]["model_end_g"]
        high = cases["high_feed_uvi_seasonal_24_to_29c_mean_over_year"]["model_end_g"]
        self.assertLess(low, check["published_end_g"])
        self.assertGreater(high, check["published_end_g"])


if __name__ == "__main__":
    unittest.main()
