"""Monthly water temperature from site climate and fish fit (Batch 057, candidate)."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import nitrogen_balance as nb  # noqa: E402
import water_temperature as wt  # noqa: E402


class WaterTemperatureTests(unittest.TestCase):
    def test_model_is_candidate_with_reliability_fields(self):
        m = wt.load_model()
        self.assertEqual(m["status"], "approved_for_scenario_use")  # Approval Batch 057 B7 (Ajit, 2026-12-09)
        self.assertEqual(m["approval"]["approved_by"], "Ajit")
        rv = m["rule"]["review_metadata"]
        for key in ("source_gate", "confidence", "confidence_reason", "corroboration"):
            self.assertIn(key, rv)
        self.assertEqual(m["rule"]["structure_offset_c"]["status"], "gap")

    def test_mean_from_extremes_and_offset(self):
        blr = wt.monthly_water_c("climate_normals_bengaluru_1991_2020")
        self.assertAlmostEqual(blr[0], (16.1 + 28.4) / 2.0, places=2)
        self.assertAlmostEqual(wt.monthly_water_c("climate_normals_bengaluru_1991_2020", 2.0)[0], blr[0] + 2.0, places=2)
        self.assertEqual(wt.monthly_water_c("climate_normals_de_bilt_1991_2020")[0], 3.6)

    def test_month_of_day(self):
        self.assertEqual(wt.month_of_day(0), 0)
        self.assertEqual(wt.month_of_day(31), 1)
        self.assertEqual(wt.month_of_day(364), 11)
        self.assertEqual(wt.month_of_day(365), 0)

    def test_fish_fit(self):
        nl = wt.site_report("climate_normals_de_bilt_1991_2020", ["tilapia", "common_carp"])["fish"]
        tilapia, carp = nl
        self.assertGreater(carp["months_fed"], tilapia["months_fed"])
        self.assertEqual(tilapia["months_in_band"], 0)
        blr = wt.site_report("climate_normals_bengaluru_1991_2020", ["tilapia", "common_carp"])["fish"]
        self.assertEqual(blr[0]["months_fed"], 12)
        self.assertGreater(blr[1]["months_in_band"], blr[0]["months_in_band"])

    def test_year_run_takes_monthly_water(self):
        f = nb.temp_function({"monthly_c": list(range(12))}, 28.0)
        self.assertEqual(f(0), 0)
        self.assertEqual(f(40), 1)
        sc = json.loads((ROOT / "data/simulation/scenarios/basil_raft_crop_cycle_ph_swing.json").read_text(encoding="utf-8"))
        warm = nb.run(copy.deepcopy(sc), {"source": "feeding_schedule"}, water_temp={"monthly_c": [28.0] * 12})
        flat = nb.run(copy.deepcopy(sc), {"source": "feeding_schedule"})
        self.assertEqual(warm["fish"]["harvest_kg_per_year"], flat["fish"]["harvest_kg_per_year"])


if __name__ == "__main__":
    unittest.main()
