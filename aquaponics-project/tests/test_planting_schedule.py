"""Planting schedule matched to the fish (candidate, Approval Batch 045)."""

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import planting_schedule as ps  # noqa: E402

BASIL = ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle_ph_swing.json"
PLAN = {"source": "feeding_schedule"}


def load_script():
    spec = importlib.util.spec_from_file_location("planting_schedule_run", ROOT / "scripts" / "planting_schedule.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestRules(unittest.TestCase):
    def test_area_by_ratio(self):
        a = ps.area_by_ratio(800.0, "lettuce")
        self.assertEqual((a["small_m2"], a["mid_m2"], a["large_m2"]), (8.0, 10.0, 13.33))

    def test_groups_and_sowing(self):
        let = ps.schedule("lettuce", 10.0, 7, cycle_case="low", sow_case="low")
        self.assertEqual(let["groups"], 3)  # 21 d cycle / 7 d
        self.assertEqual(let["sow_every_days"], 7)
        self.assertEqual(let["nursery"]["sow_factor"], 1.25)  # Rutgers 80 % uniform (NCD_0003)
        basil = ps.schedule("basil", 10.0, 7)
        self.assertEqual(basil["groups"], 4)
        self.assertEqual(basil["sow_every_days"], 28)  # 4 cuts before replanting
        self.assertIsNone(basil["nursery"]["sow_factor"])
        self.assertTrue(basil["gaps"])

    def test_calendar_lead_time(self):
        sched = ps.schedule("lettuce", 10.0, 7, cycle_case="low", sow_case="low")
        ev = ps.calendar(sched, {"harvest_days": [30]}, 30)
        first = [e for e in ev if e.get("group") == 1]
        self.assertEqual(first[0], {"day": 1 - 11, "event": "sow", "group": 1})
        self.assertIn({"day": 22, "event": "harvest", "group": 1}, ev)
        self.assertIn({"day": 30, "event": "fish harvest and restock"}, ev)

    def test_carp_feed_from_catalog(self):
        c = ps.carp_side(1000.0)
        self.assertAlmostEqual(c["feed_g_day"]["min"], round(43.6 * 1.43 * 1000 / 365, 1))
        self.assertIsNone(c["harvest_interval_days"])

    def test_model_file(self):
        m = ps.load_model()
        self.assertEqual(m["approval_batch"], "batch_045")
        self.assertEqual(m["status"], "approved_for_scenario_use")  # Approval Batch 045 B1, 2026-12-06
        for crop in ("basil", "lettuce", "coriander"):
            s = ps.sizing("plants", crop)
            for key in ("sow_to_transplant_days", "cycle_days", "planting_density_plants_per_m2",
                        "feeding_rate_ratio_g_per_m2_day", "nursery_cell_density_per_m2"):
                self.assertIn(key, s, f"{crop} {key}")


class TestNitrogenWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        unit = ps.unit_scenario(json.loads(BASIL.read_text(encoding="utf-8")), 4700)
        cls.fish = ps.fish_side(unit, PLAN, 4)
        cls.row = ps.plan_crop("basil", cls.fish, 7, scenario=unit, feeding=PLAN, tanks=4)

    def test_fish_rhythm(self):
        self.assertEqual(self.fish["fish_per_tank"], 47)
        self.assertAlmostEqual(self.fish["harvest_interval_days"], self.fish["cycle_days_stock_to_market"] / 4, places=1)

    def test_feed_swing_inside_band(self):
        self.assertTrue(self.row["feed_swing_at_mid_area_g_m2_day"]["inside_band"])

    def test_methods_agree_with_uvi_exchange(self):
        b = self.row["method_b"]["uvi_litres_per_m2"]
        self.assertTrue(b["method_a_mid_inside_window"])
        self.assertGreaterEqual(b["reading_at_method_a_mid"]["mean_nitrate_score"], 0.9)

    def test_volume_exchange_holds_nitrate_down(self):
        b = self.row["method_b"]["scenario_pct_of_volume"]
        self.assertFalse(b["agree_within_20pct"])
        self.assertLess(b["reading_at_method_a_mid"]["mean_nitrate_score"], 0.9)

    def test_coriander_method_a_only(self):
        row = ps.plan_crop("coriander", self.fish, 7)
        self.assertIsNone(row["method_b"]["area_m2"])


class TestRunFile(unittest.TestCase):
    def test_run_file_labels(self):
        mod = load_script()
        spec = json.loads((ROOT / "runs" / "planting_schedule.json").read_text(encoding="utf-8"))
        spec["planting_schedule"]["water_temp_cases"] = spec["planting_schedule"]["water_temp_cases"][:1]
        res = mod.run_spec(spec)
        self.assertEqual(res["estimate_status"], "scenario_estimate")
        self.assertEqual(res["label"], "scenario estimate, not validated")
        self.assertEqual({c["crop"] for c in res["cases"][0]["crops"]}, {"basil", "lettuce", "coriander"})
        self.assertTrue(mod.summary_lines(res))


if __name__ == "__main__":
    unittest.main()
