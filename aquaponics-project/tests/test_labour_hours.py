"""Work hours per farm task: drivers, scaling, gaps, sources and the configurator regime (Approval Batch 052)."""
import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import labour_hours as lh  # noqa: E402

FACTS = ROOT / "data" / "knowledge" / "atomic_facts" / "labour_task_facts.json"


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def unit(**kw):
    base = {"crop": "lettuce", "area_m2": 10.0, "seedlings_per_week": 100.0, "transplants_per_week": 100.0,
            "plant_kg_per_yr": 500.0, "fish_batches_per_yr": 10.0}
    base.update(kw)
    return base


class DriverTests(unittest.TestCase):
    def setUp(self):
        self.model = lh.load_model()
        self.tasks = {t["task_id"]: t for t in self.model["tasks"]}

    def test_per_day_minutes_to_hours_per_week(self):
        h = lh.task_hours_per_week(self.tasks["daily_checks"], unit(), "mid")
        self.assertAlmostEqual(h, 6.0 * 7 / 60)

    def test_every_days_mid_is_mean_rate(self):
        # records: 5 min, once a week (low) to daily (high); mid rate = (1/7 + 1) / 2 per day
        h = lh.task_hours_per_week(self.tasks["records"], unit(), "mid")
        self.assertAlmostEqual(h, 5.0 * ((1 / 7 + 1) / 2) * 7 / 60)

    def test_events_per_day(self):
        h = lh.task_hours_per_week(self.tasks["solids_purge"], unit(), "high")
        self.assertAlmostEqual(h, 2.0 * 3 * 7 / 60)

    def test_crop_work_scales_with_plants_and_kg(self):
        one = lh.task_hours_per_week(self.tasks["seeding"], unit(seedlings_per_week=100), "mid")
        two = lh.task_hours_per_week(self.tasks["seeding"], unit(seedlings_per_week=200), "mid")
        self.assertAlmostEqual(two, 2 * one)
        k1 = lh.task_hours_per_week(self.tasks["harvest_and_pack"], unit(plant_kg_per_yr=500), "low")
        self.assertAlmostEqual(k1, 0.0822 * 500 / 52.14)

    def test_fixed_care_does_not_scale_with_area(self):
        small = lh.unit_hours(unit(area_m2=10.0), self.model)["by_group_hours_per_week"]["daily"]["mid"]
        large = lh.unit_hours(unit(area_m2=100.0), self.model)["by_group_hours_per_week"]["daily"]["mid"]
        self.assertAlmostEqual(small, large)

    def test_missing_input_becomes_gap_not_zero(self):
        res = lh.unit_hours(unit(fish_batches_per_yr=None), self.model)
        self.assertNotIn("fish_stocking", [t["task_id"] for t in res["tasks"]])
        self.assertIn("fish_stocking", [g["task_id"] for g in res["gaps"]])

    def test_unknown_crop_rate_is_gap(self):
        res = lh.unit_hours(unit(crop="tomato"), self.model)
        self.assertIn("harvest_and_pack", [g["task_id"] for g in res["gaps"]])

    def test_unknown_driver_raises(self):
        with self.assertRaises(ValueError):
            lh.task_hours_per_week({"task_id": "x", "driver": "per_moon"}, unit(), "mid")

    def test_low_mid_high_order_and_not_costed(self):
        res = lh.unit_hours(unit(), self.model)
        h = res["hours_per_week"]
        self.assertLessEqual(h["low"], h["mid"])
        self.assertLessEqual(h["mid"], h["high"])
        self.assertFalse(res["costed"])
        self.assertEqual(res["estimate_status"], "scenario_estimate")


class StarterUnitTests(unittest.TestCase):
    def test_run_file_gives_every_crop(self):
        mod = load_script("labour_hours")
        res = mod.run_spec(json.loads((ROOT / "runs" / "labour_hours.json").read_text(encoding="utf-8")))
        self.assertEqual([c["unit"]["crop"] for c in res["cases"]], ["basil", "lettuce", "coriander"])
        for c in res["cases"]:
            # A small unit sits above the large-farm per-m2 rates (fixed daily care), and below 1 h/m2/week.
            self.assertGreater(c["hours_per_m2_yr"]["mid"], 14.58)
            self.assertLess(c["hours_per_m2_yr"]["high"], 52.14)
            self.assertIn("fish_stocking", [t["task_id"] for t in c["tasks"]])
            for gap in ("raft_wash", "fish_harvest", "delivery"):
                self.assertIn(gap, [g["task_id"] for g in c["gaps"]])


class SourceTests(unittest.TestCase):
    def test_every_model_truth_exists_and_is_batch_052_candidate(self):
        facts = {f["fact_id"]: f for f in json.loads(FACTS.read_text(encoding="utf-8"))["facts"]}
        for f in facts.values():
            # Approval Batch 052 (Ajit, 2026-12-08) accepted these; the rest stay candidates.
            if f["fact_id"] in {'LAB_0001', 'LAB_0007'}:
                self.assertEqual(f["status"], "accepted")
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit")
            else:
                self.assertEqual(f["status"], "provisional")
            self.assertEqual(f["approval_batch"], "batch_052")
            self.assertIn(f["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))
            self.assertIn("corroboration", f["review_metadata"])
        model = lh.load_model()
        for t in model["tasks"]:
            for tid in t["truths"]:
                self.assertIn(tid, facts, f"{t['task_id']} cites missing {tid}")
            self.assertIn(t["confidence"], ("high", "medium", "low"))


class ConfiguratorTests(unittest.TestCase):
    def test_task_regime_reports_hours_and_leaves_cost_unchanged(self):
        cs = load_script("configure_system")
        build = json.loads((ROOT / "runs" / "configure_basil_dwc_karnataka.json").read_text(encoding="utf-8"))
        build = build["configurator"]["build"]
        base = cs.build_result(copy.deepcopy(build), run_simulation=False)["cases"]["mid"]
        task = cs.build_result(dict(copy.deepcopy(build), labour_regime="task_model_owner_uncosted"),
                               run_simulation=False)["cases"]["mid"]
        self.assertIsNone(task["labour"]["cost_per_year"])
        self.assertGreater(task["labour"]["hours_per_year"], 0)
        self.assertIn("task_model", task["labour"])
        self.assertEqual(base["cost_per_kg_plant"], task["cost_per_kg_plant"])


if __name__ == "__main__":
    unittest.main()
