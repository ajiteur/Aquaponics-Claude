"""Biofilter start-up model: calibration, temperature, mature-state match, start methods, bad inputs (Batch 051)."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import biofilter_startup as bs  # noqa: E402
import nitrification_model  # noqa: E402

FACTS = ROOT / "data" / "knowledge" / "atomic_facts" / "biofilter_startup_facts.json"
RUN = json.loads((ROOT / "runs" / "biofilter_startup.json").read_text(encoding="utf-8"))


def starter():
    from importlib import util
    spec = util.spec_from_file_location("bfs_script", ROOT / "scripts" / "biofilter_startup.py")
    mod = util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.load_scenario(RUN["biofilter_startup"])


SCENARIO = starter()
MODEL = bs.load_model()


def run(kind, **kw):
    method = {"id": kind, "kind": kind, **{k: kw.pop(k) for k in ("seeded", "test_and_act") if k in kw}}
    return bs.run(copy.deepcopy(SCENARIO), method, model=MODEL, **kw)


class CalibrationTests(unittest.TestCase):
    def test_fishless_mid_case_meets_cycling_targets(self):
        r = run("fishless", temp_c=28, days=60)
        doses = [x["day"] for x in r["daily"] if x["ammonia_dose_g_n"] > 0]
        self.assertAlmostEqual(doses[1] - 1, 12, delta=1)   # first dose cleared: ammonia oxidisers working
        self.assertAlmostEqual(r["ready_day"], 28, delta=1)  # FAO 3-6 weeks, Tyson 3-4 weeks
        self.assertEqual(r["estimate_status"], "scenario_estimate")

    def test_seeded_start_is_about_half_the_unseeded_time(self):
        seeded = run("fishless", seeded=True, temp_c=28, days=60)["ready_day"]
        self.assertAlmostEqual(seeded / 28, 10.7 / 22.2, delta=0.05)  # Carmignani and Bennett 1977

    def test_rate_cases_bracket_the_targets(self):
        for case, target in (("fast", 21), ("slow", 42)):
            self.assertAlmostEqual(run("fishless", temp_c=28, rate_case=case, days=80)["ready_day"], target, delta=1)

    def test_nitrite_peaks_after_ammonia_falls(self):
        r = run("fish_in_fingerlings", temp_c=28)
        self.assertGreater(r["summary"]["peak_nitrite_day"], r["summary"]["peak_tan_day"])


class TemperatureTests(unittest.TestCase):
    def test_cooler_water_takes_longer(self):
        days = [run("fishless", temp_c=t, days=120)["ready_day"] for t in (28, 24, 20)]
        self.assertLess(days[0], days[1])
        self.assertLess(days[1], days[2])
        # Arrhenius k mid 0.0925 per C: 8 C cooler is about e^(0.0925 x 8) = 2.1 times slower
        self.assertAlmostEqual(days[2] / days[0], 2.1, delta=0.6)


class MatureStateTests(unittest.TestCase):
    def test_capacity_never_exceeds_surface_capacity(self):
        r = run("fish_in_fingerlings", temp_c=28)
        cap = r["surface_capacity_g_day"]
        self.assertTrue(all(x["aob_capacity_g_n_day"] <= cap + 1e-6 and x["nob_capacity_g_n_day"] <= cap + 1e-6
                            for x in r["daily"]))

    def test_ready_unit_matches_the_mature_nitrification_model(self):
        r = run("fishless", temp_c=28, days=60)
        unit = bs.unit_setup(SCENARIO, nitrification_model.load_model())
        nmodel = nitrification_model.load_model()
        f_env = (nitrification_model.ph_factor(SCENARIO["water_state"]["pH"], nmodel)
                 * nitrification_model.temperature_factor(28, nmodel)
                 * nitrification_model.do_factor(SCENARIO["water_state"]["dissolved_oxygen_mg_L"], nmodel))
        last = r["daily"][-1]
        self.assertAlmostEqual(last["aob_capacity_g_n_day"], unit["surface_capacity_g_day"], places=1)
        tan_in = last["feed_g"] * unit["tan_per_g_feed_mg"] / 1000.0
        steady = nitrification_model.steady_state_tan_mg_l(tan_in, unit["surface_capacity_g_day"] * f_env,
                                                           unit["tan_sat_mg_l"])
        self.assertAlmostEqual(last["tan_mg_l"], steady, delta=0.1)


class MethodTests(unittest.TestCase):
    def test_test_and_act_keeps_nitrite_near_the_action_level(self):
        plain = run("fish_in_fingerlings", temp_c=28)["summary"]
        tac = run("fish_in_fingerlings", test_and_act=True, temp_c=28)["summary"]
        self.assertLess(tac["peak_nitrite_with_fish_mg_n_l"], plain["peak_nitrite_with_fish_mg_n_l"] / 5)
        self.assertGreater(tac["water_exchanged_l"], 0)
        self.assertGreater(tac["feed_skipped_kg"], 0)

    def test_fishless_keeps_fish_out_of_the_spike(self):
        s = run("fishless", temp_c=28)["summary"]
        self.assertEqual(s["days_nitrite_over_guide_limit"], 0)
        self.assertGreater(s["ammonia_dosed_g_n"], 0)

    def test_light_stocking_is_capped_at_the_design_tank(self):
        r = run("fish_in_light", temp_c=28, days=5)
        full = bs.design_cohorts(SCENARIO, 4)
        self.assertLessEqual(r["daily"][0]["fish_kg"], full[0]["count"] * 60 / 1000.0)

    def test_unknown_method_is_refused(self):
        with self.assertRaises(ValueError):
            bs.run(copy.deepcopy(SCENARIO), {"id": "x", "kind": "fish_in_magic"}, model=MODEL)


class RunFileTests(unittest.TestCase):
    def test_run_spec_labels_every_case(self):
        from importlib import util
        spec = util.spec_from_file_location("bfs_script2", ROOT / "scripts" / "biofilter_startup.py")
        mod = util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        small = copy.deepcopy(RUN)
        small["biofilter_startup"].update(water_temp_cases_c=[28], rate_cases=["mid"], ph_cases=[6.9], days=30)
        result = mod.run_spec(small)
        self.assertEqual(result["estimate_status"], "scenario_estimate")
        self.assertEqual(len(result["cases"]), len(RUN["biofilter_startup"]["methods"]))
        self.assertTrue(mod.summary_lines(result))


class TruthTests(unittest.TestCase):
    def test_truths_are_batch_051_candidates_with_reliability(self):
        facts = json.loads(FACTS.read_text(encoding="utf-8"))["facts"]
        self.assertEqual(len(facts), 14)
        for f in facts:
            # Approval Batch 051 (Ajit, 2026-12-08) accepted these; the rest stay candidates.
            if f["fact_id"] in {'BFS_0002', 'BFS_0003', 'BFS_0005', 'BFS_0006', 'BFS_0011', 'BFS_0012'}:
                self.assertEqual(f["status"], "accepted")
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit")
            else:
                self.assertEqual(f["status"], "provisional")
            self.assertEqual(f["approval_batch"], "batch_051")
            self.assertIn("Batch 051", f["certainty"]["basis"])
            rm = f["review_metadata"]
            for key in ("source_gate", "source_gate_reason", "confidence_reason", "corroboration"):
                self.assertTrue(rm.get(key), (f["fact_id"], key))
            self.assertIn(f["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))

    def test_model_cites_only_existing_truths(self):
        import re
        ids = {f["fact_id"] for f in json.loads(FACTS.read_text(encoding="utf-8"))["facts"]}
        text = (ROOT / "data" / "knowledge" / "models" / "biofilter_startup_models.json").read_text(encoding="utf-8")
        self.assertTrue(set(re.findall(r"BFS_\d{4}", text)) <= ids)


if __name__ == "__main__":
    unittest.main()
