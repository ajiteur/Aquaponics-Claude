"""Tests for scripts/sensitivity_year.py (sensitivity over the year run and the cost view)."""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
_spec = importlib.util.spec_from_file_location("sensitivity_year", PROJECT_ROOT / "scripts" / "sensitivity_year.py")
sy = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("sensitivity_year", sy)
_spec.loader.exec_module(sy)

RUN = json.loads((PROJECT_ROOT / "runs" / "sensitivity_year.json").read_text(encoding="utf-8"))["sensitivity_year"]
INPUTS = {i["id"]: i for i in RUN["year_inputs"]}


class SensitivityYearTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.case = sy.Case(RUN["cases"][0], RUN)  # basil, Karnataka

    def test_base_matches_unpatched_year_run_and_configurator(self):
        res = sy.nb.run(copy.deepcopy(self.case.scenario), {"source": "feeding_schedule"}, **self.case.layout)
        self.assertEqual(self.case.base["fish_cycles_per_year"], res["fish"]["cycles_per_year_per_tank"])
        self.assertEqual(self.case.base["plant_kg_per_m2_year"], res["plants"]["harvest_kg_per_m2_year"])
        unlinked = sy.cs.evaluate_case(self.case.catalog, self.case.build, "mid", self.case.components)
        self.assertAlmostEqual(self.case.base["cost_per_kg_plant"], unlinked["cost_per_kg_plant"], places=6)

    def test_ranged_value_is_swept_from_canon_and_files_are_untouched(self):
        before = sy.fish_growth.load_model()
        rows = sy.year_rows(self.case, [sy.YearInput(INPUTS["growth.maintenance_feed"])])
        self.assertEqual((rows[0]["low"], rows[0]["high"]), (1.1, 1.7))
        self.assertGreater(rows[0]["swing"]["fish_cycles_per_year"], 0)
        self.assertEqual(sy.fish_growth.load_model(), before)
        self.assertEqual(sy.simulate_day.load_json.__module__, "simulate_day")

    def test_value_without_range_gets_probe_not_rank(self):
        rows = sy.year_rows(self.case, [sy.YearInput(INPUTS["stages.tilapia_market_g"])])
        self.assertIn("no_range", rows[0]["flags"])
        self.assertIsNone(rows[0]["swing"])
        self.assertNotEqual(rows[0]["probe_10pct"]["fish_cycles_per_year"], 0)

    def test_bad_path_is_reported_missing(self):
        rows = sy.year_rows(self.case, [sy.YearInput({"id": "x", "model": "fish_growth", "path": "no.such.value"})])
        self.assertEqual(rows[0]["flags"], ["missing"])

    def test_case_result_is_labelled_and_ranked(self):
        inputs = [sy.YearInput(INPUTS[k]) for k in ("growth.size_table_ration", "stages.tilapia_stocking_g")]
        res = sy.run_case(self.case, inputs, top=5)
        top_cycles = res["ranked"]["fish_cycles_per_year"]
        self.assertEqual(top_cycles[0]["input_id"], "growth.size_table_ration")
        self.assertTrue(all(r["set"] == "year_run" for r in top_cycles))
        self.assertTrue(any(r["set"] == "configurator" for r in res["ranked"]["cost_per_kg_plant"]))
        out = {"estimate_status": "scenario_estimate", "top_n": 5, "overall": sy.overall([res], 5), "cases": [res]}
        text = "\n".join(sy.summary_lines(out))
        self.assertIn("scenario_estimate", text)
        self.assertIn("transport, own labour, land, packaging", text)


if __name__ == "__main__":
    unittest.main()
