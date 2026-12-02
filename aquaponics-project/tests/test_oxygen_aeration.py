import copy
import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import oxygen_aeration as oa  # noqa: E402
import configure_system as cs  # noqa: E402


class RecordTests(unittest.TestCase):
    def test_records_are_candidates_with_reliability(self):
        models = oa.load_models()
        for model_id in ("do_saturation_benson_krause", "standard_atmosphere_pressure",
                         "oxygen_demand_per_kg_feed", "aerator_field_transfer"):
            rec = models[model_id]
            self.assertEqual(rec["status"], "candidate_pending_user_review")
            for key in ("source_gate", "source_gate_reason", "confidence", "confidence_reason", "corroboration"):
                self.assertIn(key, rec["review_metadata"], f"{model_id}: {key}")
            self.assertIn(rec["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))


class SaturationTests(unittest.TestCase):
    def test_benson_krause_check_values(self):
        # USGS TM 2011.03 equations; values match the YSI table (9.09, 8.26, 7.56) to two decimals.
        for t, expected in ((20, 9.0924), (25, 8.2635), (30, 7.5588)):
            self.assertAlmostEqual(oa.do_saturation_mg_l(t), expected, places=3)
        self.assertAlmostEqual(oa.do_saturation_mg_l(25, 0.9), 7.4109, places=3)

    def test_standard_atmosphere(self):
        self.assertAlmostEqual(oa.pressure_atm_from_elevation(0), 1.0, places=6)
        self.assertAlmostEqual(oa.pressure_atm_from_elevation(914) * 101.325, 90.8, delta=0.05)

    def test_saturation_falls_with_temperature_and_altitude(self):
        p = oa.pressure_atm_from_elevation(920)
        self.assertLess(oa.do_saturation_mg_l(30, p), oa.do_saturation_mg_l(30))
        self.assertLess(oa.do_saturation_mg_l(30), oa.do_saturation_mg_l(20))


class DemandAndTransferTests(unittest.TestCase):
    def test_demand_budget(self):
        d = oa.oxygen_demand_kg_per_kg_feed()
        self.assertAlmostEqual(d["low"], 0.50, places=6)   # Timmons total
        self.assertAlmostEqual(d["high"], 1.12, places=6)  # each term at its high end
        stoich = oa.oxygen_demand_kg_per_kg_feed(protein_fraction=0.35)
        self.assertAlmostEqual(stoich["split"]["nitrifiers"]["low"], 0.35 * 0.092 * 4.18, places=6)

    def test_field_factor_matches_boyd_rule(self):
        # Boyd: field transfer at 3-4 mg/L DO is 40-60 percent of SAE (pond, warm water).
        ff = oa.field_factor(28.0, 3.5, 1.0, 0.94, 0.98)
        self.assertGreaterEqual(ff, 0.40)
        self.assertLessEqual(ff, 0.60)

    def test_no_transfer_at_or_above_saturation(self):
        self.assertEqual(oa.field_factor(30.0, 8.0, 1.0, 0.94, 0.98), 0.0)
        res = oa.aeration_energy(1.0, {"low": 30, "high": 30}, do_target_mg_l=8.0)
        self.assertIsNone(res["cases"]["mid"]["kwh_day"])

    def test_energy_ordering(self):
        res = oa.aeration_energy(10.0, {"low": 27, "high": 29}, elevation_m=0)
        k = {c: v["kwh_day"] for c, v in res["cases"].items()}
        self.assertLess(k["low_cost"], k["mid"])
        self.assertLess(k["mid"], k["high_cost"])
        high = oa.aeration_energy(10.0, {"low": 27, "high": 29}, elevation_m=920)
        self.assertGreater(high["cases"]["mid"]["kwh_day"], k["mid"])
        self.assertEqual(res["label"], "Scenario estimate, not validated.")


class ConfiguratorTests(unittest.TestCase):
    def build(self, run="configure_basil_dwc_nl"):
        return json.loads((PROJECT_ROOT / "runs" / f"{run}.json").read_text(encoding="utf-8"))["configurator"]["build"]

    def test_reported_only_by_default(self):
        res = cs.build_result(self.build(), run_simulation=False)
        mid = res["cases"]["mid"]
        self.assertGreater(mid["sizing"]["aeration_kwh_yr_oxygen_balance"], 0)
        air = [l for l in mid["components"] if l["category"] == "aeration"]
        self.assertNotIn("electricity_kwh_yr_rated", air[0])

    def test_apply_replaces_aeration_electricity(self):
        b = self.build("configure_basil_dwc_karnataka")
        b["site_models"]["oxygen_balance"]["apply_to_aeration_energy"] = True
        mid = cs.build_result(b, run_simulation=False)["cases"]["mid"]
        air = [l for l in mid["components"] if l["category"] == "aeration"][0]
        self.assertAlmostEqual(air["electricity_kwh_yr"], mid["sizing"]["aeration_kwh_yr_oxygen_balance"], delta=1.0)
        self.assertIsNotNone(air["electricity_kwh_yr_rated"])

    def test_missing_temperature_is_a_gap(self):
        b = copy.deepcopy(self.build())
        b["site_models"]["oxygen_balance"] = {"elevation_m": 0}
        res = cs.build_result(b, run_simulation=False)
        self.assertTrue(any("oxygen balance not run" in g for g in res["cases"]["mid"]["gaps"]))


if __name__ == "__main__":
    unittest.main()
