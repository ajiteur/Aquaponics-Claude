"""Common carp growth model (Batch 057, candidate): any fish with a growth_feed_model runs in the year run."""

import copy
import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import feeding_schedule as fsch  # noqa: E402
import fish_growth as fg  # noqa: E402
import nitrogen_balance as nb  # noqa: E402

CANON = ROOT / "data/knowledge/species/fish/common_carp.json"
RUNTIME = ROOT / "data/simulation/species/fish/common_carp.json"
# Huisman 1974 Tabel X and XIII (23 C) and XII (17 C): ration %, start g, days, end g.
HUISMAN_23 = [(10.0, 35.8, 21, 68.1), (7.5, 68.1, 7, 87.8), (9.0, 32.4, 28, 94.1), (5.0, 34.1, 28, 77.1),
              (3.0, 33.5, 28, 58.2), (5.0, 33.1, 28, 71.7), (3.0, 33.1, 28, 52.3), (9.0, 43.1, 28, 86.6),
              (7.0, 39.2, 28, 89.3), (5.0, 38.6, 28, 83.9), (3.0, 42.1, 28, 76.1), (1.0, 40.8, 28, 48.4)]
HUISMAN_17 = [(5.0, 36.0, 21, 45.7), (3.75, 45.7, 7, 49.6), (3.0, 30.0, 28, 41.4), (1.0, 29.3, 28, 31.5)]


def tank_group(m, pct, w0, days, temp):
    """Huisman's schema: ration re-based on the weight at the start of each week."""
    w = w0
    for d in range(days):
        if d % 7 == 0:
            week_w = w
        w += fg.fish_day(week_w * pct / 100.0, w, temp, m)["gain_g"]
    return w


class CarpModelTests(unittest.TestCase):
    def setUp(self):
        self.m = fg.load_model(species="common_carp")

    def test_runtime_matches_canon_and_is_candidate(self):
        canon = json.loads(CANON.read_text(encoding="utf-8"))
        runtime = json.loads(RUNTIME.read_text(encoding="utf-8"))
        self.assertEqual(canon["growth_feed_model"], runtime["growth_feed_model"])
        self.assertEqual(self.m["status"], "approved_for_scenario_use")  # Approval Batch 057 B2 (Ajit, 2026-12-09)
        self.assertEqual(self.m["approval_batch"], "batch_057")
        for block in (self.m["ration_response"]["marginal_fcr"], self.m["ration_response"]["maintenance_feed"],
                      self.m["temperature_response"]):
            self.assertIn(block["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))
            self.assertIn("confidence_reason", block["review_metadata"])
            self.assertIn("corroboration", block["review_metadata"])

    def test_species_loader(self):
        self.assertEqual(fg.load_model(species="fish_common_carp"), self.m)
        self.assertEqual(fg.load_model()["model_id"], fg.MODEL_ID)

    def test_tau_shape(self):
        self.assertAlmostEqual(fg.temperature_factor(30.6, self.m), 1.0)
        self.assertEqual(fg.temperature_factor(10.0, self.m), 0.0)
        self.assertEqual(fg.temperature_factor(36.2, self.m), 0.0)
        self.assertLess(fg.temperature_factor(17.0, self.m), fg.temperature_factor(23.0, self.m))

    def test_intake_is_table_times_fraction_and_stops_cold(self):
        cap = fg.intake_capacity_g(30.0, 24.0, self.m) / 30.0 * 100.0
        self.assertAlmostEqual(cap, 8.0 * 0.78, places=6)
        self.assertEqual(fg.intake_capacity_g(30.0, 7.0, self.m), 0.0)
        self.assertEqual(fg.intake_capacity_g(30.0, 36.5, self.m), 0.0)

    def test_upkeep_from_fao_catabolism(self):
        up = fg.maintenance_feed_g(40.0, 23.0, self.m) / 40.0 * 100.0
        self.assertAlmostEqual(up, 0.276, places=2)
        self.assertGreater(fg.maintenance_feed_g(40.0, 23.0, self.m, m_ref=0.017), fg.maintenance_feed_g(40.0, 23.0, self.m))

    def test_cool_water_converts_worse(self):
        self.assertAlmostEqual(fg.marginal_fcr_at(23.0, self.m), 1.52)
        self.assertAlmostEqual(fg.marginal_fcr_at(17.0, self.m), 2.5)
        self.assertAlmostEqual(fg.marginal_fcr_at(30.0, self.m), 1.52)

    def test_huisman_fit(self):
        err23 = [math.log(tank_group(self.m, *row[:3], 23.0) / row[3]) ** 2 for row in HUISMAN_23]
        self.assertLess(math.sqrt(sum(err23) / len(err23)), 0.08)
        for row in HUISMAN_17:
            self.assertLess(abs(math.log(tank_group(self.m, *row[:3], 17.0) / row[3])), 0.12)

    def test_plan_offers_no_more_than_capacity(self):
        p = fsch.daily_plan("fish_common_carp", 40.0, 10, 24.0)
        self.assertLessEqual(p["ration_pct_bw"], fg.intake_capacity_g(40.0, 24.0, self.m) / 40.0 * 100.0 + 1e-9)


class CarpYearRunTests(unittest.TestCase):
    def test_carp_runs_and_tilapia_is_default(self):
        sc = json.loads((ROOT / "data/simulation/scenarios/basil_raft_crop_cycle_ph_swing.json").read_text(encoding="utf-8"))
        self.assertEqual(nb.fish_key(sc), "tilapia")
        carp = copy.deepcopy(sc)
        carp["fish_batch"]["species_id"] = "fish_common_carp"
        res = nb.run(carp, {"source": "feeding_schedule"}, tanks=4, beds=4)
        self.assertGreater(res["fish"]["harvest_kg_per_year"], 0)
        self.assertIsNotNone(res["fish"]["cycle_days_stock_to_market"])
        self.assertGreater(res["plants"]["harvest_kg_per_year"], 0)


if __name__ == "__main__":
    unittest.main()
