import json
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import configure_system  # noqa: E402
import farm_day_snapshot  # noqa: E402
import simulate_crop_cycle  # noqa: E402
import simulate_day  # noqa: E402

SCENARIO_DIR = PROJECT_ROOT / "data/simulation/scenarios"


def lettuce_profile():
    return json.loads((PROJECT_ROOT / "data/simulation/species/plants/lettuce.json").read_text(encoding="utf-8"))


class LettuceCalibrationTests(unittest.TestCase):
    def test_calibration_matches_anchor(self):
        cal = simulate_day.crop_cycle_calibration(lettuce_profile())
        self.assertIsNotNone(cal)
        # 5.07 kg/m2 at 30 plants/m2 over 26 days = 169 g head
        self.assertAlmostEqual(cal["target_cut_mass_g_per_plant"], 169.0)
        self.assertEqual(cal["growing_period_days"], 26)

    def test_full_cycle_at_ideal_scores_hits_anchor(self):
        scenario = {"time": {"day": 0}}
        crop = {"species_id": "plant_lettuce", "plant_count": 300, "days_since_transplant": 0}
        event = None
        for _ in range(26):
            crop["days_since_transplant"] += 1
            event = simulate_day.update_harvestable_mass(scenario, crop, lettuce_profile(), 1.0, 1.0) or event
            scenario["time"]["day"] += 1
        self.assertAlmostEqual(event["harvested_mass_kg_per_m2"], 5.07, places=2)
        self.assertIsNone(event["saleable_harvest_mass_kg"])
        self.assertIn("species yield anchor", event["note"])

    def test_coupled_ph_scoring_has_evidence_edge_at_7(self):
        env = lettuce_profile()["environment"]["aquaponics_coupled_pH_scoring"]
        self.assertEqual(env["tolerated_pH"]["max"], 7.0)
        self.assertEqual(env["status"], "candidate_pending_user_review")

    def test_no_light_or_density_model_is_marked_placeholder(self):
        factors = simulate_day.yield_response_factors(lettuce_profile(), 30.0, None)
        self.assertEqual(farm_day_snapshot.resolve_status("auto", factors["basis"]), "placeholder")


class LettuceScenarioTests(unittest.TestCase):
    def run_cycle(self, name, days, extra=None):
        scenario = json.loads((SCENARIO_DIR / name).read_text(encoding="utf-8"))
        scenario.update(extra or {})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / name
            path.write_text(json.dumps(scenario), encoding="utf-8")
            return simulate_crop_cycle.run_cycle(path, days)

    def test_uvi_feed_ratio_cycle_harvests_near_anchor(self):
        result = self.run_cycle("lettuce_raft_crop_cycle_uvi_feed_ratio.json", 26)
        events = [d["harvest_event"] for d in result["daily"] if d["harvest_event"]]
        self.assertEqual(len(events), 1)
        # Nitrate stays below the 47 mg/L minimal spec, so the yield is below the 5.07 anchor.
        self.assertTrue(3.5 < events[0]["harvested_mass_kg_per_m2"] < 5.07)

    def test_cycle_with_ph_buffer_on_keeps_plant_score(self):
        # Optional models on (Lessons for Agents 2026-12-03): the pH buffer must not push the
        # loop past the lettuce pH evidence edge of 7.0.
        swing = json.loads((SCENARIO_DIR / "basil_raft_crop_cycle_ph_swing.json").read_text(encoding="utf-8"))
        result = self.run_cycle("lettuce_raft_crop_cycle_uvi_feed_ratio.json", 26,
                                {"water_chemistry": swing["water_chemistry"]})
        self.assertTrue(all(d["pH"] <= 7.0 for d in result["daily"]))
        self.assertEqual(result["summary"]["min_plant_growth_score"], 1.0)

    def test_snapshot_shows_lettuce_harvest_as_modelled(self):
        snapshots = farm_day_snapshot.run_snapshots(SCENARIO_DIR / "lettuce_raft_crop_cycle.json", 3)
        plants = snapshots[-1]["layers"]["plants"]
        self.assertEqual(plants["species_id"]["value"], "plant_lettuce")
        self.assertEqual(plants["harvestable_cut_mass_g_per_plant"]["status"], "modelled")
        self.assertEqual(plants["light_factor"]["status"], "placeholder")


class LettuceConfiguratorTests(unittest.TestCase):
    def test_lettuce_runs_cost_and_simulate(self):
        for name in ("configure_lettuce_dwc_karnataka", "configure_lettuce_dwc_nl"):
            spec = json.loads((PROJECT_ROOT / "runs" / f"{name}.json").read_text(encoding="utf-8"))
            res = configure_system.build_result(spec["configurator"]["build"])
            costs = [res["cases"][c]["cost_per_kg_plant"] for c in ("low_cost", "mid", "high_cost")]
            self.assertTrue(costs[0] < costs[1] < costs[2], name)
            sim = res["simulation_check"]
            self.assertEqual(sim["status"], "ran", name)
            self.assertEqual(sim["days"], 26)
            # One 26-day cycle at the sized feed ratio lands near the 5.07 kg/m2 anchor.
            self.assertTrue(4.0 < sim["harvested_kg_per_m2"] <= 5.07, name)


if __name__ == "__main__":
    unittest.main()
