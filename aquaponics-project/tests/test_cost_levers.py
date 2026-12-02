"""Tests for scripts/cost_levers.py and the fish sales offset and running multipliers in
configure_system.py. Numbers in the fixtures are test-only, not evidence."""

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


lv = load("cost_levers_t", "scripts/cost_levers.py")
tc = load("test_configure_system_t2", "tests/test_configure_system.py")
cs = lv.cs


def fixture_with_fish_price(tmp: Path, price=True):
    c, s, l = tc.fixture_files(tmp)
    doc = json.loads(c.read_text(encoding="utf-8"))
    if price:
        doc["running_inputs"].append({"input_id": "fish1_sale_price_per_kg", "region": "here", "unit": "x/kg",
                                      "value": {"low": 2.0, "high": 4.0}, "favourable": "high"})
    c.write_text(json.dumps(doc), encoding="utf-8")
    return c, s, l


class FishCreditAndMultiplierTests(unittest.TestCase):
    def run_build(self, build, price=True):
        with tempfile.TemporaryDirectory() as tmp:
            c, s, l = fixture_with_fish_price(Path(tmp), price)
            return cs.build_result(json.loads(json.dumps(build)), c, s, l, run_simulation=False)

    def test_fish_credit_is_reported_and_counted_cost_unchanged(self):
        off = self.run_build(tc.BUILD)["cases"]
        on = self.run_build(dict(tc.BUILD, fish_credit={"enabled": True}))["cases"]
        for k in cs.CASES:
            self.assertEqual(off[k]["annual_cost_counted"], on[k]["annual_cost_counted"])
            self.assertIsNone(off[k]["fish_credit"])
        mid = on["mid"]
        # 182.5 kg fish x 3 (mid of 2-4) = 547.5 off the counted cost, over 150 kg plant
        self.assertEqual(mid["fish_credit"]["credit_per_year"], 547.5)
        self.assertAlmostEqual(mid["fish_credit"]["net_cost_per_kg_plant"],
                               (mid["annual_cost_counted"] - 547.5) / 150.0, places=2)
        # higher fish price goes with the low-cost case
        self.assertEqual(on["low_cost"]["fish_credit"]["unit_price"], 4.0)
        self.assertEqual(on["high_cost"]["fish_credit"]["unit_price"], 2.0)

    def test_missing_fish_price_is_a_gap(self):
        res = self.run_build(dict(tc.BUILD, fish_credit={"enabled": True}), price=False)
        self.assertIsNone(res["cases"]["mid"]["fish_credit"])
        self.assertTrue(any(g.startswith("fish sales offset: price") for g in res["gaps"]))

    def test_running_multiplier_scales_the_input(self):
        base = self.run_build(tc.BUILD)["cases"]["mid"]
        half = self.run_build(dict(tc.BUILD, running_multipliers={"fish_feed_price_per_kg": {"low": 0.5, "high": 0.5}}))["cases"]["mid"]
        f0 = next(r for r in base["running"] if r["line_id"] == "feed")["cost_per_year"]
        f1 = next(r for r in half["running"] if r["line_id"] == "feed")["cost_per_year"]
        self.assertAlmostEqual(f1, f0 / 2, places=2)


class LeverTests(unittest.TestCase):
    def run_levers(self, levers, band=None):
        with tempfile.TemporaryDirectory() as tmp:
            c, s, l = fixture_with_fish_price(Path(tmp))
            spec = {"base": json.loads(json.dumps(tc.BUILD)), "levers": levers}
            if band:
                spec["plant_price_band"] = band
            return lv.run_levers(spec, c, s, l)

    LEVERS = [
        {"lever_id": "fish", "group": "ready", "patch": {"fish_credit": {"enabled": True}}},
        {"lever_id": "cheap_feed", "group": "conditional",
         "patch": {"running_multipliers": {"fish_feed_price_per_kg": {"low": 0.5, "high": 0.5}}}},
        {"lever_id": "dear_tank", "group": "ready", "patch": {"components": {"fish_tank": "tank_b"}}},
        {"lever_id": "idea", "group": "not_run", "reason_not_run": "no number"},
    ]

    def test_ranking_and_stack(self):
        res = self.run_levers(self.LEVERS, band={"low": 1, "high": 100, "origin": "test"})
        self.assertEqual(res["estimate_status"], "scenario_estimate")
        by_id = {r["lever_id"]: r for r in res["levers"]}
        self.assertIsNone(by_id["idea"]["alone"])
        self.assertGreater(by_id["dear_tank"]["alone"]["change_mid"], 0)
        self.assertEqual(res["ranking"][0], "fish")
        # stack keeps only cost-lowering levers, ready before conditional; dear tank is never stacked
        self.assertEqual([s["lever_id"] for s in res["stack"]], ["fish", "cheap_feed"])
        self.assertEqual(res["stack"][0]["group"], "ready")
        self.assertLess(res["all_stack_end"]["metric"]["mid"], res["base"]["metric"]["mid"])
        self.assertIn("reading", res["price_band_reading"]["all_stack"]["mid"])

    def test_break_even_curve_by_fish_price(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, s, l = fixture_with_fish_price(Path(tmp))
            spec = {"base": json.loads(json.dumps(tc.BUILD)), "levers": self.LEVERS, "fish_price_grid": [0, 3]}
            res = lv.run_levers(spec, c, s, l)
        curve = res["break_even_by_fish_price"]["base"]
        # fish at 0: plant price = counted cost per kg; each unit of fish price lowers it by fish kg / plant kg
        self.assertAlmostEqual(curve[0]["mid"], res["base"]["metric"]["mid"], places=2)
        self.assertAlmostEqual(curve[0]["mid"] - curve[1]["mid"], 3 * 182.5 / 150.0, places=2)

    def test_bad_lever_is_refused(self):
        with self.assertRaises(lv.ConfigError):
            self.run_levers([{"lever_id": "x", "group": "ready"}])
        with self.assertRaises(lv.ConfigError):
            self.run_levers([{"lever_id": "x", "group": "maybe", "patch": {}}])

    def test_shipped_runs_load(self):
        for name in ("levers_basil_karnataka", "levers_basil_nl"):
            spec = json.loads((PROJECT_ROOT / "runs" / f"{name}.json").read_text(encoding="utf-8"))["levers_run"]
            for lever in spec["levers"]:
                self.assertIn(lever.get("group", "ready"), lv.GROUPS)
                self.assertTrue(lever.get("label"))
                if lever.get("group", "ready") != "not_run":
                    self.assertTrue(lever.get("confidence"))
                    self.assertTrue(lever.get("origin"))
                else:
                    self.assertTrue(lever.get("reason_not_run"))


if __name__ == "__main__":
    unittest.main()
