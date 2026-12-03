import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import ph_buffer as pb  # noqa: E402
import ph_swing as ps  # noqa: E402

CANON = PROJECT_ROOT / "data/knowledge/models/water_chemistry_models.json"


class PhSwingTests(unittest.TestCase):
    def setUp(self):
        self.model = ps.load_model()
        self.buffer = pb.load_model()

    def loop(self, mean_ph=7.2, alk=100.0, temp=26.0, **kw):
        # UVI-like loop (Rakocy et al., ISTA6): 111.2 m3, 214 m2 x about 90 g feed/m2/day.
        loop = {
            "volume_m3": 111.2, "temp_c": temp, "alkalinity_start_mg_L_as_CaCO3": alk,
            "co2_mean_mg_L": pb.co2_from_ph(mean_ph, alk, temp, self.buffer),
            "feed_kg_day": 19.3, "tan_nitrified_g_day": 567.0, "feeding_hours": [8, 20],
        }
        loop.update(kw)
        return loop

    def day(self, loop, peak=1.55, o2=0.75):
        return ps.swing_day(loop=loop, model=self.model, buffer_model=self.buffer, peak_over_baseline=peak, o2_per_kg_feed=o2)

    def test_runtime_matches_canon_and_is_candidate(self):
        record = next(r for r in json.loads(CANON.read_text(encoding="utf-8"))["records"] if r["model_id"] == ps.MODEL_ID)
        self.assertEqual(self.model, record)
        self.assertEqual(record["status"], "candidate_pending_user_review")
        self.assertEqual(record["estimate_status"], "scenario_estimate")
        for coeff in record["coefficients"].values():
            meta = coeff["review_metadata"]
            self.assertIn(meta["confidence"], ("high", "medium", "low"))
            self.assertTrue(meta["confidence_reason"])
            self.assertIn(meta["corroboration"]["status"], ("corroborated", "single_source", "conflicting"))
            self.assertIn(coeff["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))

    def test_air_equilibrium_matches_existing_reference(self):
        # The buffer model records 0.63 mg/L at 25 C and 420 ppm.
        self.assertAlmostEqual(ps.air_equilibrium_co2_mg_l(self.model, 420.0), 0.63, places=2)

    def test_flat_profile_gives_no_swing(self):
        r = self.day(self.loop(), peak=1.0)
        self.assertLess(r["pH_swing"], 0.002)

    def test_daily_mean_co2_is_kept(self):
        loop = self.loop()
        for peak in (1.0, 1.55, 1.9):
            r = self.day(loop, peak=peak)
            self.assertAlmostEqual(r["co2_mean_mg_L"], loop["co2_mean_mg_L"], delta=0.05)

    def test_lowest_ph_follows_the_end_of_feeding(self):
        r = self.day(self.loop())
        self.assertGreaterEqual(r["pH_min_hour"], 20)
        self.assertLessEqual(r["pH_max_hour"], 12)

    def test_more_stripping_gives_a_smaller_swing(self):
        slow = self.day(self.loop(co2_stripping_rate_per_h=0.3, co2_mean_mg_L=None))
        fast = self.day(self.loop(co2_stripping_rate_per_h=3.0, co2_mean_mg_L=None))
        self.assertLess(fast["co2_max_mg_L"] - fast["co2_min_mg_L"], slow["co2_max_mg_L"] - slow["co2_min_mg_L"])
        self.assertLess(fast["co2_mean_mg_L"], slow["co2_mean_mg_L"])

    def test_algal_uptake_raises_daytime_ph(self):
        loop = self.loop(algal_co2_uptake_g_per_m3_per_day=50.0, light_hours=[6, 18])
        r = self.day(loop, peak=1.0)
        self.assertGreater(r["pH_swing"], 0.01)
        self.assertTrue(6 < r["pH_max_hour"] <= 19)

    def test_nitrification_acid_lowers_end_of_day_ph(self):
        r = self.day(self.loop(alkalinity_end_mg_L_as_CaCO3=95.0), peak=1.0)
        self.assertLess(r["hourly"][-1]["pH"], r["hourly"][0]["pH"])

    def test_plant_loop_without_feed_has_no_swing(self):
        loop = self.loop(feed_kg_day=0.0, tan_nitrified_g_day=0.0)
        loop.pop("feeding_hours")
        r = self.day(loop)
        self.assertEqual(r["pH_swing"], 0.0)
        self.assertEqual(r["co2_stripping_rate_basis"], "no_production")

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            self.day(self.loop(co2_mean_mg_L=None))
        loop = self.loop()
        loop.pop("feeding_hours")
        with self.assertRaises(ValueError):
            self.day(loop)
        with self.assertRaises(ValueError):
            self.day(self.loop(algal_co2_uptake_g_per_m3_per_day=10.0))

    def test_uvi_like_loops_stay_inside_measured_uvi_ranges(self):
        # ISTA6: pH 7.4 (7.0-7.6), alkalinity 113.2 under batch basil; 7.1 (6.9-7.3), 88.6 staggered.
        for mean_ph, alk, low, high in ((7.4, 113.2, 7.0, 7.6), (7.1, 88.6, 6.9, 7.3)):
            out = ps.swing_cases(self.loop(mean_ph=mean_ph, alk=alk), self.model, self.buffer)
            self.assertEqual(out["estimate_status"], "scenario_estimate")
            self.assertEqual(len(out["cases"]), 6)
            self.assertGreaterEqual(out["pH_min_range"][0], low)
            self.assertLessEqual(out["pH_max_range"][1], high)
            self.assertGreater(out["pH_swing_range"][1], 0.05)


class DailyLoopTests(unittest.TestCase):
    """The daily simulation runs the swing per loop: one coupled loop, or a fish and a plant loop."""

    def setUp(self):
        self.buffer = pb.load_model()

    def scenario(self, loop_type="coupled", **plant_loop):
        cfg = {"feeding_hours": [8, 20]}
        if plant_loop:
            cfg["plant_loop"] = plant_loop
        return {"system": {"loop_type": loop_type, "water_volume_l": 6000.0}, "water_chemistry": {"ph_swing": cfg}}

    def day(self, scenario):
        return ps.day_summary(scenario, buffer_model=self.buffer, alk_start=120.0, alk_end=118.0,
                              co2_mean=pb.co2_from_ph(7.0, 120.0, 26.0, self.buffer), temp_c=26.0,
                              feed_kg_day=1.0, tan_nitrified_g_day=30.0)

    def test_coupled_has_one_loop_with_a_swing_and_an_hourly_band(self):
        out = self.day(self.scenario())
        self.assertEqual(out["estimate_status"], "scenario_estimate")
        self.assertEqual(list(out["loops"]), ["coupled"])
        loop = out["loops"]["coupled"]
        self.assertEqual(loop["swing_basis"], "diel_co2_ph_swing_candidate")
        self.assertLess(loop["pH_min"], loop["pH_max"])
        self.assertEqual(len(loop["hourly_pH_band"]), 24)
        for row in loop["hourly_pH_band"]:
            self.assertLessEqual(loop["pH_min"], row["pH_low"])
            self.assertLessEqual(row["pH_low"], row["pH_high"])
            self.assertLessEqual(row["pH_high"], loop["pH_max"])

    def test_decoupled_fish_loop_swings_and_unfed_plant_loop_holds(self):
        out = self.day(self.scenario("decoupled", volume_l=3000.0, pH=5.8, alkalinity_mg_L_as_CaCO3=30.0))
        self.assertEqual(out["loop_type"], "decoupled")
        fish, plant = out["loops"]["fish"], out["loops"]["plant"]
        self.assertGreater(fish["pH_swing_high"], 0.0)
        self.assertEqual(plant["swing_basis"], "no_co2_production_in_loop_pH_held")
        self.assertEqual(plant["pH_swing_high"], 0.0)
        self.assertAlmostEqual(plant["pH_min"], 5.8, places=2)

    def test_decoupled_needs_plant_loop_inputs(self):
        with self.assertRaises(ValueError):
            self.day(self.scenario("decoupled"))
        with self.assertRaises(ValueError):
            self.day(self.scenario("decoupled", volume_l=3000.0, pH=5.8))


if __name__ == "__main__":
    unittest.main()
