import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import farm_day_snapshot as fds  # noqa: E402

SCENARIO = PROJECT_ROOT / "data/simulation/scenarios/basil_raft_crop_cycle.json"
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
        self.assertEqual(total, len(fds.FIELDS))

    def test_label_and_no_saleable_mass(self):
        snap = fds.build_snapshot(self.state())
        self.assertEqual(snap["estimate_status"], "scenario_estimate")
        self.assertNotIn("saleable_harvest_mass_kg", json.dumps(snap["layers"]))


class RunSnapshotsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snaps = fds.run_snapshots(SCENARIO, 2)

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
        for snap in self.snaps:
            jsonschema.validate(snap, schema)


if __name__ == "__main__":
    unittest.main()
