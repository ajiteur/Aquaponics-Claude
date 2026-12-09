"""Feeding schedule, nursery conditions and problem guide (candidates, Approval Batch 039)."""

import copy
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import feeding_schedule as fsch  # noqa: E402
import game_step  # noqa: E402
import simulate_day  # noqa: E402

FACTS_DIR = ROOT / "data" / "knowledge" / "atomic_facts"
GUIDE = ROOT / "data" / "game" / "problem_guide_v0.json"
NURSERY = ROOT / "data" / "knowledge" / "models" / "nursery_condition_models.json"
# Truth ids from another open batch that are cited before their file reaches this branch.
PENDING_PREFIXES = {"FFP"}
ID = re.compile(r"\b([A-Z]+)_\d{4}\b")


def all_fact_ids() -> set[str]:
    ids = set()
    for path in FACTS_DIR.glob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        facts = data.get("facts", []) if isinstance(data, dict) else data
        ids.update(f.get("fact_id") for f in facts if isinstance(f, dict))
    return ids


class TilapiaPlanTests(unittest.TestCase):
    def test_full_ration_meals_times_pellet(self):
        p = fsch.daily_plan("fish_tilapia", 80.0, 100, 28.0, 5.5)
        self.assertEqual(p["ration_pct_bw"], 2.25)  # SRAC 282 75-150 g band midpoint
        self.assertAlmostEqual(p["feed_kg_per_day"], 0.18)
        self.assertEqual(p["meals_per_day"], 3)
        self.assertEqual(p["meal_times"], ["08:00", "13:00", "18:00"])
        self.assertEqual(p["pellet"], "1/8 inch (3 mm)")
        self.assertEqual(p["status"], "full")

    def test_cool_water_reduces(self):
        p = fsch.daily_plan("fish_tilapia", 80.0, 100, 22.0)
        self.assertEqual(p["status"], "reduced")
        self.assertAlmostEqual(p["appetite_share"], 3.0 * 0.674 / 2.25, places=3)  # high band x f_T(22 C) / midpoint

    def test_stop_rules(self):
        self.assertEqual(fsch.daily_plan("fish_tilapia", 80.0, 100, 28.0, 2.5)["status"], "stopped")
        cold = fsch.daily_plan("fish_tilapia", 80.0, 100, 17.0)
        self.assertEqual((cold["status"], cold["meals_per_day"], cold["meal_times"]), ("stopped", 0, []))

    def test_fry_get_more_meals(self):
        self.assertEqual(fsch.daily_plan("fish_tilapia", 0.5, 1000, 28.0)["meals_per_day"], 8)
        self.assertEqual(fsch.daily_plan("fish_tilapia", 300.0, 10, 28.0)["meals_per_day"], 2)

    def test_uvi_grow_out_unchanged(self):
        """The plan only caps the ration at appetite, so UVI 79 g -> 168 d at 28 C matches the size-table run."""
        import fish_growth as fg
        m = fg.load_model()
        v = m["validation"]["uvi_growout"]
        w_plan = w_table = v["start_g"]
        for _ in range(v["days"]):
            feed = fsch.daily_plan("fish_tilapia", w_plan, 1, 28.0, growth_model=m)["feed_kg_per_day"] * 1000
            w_plan += fg.fish_day(feed, w_plan, 28.0, m)["gain_g"]
            w_table += fg.fish_day(w_table * fg.feeding_rate_pct(w_table, m) / 100, w_table, 28.0, m)["gain_g"]
        self.assertLess(abs(w_plan / w_table - 1.0), 0.05)

    def test_custom_window(self):
        self.assertEqual(fsch.meal_times(2, (9.0, 16.0)), ["09:00", "16:00"])


class CarpPlanTests(unittest.TestCase):
    def test_table_and_stop(self):
        p = fsch.daily_plan("fish_common_carp", 30.0, 50, 24.0)
        # Table 8 % (FEED_0008), capped at the growth model's intake capacity 8 x 0.78 (Batch 057).
        self.assertEqual(fsch.carp_table_pct(30.0, 24.0, fsch.load_model()["species"]["common_carp"]["ration"]), 8.0)
        self.assertAlmostEqual(p["ration_pct_bw"], 6.24, places=2)
        self.assertEqual(p["confidence"], "low")
        self.assertTrue(any("UQ-025" in r for r in p["reasons"]))
        self.assertEqual(fsch.daily_plan("fish_common_carp", 30.0, 50, 7.0)["status"], "stopped")

    def test_unknown_species(self):
        with self.assertRaises(KeyError):
            fsch.daily_plan("fish_trout", 30.0, 10, 15.0)


