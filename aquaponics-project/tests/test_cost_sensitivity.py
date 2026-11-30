"""Tests for scripts/cost_sensitivity.py (one-at-a-time cost-per-kg sensitivity).

Numbers in the fixtures are test-only, not evidence.
"""

import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, PROJECT_ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


se = load("cost_sensitivity_t", "scripts/cost_sensitivity.py")
tc = load("test_configure_system_t2", "tests/test_configure_system.py")
cs = se.cs


def by_id(rows, input_id):
    return next((x for x in rows if x["input_id"] == input_id), None)


class FixtureTests(unittest.TestCase):
    def run_fixture(self, build=None, edit=None, **kw):
        with tempfile.TemporaryDirectory() as tmp:
            c, s, l = tc.fixture_files(Path(tmp), **kw)
            if edit:
                doc = json.loads(c.read_text(encoding="utf-8"))
                edit(doc)
                c.write_text(json.dumps(doc), encoding="utf-8")
            b = copy.deepcopy(build or tc.BUILD)
            mid = cs.build_result(copy.deepcopy(b), c, s, l, run_simulation=False)["cases"]["mid"]
            return se.run_sensitivity(b, 10, c, s, l), mid

    def test_labels_and_base_match_the_configurator(self):
        res, mid = self.run_fixture()
        self.assertEqual(res["estimate_status"], "scenario_estimate")
        self.assertIn("not validated", res["label"])
        self.assertEqual(res["mid_cost_per_kg_plant"], mid["cost_per_kg_plant"])

    def test_feed_price_swing(self):
        res, _ = self.run_fixture()
        feed = by_id(res["ranked"], "running.fish_feed_price_per_kg")
        # 365 kg feed/yr x (2 - 1) per kg / 150 kg plant
        self.assertAlmostEqual(feed["swing_per_kg"], 365 / 150, places=2)
        self.assertLess(feed["cost_per_kg_at_low"], feed["cost_per_kg_at_high"])

    def test_ranking_is_sorted_and_yield_is_ranked(self):
        res, _ = self.run_fixture()
        swings = [x["swing_per_kg"] for x in res["ranked"]]
        self.assertEqual(swings, sorted(swings, reverse=True))
        self.assertEqual([x["rank"] for x in res["ranked"]], list(range(1, len(swings) + 1)))
        y = by_id(res["ranked"], "plant.plant1.yield_kg_per_m2_yr")
        self.assertGreater(y["cost_per_kg_at_low"], y["cost_per_kg_at_high"])

    def test_sweep_leaves_inputs_unchanged(self):
        b = copy.deepcopy(tc.BUILD)
        res1, _ = self.run_fixture(b)
        res2, _ = self.run_fixture(b)
        self.assertEqual(b, tc.BUILD)
        self.assertEqual(res1["ranked"], res2["ranked"])

    def test_missing_price_is_flagged(self):
        res, _ = self.run_fixture(pump_price=None)
        self.assertIsNotNone(by_id(res["missing"], "part.pump_a.capex_per_unit"))

    def test_no_range_input_is_hidden_uncertainty_with_a_probe(self):
        res, mid = self.run_fixture()
        wage = by_id(res["hidden_uncertainty"], "location.wage_per_hour")
        self.assertIn("no_range", wage["flags"])
        # labour 100/yr; +10% wage = +10/yr on the annual cost counted
        self.assertAlmostEqual(wage["change_share_per_10pct"], 10 / mid["annual_cost_counted"], places=3)
        self.assertIsNone(by_id(res["ranked"], "location.wage_per_hour"))

    def test_unused_input_is_not_ranked_or_hidden(self):
        build = dict(tc.BUILD, labour_regime="owner")
        res, _ = self.run_fixture(build)
        self.assertIsNone(by_id(res["hidden_uncertainty"], "location.wage_per_hour"))
        self.assertIn("location.wage_per_hour", res["not_used_by_build"])

    def test_build_override_is_the_value_moved(self):
        build = dict(tc.BUILD, running_overrides={"fish_feed_price_per_kg": {"low": 3.0, "high": 5.0}})
        res, _ = self.run_fixture(build)
        feed = by_id(res["ranked"], "running.fish_feed_price_per_kg")
        self.assertEqual((feed["low"], feed["high"]), (3.0, 5.0))
        self.assertEqual(feed["origin"], "user_supplied_in_build_file")

    def test_single_source_flag(self):
        def edit(doc):
            doc["running_inputs"][0]["corroboration"] = {"status": "single_source", "source_ids": ["x"]}
        res, _ = self.run_fixture(edit=edit)
        self.assertIn("single_source", by_id(res["ranked"], "running.fish_feed_price_per_kg")["flags"])


class RealBuildTests(unittest.TestCase):
    def test_nl_and_karnataka_runs(self):
        for name in ("configure_basil_dwc_nl", "configure_basil_dwc_karnataka"):
            spec = json.loads((PROJECT_ROOT / "runs" / f"{name}.json").read_text(encoding="utf-8"))
            res = se.run_sensitivity(se.load_build(spec))
            self.assertEqual(res["estimate_status"], "scenario_estimate")
            self.assertGreaterEqual(len(res["ranked"]), 10)
            self.assertTrue(all(x["swing_per_kg"] > 0 for x in res["ranked"]))
            text = "\n".join(se.summary_lines(res))
            self.assertIn("scenario_estimate", text)


if __name__ == "__main__":
    unittest.main()
