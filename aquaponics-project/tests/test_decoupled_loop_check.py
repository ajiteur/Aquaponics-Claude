"""Tests for the decoupled aquaponics unit (configure_system.py system_type "decoupled") and
scripts/decoupled_loop_check.py. They check how the three units relate, not catalog values."""

import copy
import importlib.util
import json
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, PROJECT_ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


dl = load("decoupled_loop_check_t", "scripts/decoupled_loop_check.py")
cs = dl.cs
RUN = json.loads((PROJECT_ROOT / "runs" / "decoupled_basil_karnataka.json").read_text(encoding="utf-8"))
SPEC = RUN["decoupled_loop_check"]


def build(system_type, overrides=None):
    base = dl.lv.load_base(SPEC)
    b = dl.builds(base, SPEC, {"design_overrides": overrides} if overrides else None)
    unit = {"aquaponic": "coupled", "decoupled": "decoupled", "hydroponic_no_fish": "no_fish"}[system_type]
    return cs.build_result(b[unit], run_simulation=False)["cases"]["mid"]


class DecoupledUnitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.co, cls.de, cls.hy = build("aquaponic"), build("decoupled"), build("hydroponic_no_fish")

    def test_fish_side_as_coupled_plant_side_as_no_fish(self):
        self.assertEqual(self.de["sizing"]["fish_kg_yr"], self.co["sizing"]["fish_kg_yr"])
        self.assertEqual(self.de["sizing"]["feed_kg_yr"], self.co["sizing"]["feed_kg_yr"])
        self.assertEqual(self.de["sizing"]["plant_kg_yr"], self.hy["sizing"]["plant_kg_yr"])

    def test_fish_loop_gets_own_biofilter_and_plant_loop_own_pump(self):
        self.assertEqual(self.co["sizing"]["biofilter_media_m3"], 0.0)
        self.assertGreater(self.de["sizing"]["biofilter_media_m3"], 0.0)
        self.assertAlmostEqual(self.de["sizing"]["recirculation_flow_lph"], 2 * self.co["sizing"]["recirculation_flow_lph"], places=2)
        self.assertTrue(any(l["category"] == "biofilter" for l in self.de["components"]))

    def test_fish_water_cuts_bought_salts_by_rule_share(self):
        saving = self.de["sizing"]["decoupled_fertiliser_saving_fraction"]
        self.assertGreater(saving, 0.0)
        self.assertAlmostEqual(self.de["sizing"]["nutrient_n_kg_yr"], self.hy["sizing"]["nutrient_n_kg_yr"] * (1 - saving), places=2)
        none = build("decoupled", {"decoupled_fertiliser_saving_fraction": 0.0})
        self.assertAlmostEqual(none["sizing"]["nutrient_n_kg_yr"], self.hy["sizing"]["nutrient_n_kg_yr"], places=2)

    def test_keeps_feed_fingerlings_and_fish_loop_ph_base(self):
        ids = {r["line_id"] for r in self.de["running"]}
        self.assertTrue({"feed", "fingerlings", "ph_base", "nutrient_calcium_nitrate"} <= ids)

    def test_gaps_name_unpriced_decoupled_parts(self):
        gaps = " ".join(self.de["gaps"])
        self.assertIn("one-way valve", gaps)
        self.assertIn("acid", gaps)
        self.assertIn("GM_0005", gaps)


class DecoupledCheckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = dl.run_decoupled(SPEC)

    def test_labelled_scenario_estimate_with_three_units(self):
        self.assertEqual(self.res["estimate_status"], "scenario_estimate")
        self.assertIn("not validated", self.res["label"])
        for case in cs.CASES:
            self.assertEqual(set(dl.UNITS) <= set(self.res["cases"][case]), True)

    def test_break_even_independent_of_plant_price_at_equal_plant_output(self):
        # Decoupled and no-fish units grow the same plant kg, so the plant price drops out.
        be = self.res["cases"]["mid"]["break_even_fish_price_decoupled_vs_no_fish"]
        self.assertEqual(be["plant_price_low"], be["plant_price_high"])

    def test_same_yield_case_costs_more_than_coupled(self):
        # With no yield gain, decoupling only adds parts and salts.
        same = next(s for s in self.res["sensitivity_mid"] if s["case"] == "same_yield")
        self.assertGreater(same["decoupled_minus_coupled"], 0)

    def test_needs_plant_price_band(self):
        spec = copy.deepcopy(SPEC)
        spec.pop("plant_price_band")
        with self.assertRaises(cs.ConfigError):
            dl.run_decoupled(spec)

    def test_summary_runs(self):
        text = "\n".join(dl.summary_lines(self.res))
        self.assertIn("DECOUPLED LOOP CHECK", text)
        self.assertIn("Not included", text)


if __name__ == "__main__":
    unittest.main()