class EngineAndGameTests(unittest.TestCase):
    def test_engine_feeds_the_plan(self):
        sc = json.loads((ROOT / "data/simulation/scenarios/basil_raft_crop_cycle_ph_swing.json").read_text(encoding="utf-8"))
        sc["feeding"]["feed_rate_source"] = "feeding_schedule"
        simulate_day.step_day(sc)
        d = sc["derived"]
        self.assertEqual(d["fish_feed_rate_basis"], "feeding_schedule_v0_candidate")
        self.assertAlmostEqual(d["fish_feed_rate_percent_body_weight"], d["feeding_plan"]["ration_pct_bw"], places=3)

    def test_game_plan_option_and_back(self):
        sc = game_step.start("tilapia_basil_coupled", site="karnataka")
        # Starter unit (Batch 041): staggered tanks; the plan's meals are those of the biggest tank.
        biggest = max(sc["fish_batch"]["cohorts"], key=lambda c: c["total_biomass_kg"])
        expected = fsch.daily_plan("fish_tilapia", biggest["average_weight_g"], biggest["count"], 28.0)["meal_times"]
        day = game_step.play_day(sc, {"feed": "plan"})
        self.assertEqual(day["settings"]["feed"], "plan")
        self.assertEqual(sc["derived"]["fish_feed_rate_basis"], "feeding_schedule_v0_candidate")
        self.assertEqual(day["snapshot"]["layers"]["fish"]["meal_times"]["value"], ", ".join(expected))
        game_step.play_day(sc, {"feed": 1})
        self.assertEqual(sc["derived"]["fish_feed_rate_basis"], "scenario_direct_input")

    def test_nursery_conditions_in_game(self):
        sc = game_step.start("tilapia_lettuce_coupled")
        day = game_step.play_day(sc)
        c = day["nursery_conditions"]
        self.assertEqual(c["targets"]["germination_temp_c"], {**c["targets"]["germination_temp_c"], "low": 13.0, "high": 24.0})
        self.assertIn(c["germination_air_check"], ("in_range", "too_warm", "too_cool"))
        self.assertIsNone(game_step.nursery_conditions("spinach", 20.0))


class EvidenceLinkTests(unittest.TestCase):
    def check_ids(self, text: str, where: str):
        known = all_fact_ids()
        prefixes = {i.split("_")[0] for i in known if i}
        for m in ID.finditer(text):
            fid, prefix = m.group(0), m.group(1)
            if prefix in prefixes:
                self.assertIn(fid, known, f"{where}: {fid} is not a truth")
            else:
                self.assertIn(prefix, PENDING_PREFIXES, f"{where}: unknown truth prefix in {fid}")

    def test_model_fact_ids_exist(self):
        self.check_ids(fsch.MODEL_PATH.read_text(encoding="utf-8"), "feeding model")
        self.check_ids(NURSERY.read_text(encoding="utf-8"), "nursery model")

    def test_guide_entries(self):
        guide = json.loads(GUIDE.read_text(encoding="utf-8"))
        stations = {a["station"] for a in game_step.load_config()["actions"]} | {"nursery", "beds"}
        rules = {r["rule_id"] for r in game_step.load_config()["problems"]}
        for p in guide["problems"]:
            terms = [c["term"] for c in p["countermeasures"]]
            self.assertIn("short", terms, p["problem_id"])
            self.assertTrue(set(terms) <= set(guide["terms"]) - {"_note"}, p["problem_id"])
            missing = [t for t in ("short", "medium", "long") if t not in terms]
            self.assertEqual(len(p["gaps"]), len(missing), p["problem_id"])
            self.assertIn(p["station"], stations)
            self.assertIn(p["phase"], ("setup", "operation"))
            self.assertTrue(set(p["game_rules"]) <= rules, p["problem_id"])
            for c in p["countermeasures"]:
                self.assertTrue(c["basis"], p["problem_id"])
                self.check_ids(c["basis"], p["problem_id"])
        for area in ("fish_feeding", "pumps_aeration", "nursery", "raft_beds", "fish_health", "plant_health"):
            phases = {p["phase"] for p in guide["problems"] if p["area"] == area}
            self.assertEqual(phases, {"setup", "operation"}, area)

    def test_game_card_bases(self):
        card = next(r for r in game_step.load_config()["problems"] if r["rule_id"] == "fish_appetite_low")
        for c in card["countermeasures"]:
            self.check_ids(c["basis"], "fish_appetite_low")


if __name__ == "__main__":
    unittest.main()
