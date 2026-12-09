"""Harvest options in the year run: purge days, empty days, sequential rearing (candidate, Approval Batch 061)."""

import copy
import importlib.util
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import nitrogen_balance as nb  # noqa: E402

BASIL = ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle_ph_swing.json"
RUN_FILE = ROOT / "runs" / "harvest_rhythm.json"
FACTS = ROOT / "data" / "knowledge" / "atomic_facts" / "harvest_stocking_facts.json"
FACTS_DIR = FACTS.parent
PLAN = {"source": "feeding_schedule"}


def scenario() -> dict:
    s = json.loads(BASIL.read_text(encoding="utf-8"))
    s["system"]["water_volume_l"] += 4700 - s["system"]["fish_tank_volume_l"]
    s["system"]["fish_tank_volume_l"] = 4700
    return s


def load_script():
    spec = importlib.util.spec_from_file_location("harvest_rhythm", ROOT / "scripts" / "harvest_rhythm.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class PolicyTests(unittest.TestCase):
    def test_defaults_keep_the_approved_run(self):
        self.assertEqual(nb.harvest_policy(None), {"purge_days": 0, "fallow_days": 0, "cohorts_per_tank": 1})

    def test_bad_values_are_refused(self):
        for bad in ({"purge_days": -1}, {"fallow_days": -2}, {"cohorts_per_tank": 0}):
            with self.assertRaises(ValueError):
                nb.harvest_policy(bad)

    def test_peak_load_of_one_group_is_the_harvest_weight(self):
        path = [50.0, 100.0, 200.0, 500.0]
        self.assertEqual(nb.peak_tank_load_g(path, 0, 0, 1), 500.0)
        # Three groups a third of the cycle apart: the tank never holds three market-size fish.
        self.assertLess(nb.peak_tank_load_g(path, 0, 0, 3), 3 * 500.0)


class RunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        s = scenario()
        cls.base = nb.run(copy.deepcopy(s), PLAN, tanks=4, beds=4, mortality=None)
        cls.empty_harvest = nb.run(copy.deepcopy(s), PLAN, tanks=4, beds=4, mortality=None, harvest={})
        cls.purge = nb.run(copy.deepcopy(s), PLAN, tanks=4, beds=4, mortality=None, harvest={"purge_days": 5})
        cls.fallow = nb.run(copy.deepcopy(s), PLAN, tanks=4, beds=4, mortality=None,
                            harvest={"purge_days": 5, "fallow_days": 7})
        cls.seq = nb.run(copy.deepcopy(s), PLAN, tanks=4, beds=4, mortality=None, harvest={"cohorts_per_tank": 3})

    def test_empty_options_change_nothing(self):
        self.assertEqual(self.base["fish"], self.empty_harvest["fish"])
        self.assertEqual(self.base["plants"], self.empty_harvest["plants"])

    def test_purge_days_lengthen_the_cycle_and_stop_feed(self):
        cyc = self.base["fish"]["cycle_days_stock_to_market"]
        self.assertEqual(self.purge["fish"]["full_cycle_days"], cyc + 5)
        for h in self.purge["fish"]["harvests"]:
            self.assertGreaterEqual(h["days_in_tank"], cyc + 5)
        self.assertLess(self.purge["feed_ratio"]["min_g_m2_day"], self.base["feed_ratio"]["min_g_m2_day"])
        self.assertLess(self.purge["fish"]["harvest_kg_per_year"], self.base["fish"]["harvest_kg_per_year"])

    def test_empty_days_count_each_restock_once(self):
        f = self.fallow["fish"]
        self.assertEqual(f["full_cycle_days"], self.base["fish"]["cycle_days_stock_to_market"] + 12)
        per_cycle = f["fingerlings_per_year"] / f["harvested_fish_per_year"]
        self.assertAlmostEqual(per_cycle, 1.0, delta=0.3)

    def test_sequential_rearing_holds_more_fish_inside_the_limit(self):
        self.assertLess(self.seq["inputs"]["fish_per_tank"], self.base["inputs"]["fish_per_tank"])
        self.assertGreater(self.seq["fish"]["harvest_kg_per_year"], self.base["fish"]["harvest_kg_per_year"])
        self.assertLessEqual(self.seq["fish"]["max_density_share_of_limit"], 1.0)
        self.assertEqual(len({h["cohort"] for h in self.seq["fish"]["harvests"]}), 12)
        self.assertEqual({h["tank"] for h in self.seq["fish"]["harvests"]}, {1, 2, 3, 4})


class ScriptAndFactTests(unittest.TestCase):
    def test_run_file_cases(self):
        res = load_script().run_spec(json.loads(RUN_FILE.read_text(encoding="utf-8")))
        self.assertEqual(res["estimate_status"], "scenario_estimate")
        ids = [c["id"] for c in res["cases"]]
        self.assertEqual(ids[0], "restock_same_day")
        self.assertIn("sequential_4x3", ids)
        self.assertEqual(res["cases"][0]["vs_first_case"]["fish_harvest_kg_per_year_pct"], 0.0)
        self.assertTrue(load_script().summary_lines(res))

    def test_parts_follow_the_pattern(self):
        res = load_script().run_spec(json.loads(RUN_FILE.read_text(encoding="utf-8")))
        by_id = {c["id"]: c for c in res["cases"]}
        whole, seq = by_id["restock_same_day"], by_id["sequential_4x3"]
        ids = lambda c: {p["part_id"] for p in c["parts"]}  # noqa: E731
        self.assertIn("holding_tank", ids(whole))
        self.assertNotIn("grader", ids(whole))
        self.assertTrue({"purge_tank", "grader", "quarantine_tank", "stunning_tool"} <= ids(seq))
        self.assertNotIn("holding_tank", ids(seq))
        hold = next(p for p in whole["parts"] if p["part_id"] == "holding_tank")
        self.assertEqual(hold["volume_l"], round(whole["fish_tank_volume_l_each"]))
        self.assertGreater(seq["air_and_power_cut"]["backup_air_rated_w"], whole["air_and_power_cut"]["backup_air_rated_w"])
        five = res["fifth_tank"]
        self.assertGreater(five["fish_kg_per_year_recovered"], 0)
        self.assertEqual(set(five["tank_price"]), {"netherlands", "india"})

    def test_problem_ids_are_unique(self):
        guide = json.loads((ROOT / "data" / "game" / "problem_guide_v0.json").read_text(encoding="utf-8"))
        ids = [p["problem_id"] for p in guide["problems"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_price_candidates_carry_tax_views_and_reliability(self):
        lines = (ROOT / "data" / "catalog" / "candidates_batch_061_v0.jsonl").read_text(encoding="utf-8").splitlines()
        for item in map(json.loads, lines):
            self.assertEqual(item["status"], "candidate", item["item_id"])
            self.assertIn(item["source_tier"], ("tier_1", "tier_2", "tier_3"))
            self.assertIn(item["corroboration"]["status"], ("corroborated", "single_source", "conflicting"))
            self.assertLessEqual(item["price_ex_vat"]["low"], item["price_incl_vat"]["high"])
            self.assertFalse(item["wired_into_catalog"])

    def test_truths_are_candidates_with_reliability(self):
        facts = json.loads(FACTS.read_text(encoding="utf-8"))["facts"]
        self.assertEqual([f["fact_id"] for f in facts], [f"HSOP_{i:04d}" for i in range(1, 10)])
        for f in facts:
            # Approval Batch 061 (Ajit, 2026-12-09) kept HSOP_0003 and HSOP_0004 as candidates (FAO via a mirror).
            if f["fact_id"] in {"HSOP_0003", "HSOP_0004"}:
                self.assertEqual(f["status"], "provisional", f["fact_id"])
                self.assertEqual(f["provisional_reason"], "candidate_pending_user_review", f["fact_id"])
            else:
                self.assertEqual(f["status"], "accepted", f["fact_id"])
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit", f["fact_id"])
            self.assertEqual(f["approval_batch"], "batch_061", f["fact_id"])
            rm = f["review_metadata"]
            self.assertIn(rm["source_gate"], ("trusted", "conditional"))
            self.assertTrue(rm["confidence_reason"])
            self.assertIn(rm["corroboration"]["status"], ("corroborated", "single_source", "conflicting"))

    def test_model_and_guide_ids_exist(self):
        known = set()
        for path in FACTS_DIR.glob("*.json"):
            known |= {f["fact_id"] for f in json.loads(path.read_text(encoding="utf-8")).get("facts", [])}
        model = json.dumps(nb.load_model()["harvest_options"]) + (ROOT / "data" / "knowledge" / "models" /
                                                                   "restock_parts_models.json").read_text(encoding="utf-8")
        guide = json.loads((ROOT / "data" / "game" / "problem_guide_v0.json").read_text(encoding="utf-8"))
        cards = json.dumps([p for p in guide["problems"]
                            if p["problem_id"] in ("stocking_shock", "sequential_rearing_stunted_fish")])
        for text in (model, cards):
            for fid in re.findall(r"\b[A-Z]{2,5}_\d{4}\b", text):
                self.assertIn(fid, known, fid)


if __name__ == "__main__":
    unittest.main()
