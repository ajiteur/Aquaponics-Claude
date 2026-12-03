import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import decoupled_loop as dl  # noqa: E402
import farm_day_snapshot as fds  # noqa: E402
import ph_buffer as pb  # noqa: E402
import simulate_crop_cycle as scc  # noqa: E402
import decoupled_daily_check as ddc  # noqa: E402

SCEN_DIR = PROJECT_ROOT / "data/simulation/scenarios"
COUPLED = SCEN_DIR / "basil_raft_crop_cycle_ph_swing.json"
DECOUPLED = SCEN_DIR / "basil_raft_decoupled_ph_swing.json"
SCHEMA = PROJECT_ROOT / "schemas/farm_day_snapshot.schema.json"
BASIL = {"nutrient_response": {"aquaponics_nitrateN_anchor_mg_L": 42.0}}

try:
    import jsonschema
except ImportError:
    jsonschema = None


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def run_days(scenario, days):
    """Run a scenario dict and return the state after each day."""
    states = []
    with tempfile.TemporaryDirectory() as tmp:
        working = Path(tmp) / "w.json"
        working.write_text(json.dumps(scenario), encoding="utf-8")
        for _ in range(days):
            scc.run_one_day(working).replace(working)
            states.append(json.loads(working.read_text(encoding="utf-8")))
    return states


class PlantLoopUnitTests(unittest.TestCase):
    def scenario(self, **loop):
        base = {"volume_l": 1000.0, "fish_water_in_l_per_day": 15.0, "pH": 6.25, "nitrate_mg_L": 42.0}
        return {"system": {"water_volume_l": 5000.0}, "plant_loop": {**base, **loop}}

    def test_missing_inputs_are_errors_not_guesses(self):
        with self.assertRaises(ValueError):
            dl.resolve({"system": {"water_volume_l": 5000.0}}, BASIL, 28.0)
        with self.assertRaises(ValueError):
            dl.resolve(self.scenario(fish_water_in_l_per_day=None), BASIL, 28.0)
        with self.assertRaises(ValueError):
            dl.resolve(self.scenario(), {"nutrient_response": {}}, 28.0)

    def test_defaults_come_from_profile_and_chemistry(self):
        scen = self.scenario()
        loop = dl.resolve(scen, BASIL, 28.0)
        self.assertEqual(loop["nitrate_target_mg_L"], 42.0)
        self.assertEqual(loop["nitrate_target_basis"], "plant_profile_nitrate_anchor")
        self.assertEqual(loop["temp_c"], 28.0)
        # Held pH 6.25 with air-equilibrium CO2 gives a low alkalinity, written back with its basis.
        self.assertGreater(scen["plant_loop"]["alkalinity_mg_L_as_CaCO3"], 0.0)
        self.assertLess(scen["plant_loop"]["alkalinity_mg_L_as_CaCO3"], 5.0)
        self.assertIn("derived", scen["plant_loop"]["alkalinity_basis"])

    def test_salts_top_up_what_fish_water_does_not_bring(self):
        loop = dl.resolve(self.scenario(alkalinity_mg_L_as_CaCO3=10.0), BASIL, 28.0)
        out = dl.step_day(loop, fish_nitrate_mg_l=40.0, fish_alkalinity_mg_l=110.0, plant_n_uptake_g=3.0,
                          plant_uptake_return_eq_per_mol_n=1.0)
        self.assertAlmostEqual(out["fish_water_n_g"], 0.6)
        self.assertAlmostEqual(out["salts_n_g"], 2.4)
        self.assertAlmostEqual(out["nitrate_end_mg_L"], 42.0)
        self.assertAlmostEqual(out["fish_water_share_of_n_supplied"], 0.2)
        terms = out["acid_demand_terms_g_CaCO3_eq"]
        self.assertAlmostEqual(terms["fish_water_alkalinity"], 1.5)
        self.assertAlmostEqual(terms["plant_uptake_return"], round(3.0 * pb.G_CACO3_PER_G_N_PER_EQ_MOL, 3))
        self.assertEqual(out["estimate_status"], "scenario_estimate")


class DecoupledDailyRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        coupled, decoupled = load(COUPLED), load(DECOUPLED)
        for s in (coupled, decoupled):
            s["water_chemistry"]["plant_uptake_return_eq_per_mol_N"] = 1.0  # UQ-019 high end
        cls.coupled = run_days(coupled, 3)
        cls.decoupled = run_days(decoupled, 3)

    def test_fish_loop_gets_no_plant_alkalinity_back(self):
        for st in self.decoupled:
            self.assertEqual(st["derived"]["ph_buffer"]["terms_mg_L_as_CaCO3"]["plant_uptake_return"], 0.0)
            self.assertEqual(st["derived"]["daily_nitrate_uptake_mg_L_equivalent"], 0.0)
        self.assertGreater(self.coupled[-1]["derived"]["ph_buffer"]["terms_mg_L_as_CaCO3"]["plant_uptake_return"], 0.0)

    def test_fish_loop_base_dose_rises_without_plant_return(self):
        def total(states):
            return sum(sum(st["derived"]["ph_buffer"]["base_dose_g_total"].values()) for st in states[1:])
        self.assertGreater(total(self.decoupled), total(self.coupled))

    def test_plant_loop_is_stepped_and_held_at_target(self):
        pl = self.decoupled[-1]["derived"]["plant_loop"]
        self.assertEqual(pl["model_basis"], "decoupled_plant_loop_candidate")
        self.assertAlmostEqual(pl["nitrate_end_mg_L"], pl["nitrate_target_mg_L"])
        self.assertGreater(pl["salts_n_g"], 0.0)
        self.assertGreater(pl["acid_demand_terms_g_CaCO3_eq"]["plant_uptake_return"], 0.0)
        self.assertEqual(self.decoupled[-1]["plant_loop"]["nitrate_mg_L"], pl["nitrate_end_mg_L"])
        self.assertEqual(self.decoupled[-1]["derived"]["nitrification"]["surfaces"]["raft_grow_area_m2"], 0.0)

    def test_ph_swing_reports_both_loops(self):
        loops = self.decoupled[-1]["derived"]["ph_swing"]["loops"]
        self.assertEqual(set(loops), {"fish", "plant"})
        self.assertAlmostEqual(loops["plant"]["pH_min"], 6.25, places=2)

    def test_snapshot_shows_both_loops(self):
        snap = fds.build_snapshot(self.decoupled[-1])
        water = snap["layers"]["water"]
        self.assertEqual(water["plant_loop_nitrate_mg_L"]["status"], "modelled")
        self.assertEqual(water["plant_loop_pH"]["status"], "scenario_input")
        self.assertIn("fish_loop_pH_daily_min", water)
        self.assertEqual(set(snap["hourly"]["pH_band"]), {"fish", "plant"})
        self.assertNotIn("plant_loop_nitrate_mg_L", fds.build_snapshot(self.coupled[-1])["layers"]["water"])

    @unittest.skipIf(jsonschema is None, "jsonschema not installed")
    def test_snapshot_matches_schema_with_every_optional_model_on(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        for st in self.decoupled:
            jsonschema.validate(fds.build_snapshot(st), schema)


class DailyCheckTests(unittest.TestCase):
    def test_check_runs_and_crosses_to_the_yearly_cost(self):
        spec = {"coupled_scenario": str(COUPLED.relative_to(PROJECT_ROOT)),
                "decoupled_scenario": str(DECOUPLED.relative_to(PROJECT_ROOT)),
                "sensitivity_cases": [{"case": "build", "scale_to_build": True, "run_coupled": False}],
                "yearly_cross_check": {"run_file": "runs/decoupled_basil_karnataka.json"}}
        res = ddc.run_check(copy.deepcopy(spec), days=2)
        self.assertEqual(res["estimate_status"], "scenario_estimate")
        self.assertEqual([c["case"] for c in res["cases"]], ["base", "build"])
        build = res["cases"][1]
        self.assertIsNone(build["coupled"])
        self.assertGreater(build["decoupled"]["plant_loop_period"]["fish_water_n_g"],
                           res["cases"][0]["decoupled"]["plant_loop_period"]["fish_water_n_g"])
        y = res["yearly_cross_check"]
        self.assertEqual(y["currency_code"], "INR")
        self.assertIsNotNone(y["decoupled_cost_per_kg_plant_mid_rule"])
        self.assertTrue(all(c["decoupled_cost_per_kg_plant_mid"] is not None for c in y["cases"]))
        self.assertTrue(any("Not included" in line for line in ddc.summary_lines(res)))


if __name__ == "__main__":
    unittest.main()
