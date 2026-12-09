"""Plant run template: coriander runs in the engine; iron chelate line in fish loops (Batch 057, candidate)."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import configure_system as cs  # noqa: E402
import nitrogen_balance as nb  # noqa: E402
import simulate_day  # noqa: E402

RUN_FIELDS = [("environment", "preferred_pH"), ("environment", "tolerated_pH"), ("environment", "preferred_temp_c"),
              ("environment", "tolerated_temp_c"), ("nutrient_response", "shoot_n_uptake_model")]


class PlantTemplateTests(unittest.TestCase):
    def test_every_simulated_crop_has_the_run_fields(self):
        sizing = json.loads((ROOT / "data/catalog/species_sizing_v0.json").read_text(encoding="utf-8"))
        for plant in sizing["plants"]:
            if not plant.get("simulation_supported"):
                continue
            prof = simulate_day.load_json(simulate_day.SPECIES_DIR / "plants" / f"{plant['species_key']}.json")
            for a, b in RUN_FIELDS:
                self.assertIn(b, prof[a], f"{plant['species_key']}: {a}.{b}")
            self.assertIsNotNone(simulate_day.crop_cycle_calibration(prof), plant["species_key"])

    def test_coriander_runs_in_the_year_run(self):
        sc = json.loads((ROOT / "data/simulation/scenarios/basil_raft_crop_cycle_ph_swing.json").read_text(encoding="utf-8"))
        sc["plant_crop"]["species_id"] = "plant_coriander"
        sc["plant_crop"]["plant_count"] = 545
        res = nb.run(copy.deepcopy(sc), {"source": "feeding_schedule"}, tanks=4, beds=4)
        self.assertGreater(res["plants"]["harvest_kg_per_year"], 0)
        canon = json.loads((ROOT / "data/knowledge/species/plants/coriander.json").read_text(encoding="utf-8"))
        self.assertIsNone(canon["nutrient_response"]["aquaponics_nitrateN_anchor_mg_L"])
        self.assertIn("nitrate_anchor_gap", canon["nutrient_response"])


class IronLineTests(unittest.TestCase):
    def test_coupled_build_has_an_iron_line_and_a_gap(self):
        build = json.loads((ROOT / "runs/configure_basil_dwc_karnataka.json").read_text(encoding="utf-8"))
        res = cs.build_result(build["configurator"]["build"], run_simulation=False)
        mid = res["cases"]["mid"]
        line = next(r for r in mid["running"] if r["line_id"] == "iron_chelate")
        self.assertGreater(line["quantity"], 0)
        self.assertIsNone(line["cost_per_year"])


if __name__ == "__main__":
    unittest.main()
