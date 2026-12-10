"""Adjacent-field solutions: candidate truths and the cost-per-kg lever arithmetic (Approval Batch 062)."""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "data" / "knowledge" / "atomic_facts" / "adjacent_field_facts.json"
RUN = ROOT / "runs" / "adjacent_fields.json"


def load_script():
    spec = importlib.util.spec_from_file_location("adjacent_fields", ROOT / "scripts" / "adjacent_fields.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


AF = load_script()


def mid(**kw):
    base = {
        "electricity_price_used": 5.0, "electricity_kwh_yr": 8760.0,
        "running": [{"line_id": "ph_base", "quantity": 100.0, "unit_price": 80.0, "cost_per_year": 8000.0},
                    {"line_id": "feed", "quantity": 1000.0, "unit_price": 50.0, "cost_per_year": 50000.0},
                    {"line_id": "water", "quantity": 200.0, "unit_price": 100.0, "cost_per_year": 20000.0}],
        "components": [{"category": "aeration", "electricity_kwh_yr": 1000.0},
                       {"category": "water_pump", "electricity_kwh_yr": 500.0}],
        "sizing": {"aeration_kwh_yr_oxygen_balance": 600.0,
                   "water_balance": {"terms_l_per_day": {"sludge_l": 100.0}}},
        "breakdown": [{"line": "running: Heating gas", "cost_per_year": 1000.0}],
    }
    base.update(kw)
    return base


class FactTests(unittest.TestCase):
    def test_every_fact_is_a_checked_candidate(self):
        facts = json.loads(FACTS.read_text(encoding="utf-8"))["facts"]
        self.assertGreaterEqual(len(facts), 17)
        for f in facts:
            with self.subTest(f["fact_id"]):
                self.assertTrue(f["fact_id"].startswith("ADJ_"))
                self.assertEqual(f["status"], "provisional")
                self.assertEqual(f["provisional_reason"], "candidate_pending_user_review")
                self.assertEqual(f["approval_batch"], "batch_062")
                self.assertIn(f["source_metadata"]["source_tier"], {"tier_1", "tier_2", "tier_3"})
                self.assertIn(f["confidence"], {"high", "medium", "low"})
                rm = f["review_metadata"]
                for key in ("source_gate", "source_gate_reason", "confidence_reason", "read_method"):
                    self.assertTrue(rm.get(key), key)
                self.assertIn(rm["corroboration"]["status"], {"corroborated", "single_source", "conflicting"})
                self.assertIn(f["source_metadata"]["source_id"], rm["corroboration"]["source_ids"])

    def test_tier_3_or_single_source_is_not_high_confidence(self):
        for f in json.loads(FACTS.read_text(encoding="utf-8"))["facts"]:
            weak = (f["source_metadata"]["source_tier"] == "tier_3"
                    or f["review_metadata"]["corroboration"]["status"] == "single_source")
            if weak:
                self.assertNotEqual(f["confidence"], "high", f["fact_id"])


class RunFileTests(unittest.TestCase):
    def test_every_number_names_its_origin(self):
        spec = json.loads(RUN.read_text(encoding="utf-8"))
        for lever in spec["adjacent_fields"]["levers"]:
            for key, value in lever.items():
                if isinstance(value, dict):
                    with self.subTest(lever=lever["lever_id"], field=key):
                        self.assertTrue(value.get("origin"))


class LeverTests(unittest.TestCase):
    def test_base_swap_uses_equivalents(self):
        lever = {"kind": "base_swap", "line": "ph_base", "equivalent_mass_ratio": {"value": 0.66},
                 "share_swapped": {"low": 0.5, "high": 1.0}, "lime_price_per_kg": {"low": 5.0, "high": 20.0}}
        low, high = AF.lever_savings(lever, mid())
        self.assertAlmostEqual(low, 50 * 80 - 50 * 0.66 * 20)
        self.assertAlmostEqual(high, 100 * 80 - 100 * 0.66 * 5)

    def test_oxygen_balance_bound_never_negative(self):
        lever = {"kind": "energy_fraction", "line": "aeration", "fraction_saved": {"low": 0.16, "high": "oxygen_balance"}}
        low, high = AF.lever_savings(lever, mid())
        self.assertAlmostEqual(low, 1000 * 5 * 0.16)
        self.assertAlmostEqual(high, 1000 * 5 * 0.4)
        undersized = mid(sizing={"aeration_kwh_yr_oxygen_balance": 5000.0,
                                 "water_balance": {"terms_l_per_day": {"sludge_l": 0.0}}})
        self.assertEqual(AF.lever_savings(lever, undersized)[1], 0.0)

    def test_heating_fraction_reads_heating_line(self):
        lever = {"kind": "energy_fraction", "line": "heating", "fraction_saved": {"low": 0.0, "high": 0.44}}
        self.assertAlmostEqual(AF.lever_savings(lever, mid())[1], 440.0)

    def test_sludge_water_bound(self):
        lever = {"kind": "sludge_water", "line": "water", "fraction_returned": {"low": 0.0, "high": 1.0}}
        self.assertAlmostEqual(AF.lever_savings(lever, mid())[1], 100 * 365 / 1000 * 100)

    def test_solar_self_use_never_exceeds_load(self):
        lever = {"kind": "solar", "sizing": "average_load", "cuf": {"value": 0.19}, "life_years": {"value": 25},
                 "om_fraction_of_capex": {"value": 0.01}, "capex_per_kw": {"low": 27090, "high": 36015},
                 "levelised_tariff_per_kwh": {"low": 2.34, "high": 3.11}}
        low, high = AF.lever_savings(lever, mid())
        gen = 1.0 * 8760 * 0.19
        self.assertLess(gen, 8760.0)
        self.assertAlmostEqual(low, gen * (5.0 - 3.11))
        self.assertAlmostEqual(high, gen * 5.0 - (27090 / 25 + 270.9))


class LiveRunTests(unittest.TestCase):
    def test_result_is_labelled_scenario_estimate(self):
        result = AF.run(json.loads(RUN.read_text(encoding="utf-8")))
        self.assertEqual(result["estimate_status"], "scenario_estimate")
        self.assertIn("not validated", result["wording"])
        for row in result["levers"]:
            self.assertLessEqual(row["saving_per_kg_plant"]["low"], row["saving_per_kg_plant"]["high"])


if __name__ == "__main__":
    unittest.main()
