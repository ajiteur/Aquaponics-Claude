import re
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import fish_stages  # noqa: E402


class StageTests(unittest.TestCase):
    def setUp(self):
        self.model = fish_stages.load_model()

    def test_stage_bands(self):
        stage = lambda s, g: fish_stages.stage_for_weight(s, g, self.model)
        self.assertEqual(stage("tilapia", 0.5), "early_fry")
        self.assertEqual(stage("fish_tilapia", 50), "juvenile")
        self.assertEqual(stage("tilapia", 300), "grower_market")
        self.assertEqual(stage("common_carp", 50), "fingerling")

    def test_every_fact_id_exists(self):
        ids = set()
        for f in (PROJECT_ROOT / "data/knowledge/atomic_facts").glob("*.json"):
            ids.update(re.findall(r'"fact_id":\s*"([A-Z0-9]+_\d{4})"', f.read_text(encoding="utf-8")))
        text = (PROJECT_ROOT / "data/knowledge/models/fish_stage_models.json").read_text(encoding="utf-8")
        refs = set(re.findall(r'"([A-Z0-9]+_\d{4})"', text))
        self.assertTrue(refs)
        self.assertEqual(refs - ids, set())

    def test_default_density_context(self):
        self.assertEqual(fish_stages.density_context({}, self.model), "small_scale_aquaponics")
        self.assertEqual(fish_stages.density_context({"system": {"fish_density_context": "aerated_tank"}}, self.model),
                         "aerated_tank")
        self.assertEqual(fish_stages.density_limit("tilapia", "aerated_tank", self.model)["high"], 30.0)
        with self.assertRaises(KeyError):
            fish_stages.density_limit("tilapia", "no_such_context", self.model)


class OxygenTests(unittest.TestCase):
    def setUp(self):
        self.model = fish_stages.load_model()
        self.o2 = lambda g, t: fish_stages.oxygen_use("tilapia", g, t, self.model)

    def test_table_points_are_returned(self):
        self.assertEqual(self.o2(4, 30)["mg_per_kg_h"], 611.1)
        self.assertEqual(self.o2(400, 20)["mg_per_kg_h"], 69.4)
        self.assertEqual(self.o2(120, 25)["mg_per_kg_h"], 151.5)

    def test_falls_with_size_rises_with_temperature(self):
        self.assertGreater(self.o2(10, 28)["mg_per_kg_h"], self.o2(200, 28)["mg_per_kg_h"])
        self.assertGreater(self.o2(200, 29)["mg_per_kg_h"], self.o2(200, 22)["mg_per_kg_h"])

    def test_outside_range_is_flagged_not_extrapolated(self):
        r = self.o2(800, 32)
        self.assertFalse(r["in_measured_range"])
        self.assertEqual(r["mg_per_kg_h"], 236.0)

    def test_carp_is_a_gap(self):
        r = fish_stages.oxygen_use("common_carp", 200, 25, self.model)
        self.assertIsNone(r["mg_per_kg_h"])
        self.assertIsNone(fish_stages.oxygen_kg_per_day("common_carp", 200, 25, 10.0, self.model))


class PlanTests(unittest.TestCase):
    def test_uvi_growout_days_close_to_published(self):
        # UVI: 79 to 814 g in 24 weeks (168 d), about 61.5 kg/m3 at harvest (FISH_0006).
        p = fish_stages.stage_plan("tilapia", 79, 814, 600, 7800, 28.0, "commercial_raft_aquaponics_observed")
        self.assertLess(abs(p["harvest"]["day"] / 168 - 1), 0.10)
        self.assertLess(abs(p["harvest"]["density_kg_m3"] / 61.5 - 1), 0.10)

    def test_nursery_days_close_to_uvi(self):
        # UVI nursery: 1 to 50 g in 12 weeks (84 d) (FST_0006).
        p = fish_stages.stage_plan("tilapia", 1, 50, 100, 2000, 28.0)
        self.assertLess(abs(p["harvest"]["day"] / 84 - 1), 0.15)

    def test_small_tank_needs_a_move_before_harvest(self):
        p = fish_stages.stage_plan("tilapia", 50, 500, 100, 2000, 28.0)
        self.assertIsNotNone(p["move_or_split"])
        self.assertLess(p["move_or_split"]["day"], p["harvest"]["day"])
        self.assertGreaterEqual(p["move_or_split"]["density_kg_m3"], 20.0)
        self.assertGreater(p["tank_volume_needed_at_harvest_l"], 2000)
        self.assertEqual(p["estimate_status"], "scenario_estimate")
        self.assertEqual([s["stage"] for s in p["stage_starts"]], ["juvenile", "grower", "grower_market"])

    def test_carp_has_no_growth_plan(self):
        with self.assertRaises(ValueError):
            fish_stages.stage_plan("common_carp", 50, 600, 100, 2000, 25.0)


if __name__ == "__main__":
    unittest.main()
