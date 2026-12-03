"""Tests for the no-fish hydroponic baseline (configure_system.py system_type) and
scripts/fish_loop_check.py. Numbers in the fixtures are test-only, not evidence."""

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


fl = load("fish_loop_check_t", "scripts/fish_loop_check.py")
tc = load("test_configure_system_t3", "tests/test_configure_system.py")
cs = fl.cs

HYDRO_RULES = {
    "hydroponic_to_aquaponic_yield_ratio": {"low": 1.0, "mid": 1.2, "high": 1.5, "favourable": "high"},
    "hydroponic_n_need_g_per_kg_fresh": {"values": {"plant1": {"low": 4.0, "high": 4.0}}},
    "hydroponic_n_use_efficiency": {"low": 0.5, "high": 0.5, "favourable": "high"},
    "hydroponic_nutrient_recipe_kg_salt_per_kg_n": {"values": {"salt_a": 5.0, "salt_b": 2.0}},
    "fish_only_categories": {"values": ["fish_tank", "solids_filter", "biofilter"]},
}


def fixture(tmp: Path, salt_b_price=True):
    c, s, l = tc.fixture_files(tmp)
    doc = json.loads(c.read_text(encoding="utf-8"))
    doc["design_rules"].update(HYDRO_RULES)
    doc["running_inputs"].append({"input_id": "salt_a_price_per_kg", "region": "here", "unit": "x/kg",
                                  "value": {"low": 1.0, "high": 1.0}, "currency_code": "EUR",
                                  "tax": {"vat_included": True, "vat_rate": 0.25}})
    if salt_b_price:
        doc["running_inputs"].append({"input_id": "salt_b_price_per_kg", "region": "here", "unit": "x/kg",
                                      "value": {"low": 3.0, "high": 3.0}})
    c.write_text(json.dumps(doc), encoding="utf-8")
    return c, s, l


HYDRO = dict(tc.BUILD, system_type="hydroponic_no_fish")


class HydroponicBaselineTests(unittest.TestCase):
    def run_build(self, build, **kw):
        with tempfile.TemporaryDirectory() as tmp:
            c, s, l = fixture(Path(tmp), **kw)
            return cs.build_result(json.loads(json.dumps(build)), c, s, l, run_simulation=False)

    def test_fish_loop_is_removed(self):
        mid = self.run_build(HYDRO)["cases"]["mid"]
        sz = mid["sizing"]
        self.assertEqual(sz["feed_kg_yr"], 0.0)
        self.assertEqual(sz["fish_kg_yr"], 0.0)
        self.assertEqual(sz["fish_tank_volume_m3"], 0.0)
        self.assertNotIn("tank_a", [l["component_id"] for l in mid["components"]])
        self.assertNotIn("Fish feed", [r["label"] for r in mid["running"]])
        # raft air only: 1 kg feed x 100 L/min x 0.5 raft share
        self.assertAlmostEqual(sz["air_flow_lpm"], 50.0)
        # system water is the raft volume only: 10 m2 x 0.3 m
        self.assertAlmostEqual(sz["system_water_m3"], 3.0)

    def test_yield_ratio_uses_its_own_mid_point(self):
        c = self.run_build(HYDRO)["cases"]
        self.assertAlmostEqual(c["mid"]["sizing"]["plant_kg_yr"], 150.0 * 1.2)  # point 1.2, not midpoint 1.25
        self.assertAlmostEqual(c["low_cost"]["sizing"]["plant_kg_yr"], 200.0 * 1.5)
        self.assertAlmostEqual(c["high_cost"]["sizing"]["plant_kg_yr"], 100.0 * 1.0)

    def test_nutrients_from_n_need(self):
        mid = self.run_build(HYDRO)["cases"]["mid"]
        # 180 kg plant x 4 g N/kg / 0.5 = 1.44 kg N; salt_a 5 kg/kg N, salt_b 2 kg/kg N
        self.assertAlmostEqual(mid["sizing"]["nutrient_n_kg_yr"], 1.44)
        rows = {r["input_id"]: r for r in mid["running"]}
        self.assertAlmostEqual(rows["salt_a_price_per_kg"]["cost_per_year"], 7.2)
        self.assertAlmostEqual(rows["salt_b_price_per_kg"]["cost_per_year"], 8.64)

    def test_missing_salt_price_is_a_gap(self):
        res = self.run_build(HYDRO, salt_b_price=False)
        self.assertTrue(any("salt_b_price_per_kg" in g for g in res["gaps"]))

    def test_aquaponic_build_unchanged_by_the_new_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, s, l = tc.fixture_files(Path(tmp))
            plain = cs.build_result(json.loads(json.dumps(tc.BUILD)), c, s, l, run_simulation=False)
        with_rules = self.run_build(tc.BUILD)
        for k in cs.CASES:
            self.assertEqual(plain["cases"][k]["annual_cost_counted"], with_rules["cases"][k]["annual_cost_counted"])

    def test_unknown_system_type_is_an_error(self):
        with self.assertRaises(cs.ConfigError):
            self.run_build(dict(tc.BUILD, system_type="vertical"))


