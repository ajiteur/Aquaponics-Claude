"""Year-long nitrogen balance (candidate, Approval Batch 041)."""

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
import simulate_day  # noqa: E402

BASIL = ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle_ph_swing.json"
RUN_FILE = ROOT / "runs" / "nitrogen_balance_year.json"
FACTS_DIR = ROOT / "data" / "knowledge" / "atomic_facts"
OLD = {"source": "fixed_pct", "pct_body_weight": 1.0}
PLAN = {"source": "feeding_schedule"}


def scenario() -> dict:
    return json.loads(BASIL.read_text(encoding="utf-8"))


def load_script():
    spec = importlib.util.spec_from_file_location("nitrogen_balance_year", ROOT / "scripts" / "nitrogen_balance_year.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class MatchesDailyEngineTests(unittest.TestCase):
    def test_day_60_matches_simulate_day(self):
        for feeding, source in ((OLD, None), (PLAN, "feeding_schedule")):
            s = scenario()
            if source:
                s["feeding"]["feed_rate_source"] = source
            for _ in range(60):
                simulate_day.step_day(s)
                s["time"]["day"] += 1
            last = nb.run(scenario(), feeding, days=60, start_from_scenario=True)["daily"][-1]
            self.assertAlmostEqual(last["fish_biomass_kg"], s["fish_batch"]["total_biomass_kg"], delta=0.01)
            self.assertAlmostEqual(last["tan_mg_L"], s["water_state"]["tan_mg_L"], delta=0.005)
            self.assertAlmostEqual(last["nitrate_n_mg_L"], s["water_state"]["nitrate_mg_L"], delta=0.05)


class ShapeTests(unittest.TestCase):
    def test_growth_share_sums_to_one(self):
        for k in (1.0, 2.0, 3.0):
            self.assertAlmostEqual(sum(nb.growth_share(a, 28, k) for a in range(28)), 1.0)
        self.assertLess(nb.growth_share(0, 28, 3.0), nb.growth_share(27, 28, 3.0))

    def test_size_driven_exponents_come_from_the_model(self):
        crops = nb.load_model()["plant_uptake_shape"]["crops"]
        self.assertEqual(crops["basil"]["exponent_k"]["value"], 2.0)
        self.assertEqual(crops["lettuce"]["exponent_k"]["value"], 3.0)


class YearTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        s = scenario()
        cls.old = nb.run(copy.deepcopy(s), OLD)
        cls.plan = nb.run(copy.deepcopy(s), PLAN)
        cls.old_no_deaths = nb.run(copy.deepcopy(s), OLD, mortality=None)
        big = copy.deepcopy(s)
        big["system"]["fish_tank_volume_l"] = 4730.0
        big["system"]["water_volume_l"] += 2730.0
        cls.big_one = nb.run(copy.deepcopy(big), PLAN, tanks=1, beds=1)
        cls.big_stag = nb.run(copy.deepcopy(big), PLAN, tanks=4, beds=4)

    def test_plan_grows_fish_faster_on_less_feed_per_kg(self):
        self.assertLess(self.plan["fish"]["cycle_days_stock_to_market"], self.old["fish"]["cycle_days_stock_to_market"])
        self.assertLess(self.plan["fish"]["feed_per_kg_gain"], self.old["fish"]["feed_per_kg_gain"])
        self.assertGreater(self.plan["plants"]["harvest_kg_per_year"], self.old["plants"]["harvest_kg_per_year"])

    def test_starter_unit_is_short_of_nitrogen_not_over(self):
        for res in (self.old, self.plan):
            self.assertLess(res["plants"]["mean_nitrate_score"], 0.5)
            self.assertLess(res["water"]["max_load_to_capacity"], 1.0)
            self.assertLess(res["feed_ratio"]["mean_g_m2_day"], res["feed_ratio"]["uvi_design_band"]["low"])

    def test_staggering_removes_the_tan_peak(self):
        self.assertGreater(self.big_one["water"]["max_load_to_capacity"], 1.0)
        self.assertLess(self.big_stag["water"]["max_load_to_capacity"], 1.0)
        self.assertLess(self.big_stag["water"]["max_tan_mg_L"], self.big_one["water"]["max_tan_mg_L"] / 2)

    def test_plant_share_of_n_is_in_the_published_band(self):
        # NITR_0012: 9-17 % of N input ended up in plants (tilapia aquaponics, three crops).
        for res in (self.old, self.plan, self.big_stag):
            self.assertTrue(0.09 <= res["plant_uptake_share_of_tan"] <= 0.17, res["plant_uptake_share_of_tan"])

    def test_restocked_fish_are_not_counted_as_growth(self):
        self.assertAlmostEqual(self.old_no_deaths["fish"]["feed_per_kg_gain"], 1.85, delta=0.03)

    def test_deaths_are_on_by_default_and_cost_feed(self):
        # Fish deaths (candidate, Batch 043): mid case by default; dead fish ate feed but are not harvested.
        fish = self.old["fish"]
        self.assertEqual(fish["mortality_case"], "mid")
        self.assertGreater(fish["deaths_per_year"], 0)
        self.assertEqual(self.old_no_deaths["fish"]["deaths_per_year"], 0)
        self.assertGreater(fish["feed_per_kg_gain"], self.old_no_deaths["fish"]["feed_per_kg_gain"])
        self.assertLess(fish["harvest_kg_per_year"], self.old_no_deaths["fish"]["harvest_kg_per_year"])

    def test_cycle_survival_is_in_the_sourced_band(self):
        # FISH_0006 98.3 % in 168 d, FST_0008 90 % in 180 d: no lethal events at these steady conditions.
        fish = self.plan["fish"]
        survival = fish["harvested_fish_per_year"] / (fish["harvested_fish_per_year"] + fish["deaths_per_year"])
        self.assertTrue(0.90 <= survival <= 0.983, survival)
        self.assertEqual(fish["lethal_event_tank_days"], 0)


class StaggeredTanksTests(unittest.TestCase):
    """Fish cohorts in the daily engine and the game's starter unit (Batch 041 C1, C3, C4)."""

    def test_one_cohort_matches_the_single_batch(self):
        single, multi = scenario(), scenario()
        fb = multi["fish_batch"]
        fb["cohorts"] = [{"tank": 1, "tank_volume_l": 2000.0, "count": fb["count"], "age_days": 0,
                          "average_weight_g": fb["average_weight_g"], "total_biomass_kg": fb["total_biomass_kg"],
                          "restock_weight_g": 50.0, "market_weight_g": 500.0}]
        for _ in range(30):
            for s in (single, multi):
                simulate_day.step_day(s)
                s["time"]["day"] += 1
        self.assertAlmostEqual(single["fish_batch"]["total_biomass_kg"], multi["fish_batch"]["total_biomass_kg"], delta=0.01)
        self.assertAlmostEqual(single["water_state"]["tan_mg_L"], multi["water_state"]["tan_mg_L"], delta=0.005)

    def test_cohort_is_harvested_and_restocked(self):
        s = scenario()
        fb = s["fish_batch"]
        fb["cohorts"] = [{"tank": 1, "tank_volume_l": 2000.0, "count": 10, "age_days": 150, "average_weight_g": 499.0,
                          "total_biomass_kg": 4.99, "restock_weight_g": 50.0, "market_weight_g": 500.0}]
        simulate_day.step_day(s)
        h = s["derived"]["fish_harvest_today"]
        self.assertEqual(h["tanks"][0]["count"], 10)
        self.assertGreaterEqual(h["harvested_kg"], 5.0)
        self.assertEqual(fb["cohorts"][0]["average_weight_g"], 50.0)
        self.assertEqual(fb["total_biomass_kg"], 0.5)

    def test_game_starter_unit(self):
        import game_step
        s = game_step.start("tilapia_basil_coupled", site="karnataka")
        cohorts = s["fish_batch"]["cohorts"]
        self.assertEqual(len(cohorts), 4)
        self.assertEqual(s["system"]["fish_tank_volume_l"], 4700)
        self.assertEqual(s["game"]["feed"], "plan")
        self.assertEqual(s["feeding"]["feed_rate_source"], "feeding_schedule")
        self.assertEqual(len({c["average_weight_g"] for c in cohorts}), 4)
        harvests = []
        for _ in range(80):
            out = game_step.play_day(s)
            if out["fish_harvest"]:
                harvests.append(out["fish_harvest"])
        self.assertEqual(len(harvests), 2)  # one tank about every 39 days
        self.assertLessEqual(out["snapshot"]["layers"]["fish"]["density_share_of_limit"]["value"], 1.0)


class ScriptTests(unittest.TestCase):
    def test_run_file_prices_come_from_canon(self):
        text = RUN_FILE.read_text(encoding="utf-8")
        self.assertIsNone(re.search(r'"(low|high|value|price)"\s*:\s*\d', text))
        res = load_script().run_spec(json.loads(text))
        self.assertEqual(res["estimate_status"], "scenario_estimate")
        units = {u["unit"]: u for u in res["units"]}
        self.assertEqual(units["balanced_basil"]["balanced"]["target_g_m2_day"], 80.0)
        row = next(r for r in units["balanced_basil"]["rows"]
                   if r["feeding"] == "plan" and r["layout"] == "one_batch" and r["uptake_shape"] == "even")
        self.assertIn("tan_over_biofilter", [p["problem"] for p in row["problems"]])
        for r in units["game_basil"]["rows"]:
            self.assertIn("nitrate_short", [p["problem"] for p in r["problems"]])
            self.assertIn("feed_and_fingerling_cost_per_kg_fish", r["money"])

    def test_guide_cards_cite_known_ids(self):
        ids = set()
        for path in FACTS_DIR.glob("*.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            ids.update(f.get("fact_id") for f in (data.get("facts", []) if isinstance(data, dict) else data))
        guide = json.loads((ROOT / "data" / "game" / "problem_guide_v0.json").read_text(encoding="utf-8"))
        cards = [p for p in guide["problems"] if p["problem_id"] in ("fish_and_plants_out_of_step", "too_few_fish_for_plants")]
        self.assertEqual(len(cards), 2)
        for card in cards:
            for c in card["countermeasures"]:
                for fid in re.findall(r"\b[A-Z]+_\d{4}\b", c["basis"]):
                    self.assertIn(fid, ids)


if __name__ == "__main__":
    unittest.main()
