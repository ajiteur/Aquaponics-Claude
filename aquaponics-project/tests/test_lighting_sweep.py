"""Tests for supplemental lighting in scripts/configure_system.py and scripts/lighting_sweep.py.

They run on the real catalog and the Netherlands basil build (scenario values, not evidence).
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


ls = load("lighting_sweep_t", "scripts/lighting_sweep.py")
cs = ls.cs
LIGHT = {"fixture": "light_led_lumatek_zeus600_nl", "max_lamp_hours_per_day": 18}


def nl_build(**lighting):
    spec = json.loads((PROJECT_ROOT / "runs" / "configure_basil_dwc_nl.json").read_text(encoding="utf-8"))
    build = spec["configurator"]["build"]
    if lighting:
        build["site_models"]["supplemental_lighting"] = {**LIGHT, **lighting}
    return build


def result(build):
    return cs.build_result(build, run_simulation=False)


class SupplementalLightingTests(unittest.TestCase):
    def test_off_by_default_keeps_unlit_numbers(self):
        res = result(nl_build())
        self.assertNotIn("lighting", res["site_models"])
        self.assertFalse(any(l["category"] == "lighting" for l in res["cases"]["mid"]["components"]))

    def test_full_top_up_reaches_anchor_yield(self):
        res = result(nl_build(fill_fraction=1.0))
        lit = res["site_models"]["lighting"]
        self.assertEqual(lit["rule"]["target_dli_mol_m2_day"], 16.5)  # canon plateau
        self.assertAlmostEqual(lit["annual_light_factor"]["low"], 1.0, places=3)
        self.assertAlmostEqual(res["cases"]["mid"]["sizing"]["plant_kg_yr"], 2420.0, delta=0.5)

    def test_more_supplement_more_yield_and_lamp_power(self):
        rows = []
        for fill in (0.25, 0.5, 1.0):
            mid = result(nl_build(fill_fraction=fill))["cases"]["mid"]
            lamp = next(l for l in mid["components"] if l["category"] == "lighting")
            rows.append((mid["sizing"]["plant_kg_yr"], lamp["electricity_kwh_yr"], lamp["quantity"]))
        for a, b in zip(rows, rows[1:]):
            self.assertLess(a[0], b[0])
            self.assertLess(a[1], b[1])
            self.assertLessEqual(a[2], b[2])

    def test_lamp_energy_matches_photons_over_efficacy(self):
        res = result(nl_build(fill_fraction=1.0))
        lit = res["site_models"]["lighting"]
        mid = res["cases"]["mid"]
        lamp = next(l for l in mid["components"] if l["category"] == "lighting")
        mol = (lit["lamp_mol_m2_yr"]["low"] + lit["lamp_mol_m2_yr"]["high"]) / 2 * 100  # 100 m2
        ppf = 1770.0
        watts = 610.0  # mid of the 600-620 W rating
        util = 0.885  # mid of the candidate photon utilisation fraction 0.86-0.91
        self.assertEqual(lit["photon_utilisation_fraction"]["low"], 0.86)
        self.assertEqual(lit["photon_utilisation_fraction"]["high"], 0.91)
        expected_kwh = mol / util * 1e6 / ppf * watts / 3.6e6
        self.assertAlmostEqual(lamp["electricity_kwh_yr"], expected_kwh, delta=expected_kwh * 0.002)

    def test_photon_utilisation_scales_lamp_energy_and_fixtures(self):
        full = result(nl_build(fill_fraction=1.0, photon_utilisation_fraction=1.0))
        half = result(nl_build(fill_fraction=1.0, photon_utilisation_fraction=0.5))
        lamp = lambda r: next(l for l in r["cases"]["mid"]["components"] if l["category"] == "lighting")
        self.assertAlmostEqual(lamp(half)["electricity_kwh_yr"], 2 * lamp(full)["electricity_kwh_yr"],
                               delta=lamp(full)["electricity_kwh_yr"] * 0.01)
        self.assertGreater(lamp(half)["quantity"], lamp(full)["quantity"])
        # Same canopy light, so the same yield.
        self.assertEqual(half["cases"]["mid"]["sizing"]["plant_kg_yr"], full["cases"]["mid"]["sizing"]["plant_kg_yr"])
        self.assertEqual(half["site_models"]["lighting"]["photon_utilisation_fraction"]["basis"], "set in the build")
        # Worse utilisation is the high-cost end.
        lit = result(nl_build(fill_fraction=1.0))["cases"]
        self.assertEqual(lit["high_cost"]["sizing"]["lamp_photon_utilisation_fraction"], 0.86)
        self.assertEqual(lit["low_cost"]["sizing"]["lamp_photon_utilisation_fraction"], 0.91)

    def test_switch_on_threshold_and_months_limit_lighting(self):
        res = result(nl_build(fill_fraction=1.0, switch_on_below_dli=5.0))
        on = res["site_models"]["lighting"]["lit_months"]
        self.assertNotIn(6, on["low"])  # June is brighter than DLI 5 at both ends
        self.assertIn(12, on["high"])
        res = result(nl_build(fill_fraction=1.0, months=[12, 1]))
        self.assertEqual(sorted(res["site_models"]["lighting"]["lit_months"]["low"]), [1, 12])

    def test_heat_credit_lowers_gas_never_below_zero(self):
        none = result(nl_build(fill_fraction=1.0))["cases"]["mid"]
        cred = result(nl_build(fill_fraction=1.0, lamp_heat_credit="capped_monthly"))["cases"]["mid"]
        gas = lambda m: next(r for r in m["running"] if r["line_id"] == "heating")["quantity"]
        self.assertLess(gas(cred), gas(none))
        self.assertGreater(gas(cred), 0)
        self.assertGreater(cred["sizing"]["lamp_heat_credit_kwh_yr"], 0)
        self.assertEqual(none["sizing"]["lamp_heat_credit_kwh_yr"], 0.0)

    def test_needs_natural_light_model(self):
        build = nl_build(fill_fraction=1.0)
        build["site_models"].pop("light_limited_yield")
        res = result(build)
        self.assertNotIn("lighting", res["site_models"])
        self.assertTrue(any("supplemental lighting not applied" in g for g in res["gaps"]))

    def test_bad_inputs_raise(self):
        for bad in ({"fill_fraction": 1.5}, {"max_lamp_hours_per_day": 30}, {"fixture": "pump_aquaforte_dme_10000_nl"},
                    {"photon_utilisation_fraction": 0}, {"photon_utilisation_fraction": 1.2},
                    {"photon_utilisation_fraction": {"low": 0.9, "high": 0.8}}):
            with self.assertRaises(cs.ConfigError):
                result(nl_build(**bad))
        build = nl_build(fill_fraction=1.0)
        build["components"]["lighting"] = "light_led_lumatek_zeus600_nl"
        with self.assertRaises(cs.ConfigError):
            result(build)


class SweepTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = ls.sweep({"build": nl_build(), "lighting": LIGHT, "ladder_fractions_of_plateau": [0, 0.5, 1.0],
                            "grid_targets_dli": [16.5], "grid_fill_fractions": [0.5, 1.0]})

    def test_labelled_scenario_estimate(self):
        self.assertEqual(self.res["estimate_status"], "scenario_estimate")
        self.assertIn("not validated", self.res["label"])

    def test_ladder_runs_from_unlit_to_full(self):
        rows = self.res["ladder"]["none"]
        self.assertEqual(rows[0]["lamp_fixtures"], 0)
        self.assertLess(rows[0]["plant_kg_yr_mid"], rows[-1]["plant_kg_yr_mid"])
        self.assertIsNotNone(rows[-1]["marginal_cost_per_extra_kg"])

    def test_heat_credit_makes_extra_kg_cheaper(self):
        a = self.res["ladder"]["none"][-1]["marginal_cost_per_extra_kg"]
        b = self.res["ladder"]["capped_monthly"][-1]["marginal_cost_per_extra_kg"]
        self.assertLess(b, a)

    def test_segments_follow_the_curve(self):
        segs = self.res["dli_segments"]["segments"]
        self.assertEqual(len(segs), 4)
        # Steepest part of the curve gives the cheapest extra kg.
        cheapest = min(segs, key=lambda s: s["cost_per_extra_kg"])
        steepest = max(segs, key=lambda s: s["yield_factor_per_mol"])
        self.assertIs(cheapest, steepest)

    def test_monthly_rows_have_breakeven_tariffs(self):
        rows = self.res["monthly_switch_on"]["none"]["rows"]
        self.assertEqual(len(rows), 12)
        dec = rows[11]
        self.assertTrue(dec["lit"])
        be = dec["breakeven_electricity_price"]
        self.assertLess(be["at_price_low"], be["at_price_high"])

    def test_run_py_block(self):
        run_local = load("run_local_light", "run.py")
        block = {"build_file": "runs/configure_basil_dwc_nl.json", "lighting": LIGHT,
                 "ladder_fractions_of_plateau": [0, 1.0], "grid_targets_dli": [16.5], "grid_fill_fractions": [1.0]}
        with tempfile.TemporaryDirectory() as tmp:
            res, lines = run_local.run_lighting(block, Path(tmp))
            self.assertTrue((Path(tmp) / "lighting_ladder.csv").is_file())
        self.assertTrue(any("SUPPLEMENT LADDER" in l for l in lines))


if __name__ == "__main__":
    unittest.main()