class FishLoopCheckTests(unittest.TestCase):
    def run_check(self, spec):
        with tempfile.TemporaryDirectory() as tmp:
            c, s, l = fixture(Path(tmp))
            return fl.run_fish_loop(json.loads(json.dumps(spec)), c, s, l)

    SPEC = {"base": tc.BUILD, "plant_price_band": {"low": 2.0, "high": 4.0, "origin": "test"},
            "fish_price_grid": [0, 5]}

    def test_break_even_formula(self):
        res = self.run_check(self.SPEC)
        row = res["views"]["as_listed"]["cases"]["mid"]
        aq, hy = row["aquaponic"], row["no_fish"]
        for key, price in (("plant_price_low", 2.0), ("plant_price_high", 4.0)):
            expected = (aq["annual_cost"] - hy["annual_cost"] + price * (hy["plant_kg_yr"] - aq["plant_kg_yr"])) / aq["fish_kg_yr"]
            self.assertAlmostEqual(row["break_even_fish_price"][key], expected, places=0)

    def test_grid_crosses_zero_at_break_even(self):
        res = self.run_check(dict(self.SPEC, fish_price_grid=[0, 1000]))
        p_star = res["views"]["as_listed"]["cases"]["mid"]["break_even_fish_price"]["plant_price_low"]
        lo, hi = res["fish_price_grid_mid"]
        self.assertLess(lo["plant_price_low"], 0)
        self.assertGreater(hi["plant_price_low"], 0)
        # linear in fish price: zero at p*
        slope = (hi["plant_price_low"] - lo["plant_price_low"]) / 1000.0
        self.assertAlmostEqual(-lo["plant_price_low"] / slope, p_star, delta=0.5)

    def test_same_yield_sensitivity_has_one_break_even(self):
        res = self.run_check(self.SPEC)
        same = res["yield_ratio_sensitivity_mid"][0]
        self.assertEqual(same["yield_ratio_case"], "same_yield")
        self.assertEqual(same["plant_price_low"], same["plant_price_high"])

    def test_excl_vat_lowers_the_vat_inclusive_salt(self):
        res = self.run_check(self.SPEC)
        listed = res["views"]["as_listed"]["cases"]["mid"]["no_fish"]["annual_cost"]
        excl = res["views"]["excl_vat"]["cases"]["mid"]["no_fish"]["annual_cost"]
        self.assertLess(excl, listed)

    def test_plant_price_band_is_required(self):
        with self.assertRaises(cs.ConfigError):
            self.run_check({"base": tc.BUILD})

    def test_label_and_scope(self):
        res = self.run_check(self.SPEC)
        self.assertEqual(res["estimate_status"], "scenario_estimate")
        self.assertIn("not validated", res["label"])
        for word in ("labour", "land", "packaging", "transport"):
            self.assertIn(word, res["not_included"])


class ShippedRunsTests(unittest.TestCase):
    def test_shipped_runs_work(self):
        for name in ("fish_loop_basil_karnataka", "fish_loop_basil_nl"):
            spec = json.loads((PROJECT_ROOT / "runs" / f"{name}.json").read_text(encoding="utf-8"))["fish_loop_check"]
            res = fl.run_fish_loop(spec)
            mid = res["views"]["as_listed"]["cases"]["mid"]
            self.assertIsNotNone(mid["break_even_fish_price"]["plant_price_low"], name)
            self.assertGreater(mid["no_fish"]["plant_kg_yr"], mid["aquaponic"]["plant_kg_yr"], name)
            self.assertTrue(fl.summary_lines(res))


if __name__ == "__main__":
    unittest.main()
