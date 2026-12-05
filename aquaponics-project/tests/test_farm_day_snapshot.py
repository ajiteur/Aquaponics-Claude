import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import farm_day_snapshot as fds  # noqa: E402

SCENARIO = PROJECT_ROOT / "data/simulation/scenarios/basil_raft_crop_cycle.json"
SWING_SCENARIO = PROJECT_ROOT / "data/simulation/scenarios/basil_raft_crop_cycle_ph_swing.json"
SCHEMA = PROJECT_ROOT / "schemas/farm_day_snapshot.schema.json"

try:
    import jsonschema
except ImportError:  # the MVP path is standard library only
    jsonschema = None


class BuildSnapshotTests(unittest.TestCase):
    def state(self, **water):
        return {
            "scenario_id": "t",
            "time": {"day": 3},
            "water_state": {"tan_mg_L": 0.2, "nitrite_mg_L": 0.1, **water},
            "derived": {"nitrification": {"model_basis": "biofilm_candidate"},
                        "ph_buffer": {"model_basis": "legacy_placeholder_drift"}},
        }

    def test_status_follows_basis(self):
        snap = fds.build_snapshot(self.state(pH=6.9))
        water = snap["layers"]["water"]
        self.assertEqual(water["tan_mg_L"]["status"], "modelled")
        self.assertEqual(water["tan_mg_L"]["basis"], "biofilm_candidate")
        self.assertEqual(water["pH"]["status"], "placeholder")
        self.assertEqual(water["nitrite_mg_L"]["status"], "placeholder")

    def test_missing_value_is_a_gap_not_a_guess(self):
        snap = fds.build_snapshot(self.state())
        r = snap["layers"]["water"]["nitrate_mg_L"]
        self.assertIsNone(r["value"])
        self.assertEqual(r["status"], "not_modelled")
        self.assertIn({"reading": "water.nitrate_mg_L", "status": "not_modelled", "basis": r["basis"]},
                      snap["trust_summary"]["gaps"])

    def test_counts_cover_every_reading(self):
        snap = fds.build_snapshot(self.state(pH=6.9))
        total = sum(len(layer) for layer in snap["layers"].values())
        self.assertEqual(sum(snap["trust_summary"]["counts"].values()), total)
        self.assertEqual(total, len(fds.FIELDS) + len(fds.PH_SWING_READINGS) + len(fds.WATER_USE_READINGS)
                         + len(fds.FISH_STAGE_READINGS) + len(fds.FEEDING_READINGS))  # one coupled loop

    def test_ph_swing_without_model_is_a_gap_per_loop(self):
        state = self.state(pH=6.9)
        state["system"] = {"loop_type": "decoupled"}
        snap = fds.build_snapshot(state)
        water = snap["layers"]["water"]
        for loop in ("fish", "plant"):
            r = water[f"{loop}_loop_pH_daily_min"]
            self.assertIsNone(r["value"])
            self.assertEqual(r["status"], "not_modelled")
        self.assertEqual(snap["hourly"], {"pH_band": {}})

    def test_ph_swing_readings_per_loop(self):
        band = [{"hour": h, "pH_low": 7.0, "pH_high": 7.1} for h in range(1, 25)]
        loop = {"pH_min": 7.0, "pH_max": 7.1, "pH_swing_low": 0.05, "pH_swing_high": 0.1,
                "co2_max_mg_L": 12.0, "case_count": 6, "hourly_pH_band": band}
        state = self.state(pH=7.05)
        state["derived"]["ph_swing"] = {"loops": {
            "fish": {**loop, "swing_basis": "diel_co2_ph_swing_candidate"},
            "plant": {**loop, "swing_basis": "no_co2_production_in_loop_pH_held"},
        }}
        snap = fds.build_snapshot(state)
        water = snap["layers"]["water"]
        self.assertEqual(water["fish_loop_pH_daily_min"]["value"], 7.0)
        self.assertEqual(water["fish_loop_pH_daily_max"]["status"], "modelled")
        self.assertEqual(water["plant_loop_pH_daily_max"]["status"], "scenario_input")
        self.assertNotIn("coupled_loop_pH_daily_min", water)
        self.assertEqual(snap["hourly"]["pH_band"]["fish"], band)

    def test_label_and_no_saleable_mass(self):
        snap = fds.build_snapshot(self.state())
        self.assertEqual(snap["estimate_status"], "scenario_estimate")
        self.assertNotIn("saleable_harvest_mass_kg", json.dumps(snap["layers"]))


class RunSnapshotsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snaps = fds.run_snapshots(SCENARIO, 2)
        cls.swing_snaps = fds.run_snapshots(SWING_SCENARIO, 2)

    def test_one_snapshot_per_day(self):
        self.assertEqual([s["day"] for s in self.snaps], [1, 2])

    def test_engine_values_pass_through_unchanged(self):
        fish = self.snaps[-1]["layers"]["fish"]
        self.assertEqual(fish["daily_feed_kg"]["status"], "scenario_input")  # Mode A direct feed
        self.assertEqual(fish["average_weight_g"]["status"], "modelled")
        self.assertGreater(fish["average_weight_g"]["value"], 0)

    @unittest.skipIf(jsonschema is None, "jsonschema not installed")
    def test_matches_schema(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        for snap in self.snaps + self.swing_snaps:
            jsonschema.validate(snap, schema)

    def test_ph_swing_scenario_shows_daily_min_max_and_hourly_band(self):
        snap = self.swing_snaps[-1]
        water = snap["layers"]["water"]
        low, high = water["coupled_loop_pH_daily_min"], water["coupled_loop_pH_daily_max"]
        self.assertEqual(low["status"], "modelled")
        self.assertLessEqual(low["value"], water["pH"]["value"])
        self.assertGreaterEqual(high["value"], water["pH"]["value"])
        self.assertEqual(len(snap["hourly"]["pH_band"]["coupled"]), 24)
        self.assertEqual(self.snaps[-1]["layers"]["water"]["coupled_loop_pH_daily_min"]["status"], "not_modelled")


if __name__ == "__main__":
    unittest.main()
