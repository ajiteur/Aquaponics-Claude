"""Fish oxygen need by size in the motor model (plan A, Ajit 2026-12-06)."""
import copy
import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import motor_control as mc  # noqa: E402
import simulate_day  # noqa: E402

SCENARIO = PROJECT_ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle_ph_swing.json"


def scenario(**motors):
    s = json.loads(SCENARIO.read_text(encoding="utf-8"))
    s["motor_control"] = {"region": "netherlands", "night_hours": [20, 6], **motors}
    return s


class FishO2BySizeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.models = mc.load_models()

    def o2(self, species, weight_g, temp_c=28.0, biomass_kg=10.0):
        return mc.fish_o2_kg_day(species, [{"average_weight_g": weight_g, "total_biomass_kg": biomass_kg}],
                                 temp_c, self.models)

    def test_small_fish_use_more_per_kg_than_big_fish(self):
        small, big = self.o2("fish_tilapia", 50.0), self.o2("fish_tilapia", 500.0)
        self.assertGreater(small["kg_day"], 2 * big["kg_day"])
        self.assertEqual(small["fact_ids"], ["FST_0009"])
        self.assertFalse(big["in_measured_range"])  # 500 g is above the 400 g table edge

    def test_warmer_water_uses_more(self):
        self.assertGreater(self.o2("fish_tilapia", 150.0, 30.0)["kg_day"], self.o2("fish_tilapia", 150.0, 22.0)["kg_day"])

    def test_table_value_matches_the_truth_at_a_grid_point(self):
        # FST_0009: 40 g at 25 C = 345.9 mg O2/kg/h
        self.assertAlmostEqual(self.o2("tilapia", 40.0, 25.0, 1.0)["kg_day"], 345.9 * 24 / 1e6, places=5)

    def test_cohorts_add_up(self):
        two = mc.fish_o2_kg_day("fish_tilapia", [{"average_weight_g": 50.0, "total_biomass_kg": 5.0},
                                                 {"average_weight_g": 300.0, "total_biomass_kg": 20.0}], 28.0, self.models)
        self.assertAlmostEqual(two["kg_day"], self.o2("fish_tilapia", 50.0, biomass_kg=5.0)["kg_day"]
                               + self.o2("fish_tilapia", 300.0, biomass_kg=20.0)["kg_day"], places=4)

    def test_carp_has_no_table_and_keeps_the_feed_path(self):
        self.assertIsNone(self.o2("fish_common_carp", 100.0))
        args = dict(feed_kg_day=0.08, water_temp_c=28.0, pressure_atm=1.0, system_volume_l=6000.0,
                    fish_tank_volume_l=2000.0, aerator_kw=0.175, models=self.models)
        self.assertEqual(mc.simulate_do_day(6.0, **args), mc.simulate_do_day(6.0, fish_o2_kg_day=None, **args))

    def test_fish_term_replaces_only_the_fish_part(self):
        args = dict(feed_kg_day=0.0, water_temp_c=28.0, pressure_atm=1.0, system_volume_l=6000.0,
                    fish_tank_volume_l=2000.0, aerator_kw=0.0, models=self.models)
        day = mc.simulate_do_day(6.0, fish_o2_kg_day=0.06, **args)
        self.assertAlmostEqual(day["o2_use_kg_day_pump_on"], 0.06, places=5)  # no feed: fish only
        fed = mc.simulate_do_day(6.0, fish_o2_kg_day=0.06, **{**args, "feed_kg_day": 0.1})
        self.assertGreater(fed["o2_use_kg_day_pump_on"], 0.06)  # bacteria still per kg feed

    def test_aerator_sized_on_harvest_not_day_one(self):
        s = scenario()
        simulate_day.step_day(s)
        sizing = s["motor_control"]["state"]["sizing"]
        design = sizing["design_point"]
        self.assertEqual(design["weight_g"], 500.0)  # small-scale aquaponics market size (FST_0005)
        self.assertLessEqual(design["biomass_kg"], design["density_cap_kg"])
        day_one = mc.size_aerator(0.08, 28.0, 5.0, 1.0, region="netherlands", models=self.models)
        self.assertGreater(sizing["aerator"]["design_o2_kg_h"], day_one["design_o2_kg_h"])
        self.assertGreaterEqual(sizing["aerator"]["part"]["units"], day_one["part"]["units"])
        self.assertEqual(sizing["aerator"]["fish_o2_basis"], "fish size table")

    def test_design_weight_input_overrides_market_size(self):
        s = scenario(design_weight_g=250.0)
        simulate_day.step_day(s)
        self.assertEqual(s["motor_control"]["state"]["sizing"]["design_point"]["weight_basis"], "scenario design_weight_g")

    def test_day_summary_reports_fish_o2_per_kg_feed(self):
        s = scenario()
        summary = mc.step_day(s, 0.08)
        self.assertEqual(summary["fish_o2"]["fact_ids"], ["FST_0009"])
        self.assertGreater(summary["fish_o2"]["kg_per_kg_feed"], 0)


class MealPeakTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.models = mc.load_models()

    def test_one_meal_peaks_about_twice_the_mean(self):
        # FST_0016: 1 meal a day, mean 79.9 and max 161.2 mg O2/kg/h
        peak = mc.meal_peak(0.24, 1, self.models)
        self.assertAlmostEqual(peak["peak_to_mean"], 161.2 / 79.9, places=3)
        self.assertAlmostEqual(peak["fish_o2_peak_kg_h"], 0.01 * 161.2 / 79.9, places=5)

    def test_more_meals_flatten_the_peak_and_use_the_row_at_or_below(self):
        three = mc.meal_peak(0.24, 3, self.models)
        self.assertEqual(three["table_meals_per_day"], 2)
        self.assertGreater(mc.meal_peak(0.24, 1, self.models)["peak_to_mean"], three["peak_to_mean"])
        self.assertGreater(three["peak_to_mean"], mc.meal_peak(0.24, 9, self.models)["peak_to_mean"])

    def test_day_summary_has_the_meal_peak_check(self):
        s = scenario()
        check = mc.step_day(s, 0.08)["meal_peak_check"]
        self.assertEqual(check["fact_ids"], ["FST_0016"])
        self.assertGreater(check["o2_use_at_meal_peak_kg_h"], 0)
        self.assertIn("peak_within_capacity", check)


if __name__ == "__main__":
    unittest.main()
