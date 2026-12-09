"""Tests for the full-cycle timeline and its sequencing (src/cycle_timeline.py, Approval Batch 054)."""
from __future__ import annotations

import json
import sys
import unittest
from importlib import util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import cycle_timeline as ct  # noqa: E402
import planting_schedule as ps  # noqa: E402

RUN = json.loads((ROOT / "runs" / "cycle_timeline.json").read_text(encoding="utf-8"))
FACTS = ROOT / "data" / "knowledge" / "atomic_facts" / "cycle_timeline_facts.json"


def unit_scenario() -> dict:
    cfg = RUN["cycle_timeline"]
    sc = json.loads((ROOT / cfg["scenario"]).read_text(encoding="utf-8"))
    return ps.unit_scenario(sc, cfg["unit"]["fish_tank_volume_l"])


FEED = {"source": "feeding_schedule"}


class CriticalPathTests(unittest.TestCase):
    def test_simple_chain_and_slack(self):
        r = ct.critical_path({"a": {"days": 3, "after": []}, "b": {"days": 5, "after": [["a", 0]]},
                              "c": {"days": 1, "after": [["a", 2]]},
                              "end": {"days": 0, "after": [["b", 0], ["c", 0]]}})
        self.assertEqual(r["end_day"], 8)
        self.assertEqual(r["critical_path"], ["a", "b", "end"])
        self.assertEqual(r["steps"]["c"]["earliest_start"], 5)
        self.assertEqual(r["steps"]["c"]["slack"], 2)

    def test_loop_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "loop"):
            ct.critical_path({"a": {"days": 1, "after": [["b", 0]]}, "b": {"days": 1, "after": [["a", 0]]}})

    def test_missing_step_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "missing"):
            ct.critical_path({"a": {"days": 1, "after": [["ghost", 0]]}})

    def test_lead_step_starts_before_its_successor_and_never_delays_it(self):
        r = ct.critical_path({"cycle": {"days": 30, "after": []},
                              "nursery": {"days": 84, "after": [], "lead": True},
                              "stock": {"days": 0, "after": [["cycle", 0], ["nursery", 0]]}})
        self.assertEqual(r["steps"]["stock"]["earliest_start"], 30)
        self.assertEqual(r["steps"]["nursery"]["earliest_start"], -54)
        self.assertNotIn("nursery", r["critical_path"])


class TimelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sc = unit_scenario()
        cls.base = ct.build(cls.sc, FEED, "basil", temp_c=28)

    def test_order_holds(self):
        m = self.base["milestones"]
        self.assertLess(m["first_sowing"], m["first_plant_harvest"])
        self.assertLessEqual(m["first_fish_stocked"], m["all_tanks_stocked"])
        self.assertLess(m["all_tanks_stocked"], m["first_fish_harvest"])
        self.assertEqual(m["full_rhythm"], max(m["first_fish_harvest"], self.base["plants"]["transplant_days"][-1]
                                               + self.base["plants"]["crop_cycle_days"]))

    def test_fishless_stocks_after_fill_and_cycling(self):
        m, i = self.base["milestones"], self.base["inputs"]
        self.assertEqual(m["first_fish_stocked"], i["fill_days"] + self.base["biofilter"]["ready_day_of_cycling"])

    def test_matches_planting_schedule_fish_rhythm(self):
        fish = ps.fish_side(self.sc, FEED, 4, water_temp=28)
        self.assertEqual(self.base["fish"]["cycle_days"], fish["cycle_days_stock_to_market"])
        self.assertAlmostEqual(self.base["fish"]["stagger_days"], fish["harvest_interval_days"], delta=1)
        self.assertEqual(self.base["milestones"]["first_fish_harvest"],
                         self.base["milestones"]["first_fish_stocked"] + self.base["fish"]["cycle_days"])

    def test_critical_path_starts_with_fill_and_cycling(self):
        path = self.base["sequencing"]["critical_path"]
        self.assertEqual(path[:3], ["fill_and_test", "biofilter_cycling", "stock_tank_1"])
        self.assertEqual(path[-1], "full_rhythm")
        for sid in path:
            self.assertEqual(self.base["sequencing"]["steps"][sid]["slack"], 0)

    def test_follow_feed_keeps_weekly_places_in_the_rotation(self):
        p = self.base["plants"]
        slot = p["groups"] * p["interval_days"]
        first = p["transplant_days"][0]
        places = [(d - first) % slot for d in p["transplant_days"]]
        for d in p["transplant_days"]:
            self.assertEqual((d - first) % p["interval_days"], 0)
        self.assertEqual(len(set(places)), p["groups"])

    def test_follow_feed_keeps_feed_above_band_at_each_transplant(self):
        p = self.base["plants"]
        for w in self.base["weekly"]:
            if w["groups_planted"] and w["day"] in p["transplant_days"]:
                self.assertGreaterEqual(w["feed_g_per_planted_m2"], p["ratio_low_g_m2_day"])

    def test_weekly_pace_plants_earlier_than_feed_supports(self):
        r = ct.build(self.sc, FEED, "basil", temp_c=28, plant_pace="weekly")
        self.assertLess(r["milestones"]["all_groups_planted"], self.base["milestones"]["all_groups_planted"])
        short = [w for w in r["weekly"] if w["feed_g_per_planted_m2"] is not None
                 and w["feed_g_per_planted_m2"] < r["plants"]["ratio_low_g_m2_day"]]
        self.assertTrue(short)

    def test_own_nursery_starts_before_build_done(self):
        r = ct.build(self.sc, FEED, "basil", temp_c=28, fish_supply="own_nursery_from_fry_separate")
        self.assertLess(r["milestones"]["fingerlings_start"], 0)
        self.assertEqual(r["milestones"]["first_fish_stocked"], self.base["milestones"]["first_fish_stocked"])

    def test_cool_water_is_slower(self):
        r = ct.build(self.sc, FEED, "basil", temp_c=22)
        self.assertGreater(r["milestones"]["full_rhythm"], self.base["milestones"]["full_rhythm"])

    def test_gaps_are_reported(self):
        self.assertTrue(any("build time" in g for g in self.base["gaps"]))
        self.assertTrue(any("purchase lead time" in g for g in self.base["gaps"]))

    def test_nursery_in_unit_waits_for_the_biofilter(self):
        r = ct.build(self.sc, FEED, "basil", temp_c=28, fish_supply="own_nursery_from_fry_in_unit")
        self.assertEqual(r["milestones"]["first_fish_stocked"], self.base["milestones"]["first_fish_stocked"] + 84)

    def test_bigger_fish_bought_shorten_the_fish_cycle(self):
        r = ct.build(self.sc, FEED, "basil", temp_c=28, fish_supply="buy_stocker_100g")
        self.assertLess(r["fish"]["cycle_days"], self.base["fish"]["cycle_days"])
        self.assertLess(r["milestones"]["full_rhythm"], self.base["milestones"]["full_rhythm"])

    def test_plugs_matter_only_when_the_nursery_is_on_the_path(self):
        fi = {"id": "fish_in_stagger", "kind": "fish_in_stagger"}
        kw = dict(temp_c=28, start_method=fi, plant_pace="weekly")
        seeds = ct.build(self.sc, FEED, "basil", plant_supply="seeds_nursery_after_build", **kw)
        plugs = ct.build(self.sc, FEED, "basil", plant_supply="buy_plugs", **kw)
        self.assertLess(plugs["milestones"]["first_plant_harvest"], seeds["milestones"]["first_plant_harvest"])
        base_plugs = ct.build(self.sc, FEED, "basil", temp_c=28, plant_supply="buy_plugs")
        self.assertEqual(base_plugs["milestones"]["full_rhythm"], self.base["milestones"]["full_rhythm"])

    def test_every_supply_option_runs_and_unknowns_are_gaps(self):
        model = ct.load_model()
        for fid in model["supply_options"]["fish"]:
            r = ct.build(self.sc, FEED, "basil", temp_c=28, fish_supply=fid)
            self.assertGreater(r["milestones"]["full_rhythm"], 0)
        r = ct.build(self.sc, FEED, "basil", temp_c=28, plant_supply="buy_plugs")
        self.assertTrue(any("availability is a gap" in g for g in r["gaps"]))


class RunFileAndCanonTests(unittest.TestCase):
    def test_script_runs_one_case(self):
        spec = util.spec_from_file_location("ct_script", ROOT / "scripts" / "cycle_timeline.py")
        mod = util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        small = json.loads(json.dumps(RUN))
        small["cycle_timeline"].update(cases=small["cycle_timeline"]["cases"][:1], crops=["basil"])
        result = mod.run_spec(small)
        self.assertEqual(result["estimate_status"], "scenario_estimate")
        self.assertIn("Critical path", "\n".join(mod.summary_lines(result)))

    def test_truths_are_candidates_with_reliability(self):
        facts = json.loads(FACTS.read_text(encoding="utf-8"))["facts"]
        self.assertEqual([f["fact_id"] for f in facts], [f"CYT_{i:04d}" for i in range(1, 10)])
        for f in facts:
            # Approval Batch 054 (Ajit, 2026-12-08 and 2026-12-09) accepted CYT_0001-0003 and CYT_0008; the rest stay candidates.
            if f["fact_id"] in {"CYT_0001", "CYT_0002", "CYT_0003", "CYT_0008"}:
                self.assertEqual(f["status"], "accepted")
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit")
            else:
                self.assertEqual(f["status"], "provisional")
            self.assertIn(f["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))
            self.assertIn("corroboration", f["review_metadata"])

    def test_model_names_only_known_truths(self):
        import re
        text = (ROOT / "data" / "knowledge" / "models" / "cycle_timeline_models.json").read_text(encoding="utf-8")
        ids = set(re.findall(r"\b[A-Z]{2,5}_\d{4}\b", text))
        known = set()
        for p in (ROOT / "data" / "knowledge" / "atomic_facts").glob("*.json"):
            known |= set(re.findall(r'"fact_id": "([A-Z_0-9]+)"', p.read_text(encoding="utf-8")))
        self.assertFalse(ids - known, ids - known)


if __name__ == "__main__":
    unittest.main()
