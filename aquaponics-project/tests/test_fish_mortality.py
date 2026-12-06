"""Fish deaths model (candidate, Approval Batch 043)."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import farm_day_snapshot as fds  # noqa: E402
import fish_mortality as fm  # noqa: E402
import simulate_day  # noqa: E402

FACTS_DIR = ROOT / "data" / "knowledge" / "atomic_facts"
UVI = ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle_uvi_feed_ratio.json"
CLEAN = {"nh3_n_mg_l": 0.01, "do_min_mg_l": 6.0, "temp_c": 28.0}


def fact_ids() -> set:
    ids = set()
    for path in FACTS_DIR.glob("*.json"):
        doc = json.loads(path.read_text(encoding="utf-8"))
        ids |= {f["fact_id"] for f in (doc["facts"] if isinstance(doc, dict) else doc) if "fact_id" in f}
    return ids


def cited(node) -> set:
    if isinstance(node, dict):
        return set(node.get("fact_ids", [])).union(*(cited(v) for v in node.values()))
    if isinstance(node, list):
        return set().union(*(cited(v) for v in node)) if node else set()
    return set()


class RateTests(unittest.TestCase):
    def test_rate_reproduces_the_sourced_cycle_survival(self):
        # FISH_0006 / FMORT_0001: 98.3 % in 168 d; FST_0008: 90 % in 180 d.
        self.assertAlmostEqual(fm.cycle_survival("tilapia", 300, 168, "low"), 0.983, places=4)
        self.assertAlmostEqual(fm.cycle_survival("tilapia", 300, 180, "high"), 0.90, places=4)
        self.assertAlmostEqual(fm.cycle_survival("common_carp", 500, 215, "low"), 0.97, places=4)

    def test_cases_are_ordered_and_mid_is_the_midpoint(self):
        for sp, g in (("tilapia", 10), ("tilapia", 300), ("fish_common_carp", 50), ("common_carp", 500)):
            low, mid, high = (fm.background_rate(sp, g, c) for c in fm.CASES)
            self.assertLessEqual(low, mid)
            self.assertLessEqual(mid, high)
            self.assertAlmostEqual(mid, (low + high) / 2)

    def test_nursery_loses_more_per_day_than_growout(self):
        self.assertEqual(fm.phase("tilapia", 49.9), "nursery")
        self.assertEqual(fm.phase("tilapia", 50.0), "growout")
        self.assertGreater(fm.background_rate("tilapia", 10), 5 * fm.background_rate("tilapia", 300))

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            fm.background_rate("tilapia", 0)
        with self.assertRaises(ValueError):
            fm.background_rate("tilapia", 100, "worst")
        with self.assertRaises(KeyError):
            fm.background_rate("fish_trout", 100)
        with self.assertRaises(ValueError):
            fm.day_deaths("tilapia", -1, 100)


class EventTests(unittest.TestCase):
    def test_clean_water_has_no_events(self):
        for case in fm.CASES:
            self.assertEqual(fm.events("tilapia", case, **CLEAN), [])

    def test_each_lethal_limit_fires(self):
        cases = {"ammonia": {**CLEAN, "nh3_n_mg_l": 3.0}, "low_oxygen": {**CLEAN, "do_min_mg_l": 0.5},
                 "cold": {**CLEAN, "temp_c": 9.0}, "heat": {**CLEAN, "temp_c": 43.0}}
        for name, readings in cases.items():
            hits = fm.events("tilapia", "low", **readings)
            self.assertEqual([h["event"] for h in hits], [name])
            self.assertAlmostEqual(hits[0]["death_share"], 1 - 0.5 ** 0.25, places=4)

    def test_ammonia_limit_depends_on_case(self):
        # FMORT_0009 0.86 (high deaths) to FMORT_0008 2.88 (low deaths) mg/L NH3-N.
        reading = {**CLEAN, "nh3_n_mg_l": 1.0}
        self.assertTrue(fm.events("tilapia", "high", **reading))
        self.assertFalse(fm.events("tilapia", "low", **reading))

    def test_missing_reading_is_not_checked(self):
        self.assertEqual(fm.events("tilapia", "high", nh3_n_mg_l=None, do_min_mg_l=None, temp_c=None), [])


class CountTests(unittest.TestCase):
    def test_whole_fish_and_carry(self):
        total, carry = 0, 0.0
        for _ in range(168):
            r = fm.day_deaths("tilapia", 1000, 300, "low", carry=carry, **CLEAN)
            total, carry = total + r["deaths"], r["carry"]
            self.assertIsInstance(r["deaths"], int)
        self.assertEqual(total, 17)  # 1.7 % of 1,000 over the UVI cycle (FISH_0006)

    def test_an_empty_tank_has_no_deaths(self):
        self.assertEqual(fm.day_deaths("tilapia", 0, 300)["deaths"], 0)

    def test_deaths_never_exceed_the_count(self):
        r = fm.day_deaths("tilapia", 3, 300, "high", carry=10.0, **CLEAN)
        self.assertEqual(r["deaths"], 3)


class EngineTests(unittest.TestCase):
    @staticmethod
    def run_days(case, days=28, edit=None):
        s = json.loads(UVI.read_text(encoding="utf-8"))
        if case:
            s["fish_mortality"] = {"model": fm.MODEL_ID, "case": case}
        if edit:
            edit(s)
        for _ in range(days):
            simulate_day.step_day(s)
        return s

    def test_off_without_the_block(self):
        s = self.run_days(None, days=5)
        self.assertEqual(s["fish_batch"]["count"], 1145)
        self.assertIsNone(s["derived"]["fish_mortality"])
        self.assertEqual(fds.build_snapshot(s)["layers"]["fish"]["mortality_count"]["status"], "placeholder")

    def test_dead_fish_leave_at_the_average_weight(self):
        off, on = self.run_days(None), self.run_days("high")
        dead = on["fish_batch"]["mortality_count"]
        self.assertGreater(dead, 0)
        self.assertEqual(on["fish_batch"]["count"], 1145 - dead)
        self.assertAlmostEqual(on["fish_batch"]["average_weight_g"], off["fish_batch"]["average_weight_g"], delta=0.05)
        snap = fds.build_snapshot(on)["layers"]["fish"]
        self.assertEqual(snap["mortality_count"]["status"], "modelled")
        self.assertEqual(snap["count"]["value"], on["fish_batch"]["count"])

    def test_uvi_result_stays_within_5_percent(self):
        # 28-day UVI basil run: fish biomass and nitrate (the basil's N) within 5 % of the no-deaths run.
        off, on = self.run_days(None), self.run_days("mid")
        self.assertLess(abs(on["fish_batch"]["total_biomass_kg"] / off["fish_batch"]["total_biomass_kg"] - 1), 0.05)
        self.assertLess(abs(on["water_state"]["nitrate_mg_L"] / off["water_state"]["nitrate_mg_L"] - 1), 0.05)
        # UVI grow-out: 77 fish/m3 to 814 g in 168 d gave 61.5 kg/m3 at 98.3 % survival (FISH_0006).
        yield_mid = 77 * 0.814 * fm.cycle_survival("tilapia", 300, 168, "mid")
        self.assertLess(abs(yield_mid / 61.5 - 1), 0.05)

    def test_cold_night_kills_fish(self):
        def cold(s):
            s["water_state"]["water_temperature_c"] = 9.0
        s = self.run_days("mid", days=1, edit=cold)
        self.assertEqual([e["event"] for e in s["derived"]["fish_mortality"]["events"]], ["cold"])
        self.assertGreater(s["fish_batch"]["mortality_count"], 100)


class DataTests(unittest.TestCase):
    def test_every_cited_fact_exists(self):
        model = fm.load_model()
        missing = cited(model) - fact_ids()
        self.assertEqual(missing, set())

    def test_new_truths_are_candidates_of_batch_043(self):
        doc = json.loads((FACTS_DIR / "fish_mortality_facts.json").read_text(encoding="utf-8"))
        for f in doc["facts"]:
            # Approval Batch 043 (2026-12-06) accepted FMORT_0001, 0006 and 0013; the rest stay candidates.
            if f["fact_id"] in ("FMORT_0001", "FMORT_0006", "FMORT_0013"):
                self.assertEqual(f["status"], "accepted")
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit")
            else:
                self.assertEqual(f["status"], "provisional")
            self.assertEqual(f["approval_batch"], "batch_043")
            self.assertIn("Batch 043", f["certainty"]["basis"])


if __name__ == "__main__":
    unittest.main()
