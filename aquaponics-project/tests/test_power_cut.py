"""Fish survival time in a power cut and the backup air supply (candidate, Batch 050)."""
import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import game_step  # noqa: E402
import motor_control as mc  # noqa: E402
import oxygen_aeration as oa  # noqa: E402
import power_cut as pc  # noqa: E402


class PowerCutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.models = mc.load_models()
        cls.config = game_step.load_config()
        cls.start_id = cls.config["starts"][0]["start_id"]

    def minutes(self, weight, density, temp, start="saturation", case="rest"):
        do0 = pc.start_do(start, temp, 1.0, self.models)
        return pc.tank_check("tilapia", weight, density, temp, do0, self.models)["cases"][case]["minutes_to"]

    def test_starter_harvest_tank_at_night(self):
        # Starter unit harvest tank: 500 g at 20 kg/m3, 28 C, from saturation, fish at rest.
        m = self.minutes(500, 20, 28)
        self.assertAlmostEqual(m["fish_chronic_growth_limit"], 69.1, delta=1.0)
        self.assertAlmostEqual(m["fish_short_survival"], 112.1, delta=1.0)
        self.assertLess(m["fish_operating_floor"], m["fish_chronic_growth_limit"])
        self.assertLess(m["biofilter_minimum"], m["fish_short_survival"])

    def test_minutes_fall_with_density_temperature_and_meal(self):
        base = self.minutes(300, 20, 25)["fish_short_survival"]
        self.assertLess(self.minutes(300, 40, 25)["fish_short_survival"], base)
        self.assertLess(self.minutes(300, 20, 30)["fish_short_survival"], base)
        self.assertLess(self.minutes(300, 20, 25, case="after_meal")["fish_short_survival"], base / 1.9)
        self.assertLess(self.minutes(300, 20, 25, start="do_band_low")["fish_short_survival"], base)

    def test_srac_452_worked_example(self):
        # PWR_0001: 227 g at 30 kg/m3, 28.9 C, saturation to 3 mg/L in 16 min; 454 g at 120 kg/m3 in under 6 min.
        sat = oa.do_saturation_mg_l(28.9, 1.0, self.models["oxygen"])
        for w, d, srac in ((227, 30, 16.0), (454, 120, 6.0)):
            meal = pc.drop_mg_l_h("tilapia", w, d, 28.9, "after_meal", self.models)["drop_mg_l_h"]
            rest = pc.drop_mg_l_h("tilapia", w, d, 28.9, "rest", self.models)["drop_mg_l_h"]
            self.assertAlmostEqual((sat - 3.0) / meal * 60, srac, delta=0.25 * srac)
            self.assertGreater((sat - 3.0) / rest * 60, 1.5 * srac)  # rest case is slower than SRAC

    def test_carp_has_no_minutes(self):
        self.assertIsNone(pc.tank_check("common_carp", 300, 20, 25, 7.0, self.models))

    def test_start_do_is_capped_at_saturation(self):
        self.assertAlmostEqual(pc.start_do(20.0, 30, 1.0, self.models), oa.do_saturation_mg_l(30, 1.0, self.models["oxygen"]))
        with self.assertRaises(ValueError):
            pc.start_do("nowhere", 28, 1.0, self.models)

    def test_backup_options_netherlands(self):
        opts = {o["option_id"]: o for o in pc.backup_options(175.0, "netherlands")}
        bat = opts["nl_battery_inverter"]
        self.assertTrue(bat["inverter_fits_load"])
        self.assertAlmostEqual(bat["hours_per_battery"], 1280 * 0.9 / 183, places=2)
        self.assertEqual([r["batteries"] for r in bat["by_hours"]], [1, 1, 1, 2])
        self.assertEqual(bat["by_hours"][0]["price"], {"low": 803.53, "high": 1176.03})  # battery + Victron inverter
        self.assertFalse(pc.backup_options(1050.0, "netherlands")[0]["inverter_fits_load"])

    def test_backup_india_blower_too_big_for_inverter(self):
        s = game_step.start(self.start_id, self.config, "karnataka")
        out = game_step.play_day(s, None, self.config)
        plan = pc.backup_plan(s, out["motors"]["sizing"], self.models)
        self.assertEqual(plan["backup_load_w"], 1500.0)
        bat = next(o for o in plan["options"] if o["kind"] == "battery_inverter")
        self.assertFalse(bat["inverter_fits_load"])
        small = plan["at_min_air"]["options"][0]
        self.assertTrue(small["inverter_fits_load"] and small["upper_bound"])
        self.assertLess(plan["min_air_rated_w"], 175.0)

    def test_game_power_cut_and_backup(self):
        for backup, hits in (("none", True), ("battery", False), ("generator", False)):
            s = game_step.start(self.start_id, self.config, "netherlands")
            game_step.play_day(s, None, self.config)
            out = game_step.play_day(s, {"power_cut": 4, "backup_power": backup}, self.config)
            cut = out["motors"]["power_cut"]
            self.assertEqual(cut["hours"], 4.0)
            self.assertEqual("do_critical" in [p["rule_id"] for p in out["problems"]], hits, backup)
            self.assertEqual(cut["hours_without_air"] > 0, hits)
            nxt = game_step.play_day(s, None, self.config)  # the cut is tonight only
            self.assertIsNone(nxt["motors"]["power_cut"])
            self.assertEqual(nxt["settings"]["backup_power"], backup)

    def test_short_cut_without_backup_only_warns(self):
        s = game_step.start(self.start_id, self.config, "netherlands")
        game_step.play_day(s, None, self.config)
        out = game_step.play_day(s, {"power_cut": 1}, self.config)
        ids = [p["rule_id"] for p in out["problems"]]
        self.assertNotIn("do_critical", ids)
        self.assertGreater(out["motors"]["power_cut"]["worst_tank"]["lowest_do_mg_L"], 3.5)

    def test_model_file_is_approved(self):
        # Approval Batch 050 B1-B2 (Ajit, 2026-12-07): approved for scenario use.
        doc = json.loads(pc.MODEL_PATH.read_text(encoding="utf-8"))
        self.assertEqual(doc["status"], "approved_for_scenario_use")
        self.assertEqual(doc["approval"]["approved_by"], "Ajit")
        for r in doc["records"]:
            self.assertEqual(r["approval_status"], "approved_batch_050")


if __name__ == "__main__":
    unittest.main()
