import importlib.util
import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))


def load(name):
    spec = importlib.util.spec_from_file_location(name, PROJECT_ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault(name, mod)
    spec.loader.exec_module(mod)
    return mod


cg = load("configurator_grid")
bev = cg.bev


class GridTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        run = json.loads((PROJECT_ROOT / "runs/configurator_grid.json").read_text(encoding="utf-8"))["configurator_grid"]
        run = {**run, "sites": ["karnataka"]}
        run["structures"] = {"karnataka": run["structures"]["karnataka"][:2]}
        cls.grid = cg.run_grid(run)
        be = json.loads((PROJECT_ROOT / "runs/break_even_view.json").read_text(encoding="utf-8"))["break_even_view"]
        cls.view = bev.run_view({**be, "markets": {"karnataka": be["markets"]["karnataka"]}})

    def test_base_structure_rows_match_the_break_even_view(self):
        rows = {r["key"]: r for r in self.grid["rows"]}
        for crop in self.view["markets"][0]["crops"]:
            for unit in crop["units"]:
                key = "|".join(("karnataka", "polyhouse_nv", crop["crop"], crop["fish"], unit["unit"]))
                self.assertEqual(rows[key]["score"], unit["score"], key)
                self.assertEqual(rows[key]["margin_per_kg_plant_worst_mid_best"], unit["margin_per_kg_plant_worst_mid_best"])
                self.assertEqual(rows[key]["cost_per_kg_plant"]["mid"], unit["cases"]["mid"]["cost_per_kg_plant"])

    def test_grid_covers_every_combination_once(self):
        keys = [r["key"] for r in self.grid["rows"]]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(len(keys), 2 * 3 * 2 * 3)  # structures x crops x fish x unit types

    def test_structure_swap_changes_cost_not_yield(self):
        rows = {r["key"]: r for r in self.grid["rows"]}
        a, b = rows["karnataka|polyhouse_nv|basil|tilapia|coupled"], rows["karnataka|shade_net_house|basil|tilapia|coupled"]
        self.assertNotEqual(a["cost_per_kg_plant"]["mid"], b["cost_per_kg_plant"]["mid"])
        self.assertEqual(a["plant_kg_yr_mid"], b["plant_kg_yr_mid"])

    def test_labelled_scenario_estimate(self):
        self.assertEqual(self.grid["estimate_status"], "scenario_estimate")
        self.assertIn("not validated", self.grid["label"])


if __name__ == "__main__":
    unittest.main()
