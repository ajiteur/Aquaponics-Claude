import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import configure_system as cs  # noqa: E402
import game_step  # noqa: E402
import nursery  # noqa: E402

SIZING = json.loads((PROJECT_ROOT / "data" / "catalog" / "species_sizing_v0.json").read_text(encoding="utf-8"))
NURSERY_KEYS = ("sow_to_transplant_days", "nursery_cell_density_per_m2", "transplant_readiness")


class PlanTests(unittest.TestCase):
    def test_nursery_keeps_bed_cycles_and_adds_days_before_harvest(self):
        p = nursery.plan(14, 26, None, 2600, 3000, 1000)
        self.assertAlmostEqual(p["bed_cycles_per_yr_with_nursery"], 365 / 26)
        self.assertAlmostEqual(p["bed_cycles_per_yr_seeded_in_bed"], 365 / 40)
        self.assertEqual(p["seed_to_first_harvest_days"], 40)
        self.assertAlmostEqual(p["seedlings_in_nursery_staggered"], 2600 * 14 / 365)
        self.assertAlmostEqual(p["nursery_tray_area_m2_one_batch"], 3.0)

    def test_cut_and_regrow_spreads_nursery_days_over_the_cuts(self):
        p = nursery.plan(16, 28, 4, None, None, None)
        self.assertAlmostEqual(p["bed_cycles_per_yr_seeded_in_bed"], 365 / (28 + 16 / 4))
        self.assertIsNone(p["nursery_tray_area_m2_staggered"])

    def test_missing_inputs_are_gaps_not_guesses(self):
        p = nursery.plan(None, 26, None, 2600, 3000, None)
        self.assertIsNone(p["seed_to_first_harvest_days"])
        self.assertIsNone(p["nursery_overlap_gain_fraction"])
        self.assertEqual(len(p["gaps"]), 2)

    def test_readiness_flags_young_old_and_unsourced_checks(self):
        entry = next(s for s in SIZING["plants"] if s["species_key"] == "lettuce")["sizing"]
        sow, ready = entry["sow_to_transplant_days"], entry["transplant_readiness"]
        result = lambda age, **kw: {c["check"]: c["result"] for c in nursery.readiness(ready, sow, age, **kw)}
        self.assertEqual(result(5)["plug_age_days"], "not_yet")
        self.assertEqual(result(30)["plug_age_days"], "over")
        r = result(14, true_leaves=3, roots_visible=True)
        self.assertEqual((r["plug_age_days"], r["true_leaves"], r["roots_visible"]), ("ready", "ready", "ready"))
        self.assertEqual(result(14, true_leaves=1)["true_leaves"], "not_yet")
        self.assertEqual(result(14)["height_cm"], "gap")


class CatalogTests(unittest.TestCase):
    def test_every_plant_has_sourced_nursery_values(self):
        for plant in SIZING["plants"]:
            for key in NURSERY_KEYS:
                spec = plant["sizing"][key]
                self.assertEqual(spec["approval_batch"], "batch_038", (plant["species_key"], key))
                for sid in spec["source_ids"]:
                    self.assertIn(sid, SIZING["sources"], sid)
            sow = plant["sizing"]["sow_to_transplant_days"]
            self.assertLessEqual(sow["low"], sow["high"])


class ConfiguratorTests(unittest.TestCase):
    def test_nursery_changes_no_bed_yield_or_cost(self):
        """A nursery overlaps the bed cycle, so yield and cost per kg match a catalog without nursery values."""
        bare = copy.deepcopy(SIZING)
        for plant in bare["plants"]:
            for k in NURSERY_KEYS:
                plant["sizing"].pop(k)
        with tempfile.TemporaryDirectory() as tmp:
            bare_path = Path(tmp) / "species.json"
            bare_path.write_text(json.dumps(bare), encoding="utf-8")
            for crop in ("basil", "lettuce", "coriander"):
                run = json.loads((PROJECT_ROOT / "runs" / f"configure_{crop}_dwc_karnataka.json").read_text(encoding="utf-8"))
                build = run["configurator"]["build"]
                with_n = cs.build_result(build, run_simulation=False)
                without = cs.build_result(build, species_path=bare_path, run_simulation=False)
                for case in ("low_cost", "mid", "high_cost"):
                    a, b = with_n["cases"][case], without["cases"][case]
                    self.assertEqual(a["sizing"]["plant_kg_yr"], b["sizing"]["plant_kg_yr"], crop)
                    self.assertEqual(a["annual_cost_counted"], b["annual_cost_counted"], crop)
                    n = a["sizing"]["nursery"]
                    self.assertGreater(n["bed_cycles_per_yr_with_nursery"], n["bed_cycles_per_yr_seeded_in_bed"])
                    self.assertGreater(n["nursery_tray_area_m2_one_batch"], 0)
                    self.assertIsNone(b["sizing"]["nursery"]["sow_to_transplant_days"])


class GameTests(unittest.TestCase):
    def test_every_start_shows_a_nursery_tray(self):
        config = game_step.load_config()
        for entry in config["starts"]:
            s = game_step.start(entry["start_id"], config)
            days = [game_step.play_day(s, None, config)["nursery"] for _ in range(30)]
            self.assertTrue(all(d is not None for d in days), entry["start_id"])
            self.assertTrue(any(d["plug_age_days"] is not None for d in days))
            for d in days:
                self.assertGreaterEqual(d["sow_in_days"], 0)
                if d["plug_age_days"] is not None:
                    self.assertLessEqual(d["plug_age_days"], d["sow_to_transplant_days"]["high"])


if __name__ == "__main__":
    unittest.main()
