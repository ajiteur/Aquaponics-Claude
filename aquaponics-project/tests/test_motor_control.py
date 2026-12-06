import copy
import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import game_step  # noqa: E402
import motor_control as mc  # noqa: E402
import simulate_day  # noqa: E402

SCENARIO = PROJECT_ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle_ph_swing.json"


def scenario(**motors):
    s = json.loads(SCENARIO.read_text(encoding="utf-8"))
    s["motor_control"] = {"region": "netherlands", "night_hours": [20, 6], **motors}
    return s


def run(s, days=3):
    for _ in range(days):
        simulate_day.step_day(s)
    return s


class DoBalanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.models = mc.load_models()
        cls.args = dict(feed_kg_day=0.08, water_temp_c=28.0, pressure_atm=1.0, system_volume_l=6000.0,
                        fish_tank_volume_l=2000.0, aerator_kw=0.175, night_hours=[20, 6], models=cls.models)

    def test_night_aeration_off_makes_do_fall(self):
        day = mc.simulate_do_day(6.0, aerator_mode="off_at_night", **self.args)
        hourly = day["hourly_do_mg_L"]  # value at the end of hour 1..24
        self.assertLess(hourly[5], hourly[19])  # 06:00 is lower than 20:00
        self.assertTrue(all(b < a for a, b in zip(hourly[20:23], hourly[21:24])))  # falls each night hour
        self.assertLess(day["do_min_mg_L"], 5.0)
        self.assertEqual(day["aerator_on_hours"], 14.0)
        on = mc.simulate_do_day(6.0, aerator_mode="continuous", **self.args)
        self.assertGreater(on["do_min_mg_L"], day["do_min_mg_L"])

    def test_pump_off_at_night_falls_faster_in_the_fish_tank(self):
        mixed = mc.simulate_do_day(6.0, aerator_mode="off_at_night", **self.args)
        tank = mc.simulate_do_day(6.0, aerator_mode="off_at_night", pump_mode="off_at_night", **self.args)
        self.assertLess(tank["do_min_mg_L"], mixed["do_min_mg_L"])
        self.assertEqual(tank["pump_on_hours"], 14.0)

    def test_do_band_runs_less_and_holds_near_the_band(self):
        band = mc.simulate_do_day(5.5, aerator_mode="do_band", band=(5.0, 5.5), **self.args)
        self.assertLess(band["aerator_on_hours"], 24.0)
        self.assertGreater(band["aerator_on_hours"], 0.0)
        self.assertGreater(band["do_min_mg_L"], 4.8)

    def test_high_demand_falls_further(self):
        mid = mc.simulate_do_day(6.0, aerator_mode="off_at_night", **self.args)
        high = mc.simulate_do_day(6.0, aerator_mode="off_at_night", case="high", **self.args)
        self.assertLess(high["do_min_mg_L"], mid["do_min_mg_L"])

    def test_off_at_night_needs_night_hours(self):
        args = {**self.args, "night_hours": None}
        with self.assertRaises(ValueError):
            mc.simulate_do_day(6.0, aerator_mode="off_at_night", **args)


class SizingTests(unittest.TestCase):
    def test_pump_meets_turnover_and_watts_match_catalog(self):
        catalog = {c["component_id"]: c for c in mc.load_catalog()}
        s = run(scenario())
        m = s["derived"]["motors"]
        pump, aer = m["sizing"]["pump"], m["sizing"]["aerator"]
        self.assertEqual(pump["required_flow_lph"], s["system"]["fish_tank_volume_l"] / pump["turnover_time_h"])
        self.assertGreaterEqual(pump["rated_flow_lph_total"], pump["required_flow_lph"])
        for row, key in ((pump["part"], "pump"), (aer["part"], "aerator")):
            part = catalog[row["component_id"]]
            watts = part["energy"]["power_w_per_unit"]
            self.assertEqual(row["rated_w_per_unit"], (watts["low"] + watts["high"]) / 2)
            self.assertEqual(s["equipment"][f"{key}_power_w"], row["rated_w_total"])
        self.assertEqual(part["region"], "netherlands")
        self.assertAlmostEqual(m["pump_kwh"], pump["part"]["rated_w_total"] * 24 / 1000, places=3)
        self.assertGreaterEqual(aer["capacity_kg_h_at_target"], aer["design_o2_kg_h"])

    def test_region_and_component_pick(self):
        india = mc.size_pump(2000.0, region="india")
        self.assertEqual(india["part"]["component_id"], "pump_submersible_0_5hp_in")
        fixed = mc.size_pump(2000.0, component_id="pump_aquaforte_dm_10000_nl")
        self.assertEqual(fixed["part"]["component_id"], "pump_aquaforte_dm_10000_nl")
        with self.assertRaises(ValueError):
            mc.size_pump(2000.0, region="nowhere")

    def test_head_gives_hydraulic_power(self):
        p = mc.size_pump(2000.0, region="netherlands", head_m=1.5)
        self.assertAlmostEqual(p["hydraulic_power_w"], 1000 * 9.81 * 2.0 / 3600 * 1.5, places=2)
        self.assertGreater(p["implied_wire_to_water_efficiency"], 0)
        self.assertIsNone(mc.size_pump(2000.0, region="netherlands")["hydraulic_power_w"])


class DailyEngineTests(unittest.TestCase):
    def test_no_motor_block_leaves_the_day_unchanged(self):
        s = run(json.loads(SCENARIO.read_text(encoding="utf-8")), 2)
        self.assertIsNone(s["derived"]["motors"])
        self.assertEqual(s["water_state"]["dissolved_oxygen_mg_L"], 5.5)
        self.assertEqual(s["equipment"]["pump_power_w"], 80)

    def test_night_off_lowers_daily_do_and_energy(self):
        on, off = run(scenario()), run(scenario(aerator_mode="off_at_night"))
        self.assertLess(off["water_state"]["dissolved_oxygen_min_mg_L"], on["water_state"]["dissolved_oxygen_min_mg_L"])
        self.assertLess(off["derived"]["daily_energy_kwh"], on["derived"]["daily_energy_kwh"])
        self.assertEqual(off["equipment"]["aerator_hours_per_day"], 14.0)


class GameTests(unittest.TestCase):
    def test_aerator_off_at_night_raises_low_do_with_aerator_fix(self):
        config = game_step.load_config()
        s = game_step.start("tilapia_basil_coupled", config, "netherlands")
        self.assertEqual(s["motor_control"]["region"], "netherlands")
        out = game_step.play_day(s, {"aerator_mode": "off_at_night"}, config)
        for _ in range(2):
            out = game_step.play_day(s, None, config)
        self.assertEqual(out["settings"]["aerator_mode"], "off_at_night")
        low = next(p for p in out["problems"] if p["rule_id"] == "do_low")
        self.assertEqual(low["fix"]["action"], {"aerator_mode": "continuous"})
        game_step.play_day(s, low["fix"]["action"], config)
        # The fix day starts from the night's low DO; with the starter unit's fish load (Batch 041) DO recovers
        # by the next day.
        out = game_step.play_day(s, None, config)
        self.assertNotIn("do_low", [p["rule_id"] for p in out["problems"]])

    def test_site_picks_region(self):
        s = game_step.start("tilapia_basil_coupled", None, "karnataka")
        self.assertEqual(s["motor_control"]["region"], "india")


if __name__ == "__main__":
    unittest.main()
