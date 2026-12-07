"""Raft bed calculator: layout, holes per crop, lift check, spares, bad inputs (Approval Batch 049)."""
import importlib.util
import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import raft_bed as rb  # noqa: E402

FACTS = ROOT / "data" / "knowledge" / "atomic_facts" / "raft_bed_facts.json"
CANDIDATES = ROOT / "data" / "catalog" / "candidates_batch_049_v0.jsonl"


class LayoutTests(unittest.TestCase):
    def test_rafts_cover_the_area_and_fit_the_trough(self):
        p = rb.plan("lettuce", 10.84, trough_width_m=1.22)
        raft_area = 1.22 * 0.61
        self.assertEqual(p["layout"]["rafts_in_beds"], math.ceil(10.84 / raft_area))
        self.assertEqual(p["layout"]["rafts_across"], 2)
        self.assertGreaterEqual(p["layout"]["bed_area_m2"], p["layout"]["raft_cover_m2"])
        self.assertEqual(p["estimate_status"], "scenario_estimate")

    def test_trough_length_splits_into_troughs(self):
        p = rb.plan("lettuce", 10.84, trough_width_m=1.22, trough_length_m=3.0)
        self.assertEqual(p["layout"]["rafts_along"], 2)
        self.assertEqual(p["layout"]["troughs"], math.ceil(math.ceil(15 / 2) / 2))

    def test_holes_follow_catalog_density(self):
        lettuce = rb.plan("lettuce", 10.84)
        coriander = rb.plan("coriander", 10.84)
        self.assertEqual(lettuce["holes"]["holes_per_raft"], round(30 * 1.22 * 0.61))
        self.assertEqual(coriander["holes"]["holes_per_raft"], 36)  # CORI_0001: 36 cells per 61 x 122 cm raft

    def test_water_depth_defaults_to_catalog_rule(self):
        p = rb.plan("basil", 5.0)
        self.assertAlmostEqual(p["layout"]["water_depth_m"], 0.317)


class LiftTests(unittest.TestCase):
    def test_raft_floats_and_lift_is_not_the_limit(self):
        p = rb.plan("lettuce", 10.84, material="eps_board", thickness_m=0.04)
        for case in p["lift"]["cases"].values():
            self.assertTrue(case["floats"])
            self.assertLess(case["draft_mm"], 20)

    def test_wet_case_carries_more_than_data_sheet(self):
        cases = rb.plan("basil", 5.0, material="eps_board", thickness_m=0.04)["lift"]["cases"]
        self.assertGreater(cases["wet_home_cut"]["mass_carried_kg_m2"], cases["data_sheet"]["mass_carried_kg_m2"])

    def test_thin_raft_with_heavy_load_sinks(self):
        model = rb.load_json(rb.MODEL_PATH)
        out = rb.lift(model["materials"]["eps_board"], 0.005, {"low": 6.0, "high": 6.0}, 0.5)
        self.assertFalse(out["cases"]["data_sheet"]["floats"])

    def test_large_raft_is_heavier_to_lift(self):
        small = rb.plan("lettuce", 10.84)["harvest_mass_per_raft_kg"]
        large = rb.plan("lettuce", 10.84, raft_size="large_4x8ft", trough_width_m=1.22, thickness_m=0.038)["harvest_mass_per_raft_kg"]
        self.assertGreater(large, 3 * small)


class SpareTests(unittest.TestCase):
    def test_rinse_needs_no_spares_and_drying_needs_one_group(self):
        wet = rb.plan("lettuce", 10.84, wash="rinse_wet")
        dry = rb.plan("lettuce", 10.84, wash="sanitise_and_dry")
        self.assertEqual(wet["spares"]["spare_rafts"], 0)
        self.assertEqual(dry["spares"]["spare_rafts"], dry["rotation"]["rafts_per_group"])

    def test_basil_rafts_wash_only_at_replanting(self):
        p = rb.plan("basil", 10.84)
        self.assertEqual(p["rotation"]["raft_wash_every_days"], 28 * 4)


class BadInputTests(unittest.TestCase):
    def test_bad_inputs_raise(self):
        with self.assertRaises(ValueError):
            rb.plan("lettuce", 0)
        with self.assertRaises(ValueError):
            rb.plan("lettuce", 5, thickness_m=0)
        with self.assertRaises(ValueError):
            rb.plan("lettuce", 5, trough_width_m=0.3)
        with self.assertRaises(ValueError):
            rb.plan("lettuce", 5, planting_interval_days=0)
        for kw in ({"raft_size": "huge"}, {"material": "wood"}, {"wash": "boil"}):
            with self.assertRaises(KeyError):
                rb.plan("lettuce", 5, **kw)
        with self.assertRaises(KeyError):
            rb.plan("no_such_crop", 5)


class RunFileTests(unittest.TestCase):
    def test_run_file_gives_every_crop_and_raft_case(self):
        spec = importlib.util.spec_from_file_location("raft_bed_run", ROOT / "scripts" / "raft_bed.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        run = json.loads((ROOT / "runs" / "raft_bed.json").read_text(encoding="utf-8"))
        result = mod.run_spec(run)
        self.assertEqual(len(result["cases"]), len(run["raft_bed"]["crops"]) * len(run["raft_bed"]["rafts"]))
        self.assertTrue(mod.summary_lines(result))


class TruthTests(unittest.TestCase):
    def test_truths_are_batch_049_truths(self):
        # Approval Batch 049 (Ajit, 2026-12-07) accepted 7 of the 11; the rest stay candidates.
        accepted = {"RAFT_0001", "RAFT_0002", "RAFT_0003", "RAFT_0005", "RAFT_0008", "RAFT_0009", "RAFT_0010"}
        facts = json.loads(FACTS.read_text(encoding="utf-8"))["facts"]
        self.assertEqual([f["fact_id"] for f in facts], [f"RAFT_{i:04d}" for i in range(1, len(facts) + 1)])
        for f in facts:
            self.assertEqual(f["approval_batch"], "batch_049")
            if f["fact_id"] in accepted:
                self.assertEqual(f["status"], "accepted")
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit")
            else:
                self.assertEqual(f["status"], "provisional")
            self.assertIn(f["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))
            self.assertIn(f["review_metadata"]["corroboration"]["status"], ("corroborated", "single_source", "conflicting"))

    def test_model_truth_ids_exist(self):
        ids = {f["fact_id"] for f in json.loads(FACTS.read_text(encoding="utf-8"))["facts"]}
        text = rb.MODEL_PATH.read_text(encoding="utf-8")
        import re
        for tid in set(re.findall(r"RAFT_\d{4}", text)):
            self.assertIn(tid, ids)


class PriceCandidateTests(unittest.TestCase):
    def test_prices_carry_reliability_and_tax_views(self):
        rows = [json.loads(x) for x in CANDIDATES.read_text(encoding="utf-8").splitlines() if x.strip()]
        priced = [r for r in rows if r["kind"] != "gap"]
        self.assertTrue(priced)
        for r in priced:
            with self.subTest(item=r["item_id"]):
                for key in ("source_id", "source_gate_reason", "confidence_reason", "urls", "excludes"):
                    self.assertTrue(r.get(key), key)
                self.assertIn("vat_included", r["tax"])
                self.assertFalse(r["wired_into_catalog"])
                self.assertLessEqual(r["price_low"], r["price_high"])
                if r["tax"]["vat_rate"] is None:
                    self.assertIsNone(r["price_ex_vat"])
                else:
                    self.assertLessEqual(r["price_ex_vat"]["low"], r["price_incl_vat"]["high"])


if __name__ == "__main__":
    unittest.main()
