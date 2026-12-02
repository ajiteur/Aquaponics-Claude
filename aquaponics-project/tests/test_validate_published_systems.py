import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import validate_published_systems as vps  # noqa: E402


class ObservationRecordTests(unittest.TestCase):
    def test_records_have_reliability_and_are_candidates(self):
        data = json.loads(vps.OBS_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["approval_batch"], "pending_batch_003")
        self.assertGreaterEqual(len(data["records"]), 3)
        for rec in data["records"]:
            self.assertIn(rec["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))
            for key in ("source_gate", "confidence", "confidence_reason", "corroboration"):
                self.assertIn(key, rec["review_metadata"], rec["system_id"])
            self.assertIn(rec["validation_split"], ("tuned_against", "held_out"))

    def test_system_that_drove_a_change_is_tuned_against(self):
        # Rule (2026-12-01): a held-out farm that drives a model change moves to tuned_against.
        # Subramanian 2025 prompted the intake-limited fish structure, so the held-out set is
        # empty until new farms are added.
        data = json.loads(vps.OBS_PATH.read_text(encoding="utf-8"))
        rec = next(r for r in data["records"] if r["system_id"] == "subramanian_2025_al_ain_tilapia_lettuce")
        self.assertEqual(rec["validation_split"], "tuned_against")
        self.assertIn("Moved to tuned_against", rec["validation_split_note"])


class MetricTests(unittest.TestCase):
    def test_metric_error(self):
        m = vps.metric("x", 12.0, 10.0)
        self.assertAlmostEqual(m["error_fraction"], 0.2)
        self.assertTrue(m["within_25_percent"])
        self.assertFalse(vps.metric("x", 13.0, 10.0)["within_25_percent"])
        self.assertTrue(vps.metric("x", 12.0, 10.0)["scored"])

    def test_unscored_keeps_error_and_reason(self):
        m = vps.unscored(vps.metric("x", 20.0, 10.0), "why")
        self.assertFalse(m["scored"])
        self.assertEqual(m["excluded_reason"], "why")
        self.assertAlmostEqual(m["error_fraction"], 1.0)

    def test_hold_published_ph_zeroes_drift(self):
        s = {"nitrogen_model": {"pH_drift_per_mg_l_tan_removed": 0.01}}
        vps.hold_published_ph(s)
        self.assertEqual(s["nitrogen_model"]["pH_drift_per_mg_l_tan_removed"], 0.0)

    def test_free_ph_turns_on_buffer_without_hold(self):
        s = {"water_state": {"pH": 8.0}, "operations_policy": {"pH_control_enabled": True, "base_dosing_enabled": True}}
        vps.free_ph(s, 140.0, 140.0)
        self.assertEqual(s["water_chemistry"]["model"], "carbonate_alkalinity_buffer")
        self.assertEqual(s["water_state"]["alkalinity_mg_L_as_CaCO3"], 140.0)
        self.assertFalse(s["operations_policy"]["pH_control_enabled"])

    def test_metric_range(self):
        self.assertEqual(vps.metric_range("x", 1.1, 1.0, 1.2)["error_fraction"], 0.0)
        self.assertAlmostEqual(vps.metric_range("x", 0.5, 1.0, 1.2)["error_fraction"], -0.5)


class CommittedResultTests(unittest.TestCase):
    def test_results_file_is_labelled_and_lists_failures(self):
        results = json.loads(vps.RESULTS_PATH.read_text(encoding="utf-8"))
        self.assertEqual(results["estimate_status"], "scenario_estimate")
        self.assertEqual(len(results["cases"]), 4 + len(vps.FISH_RATION_CASES) + len(vps.BASIL_LIGHT_CASES))
        flagged = [
            f"{c['system_id']}: {m['metric']}"
            for c in results["cases"] for m in c["metrics"] if m["scored"] and m["within_25_percent"] is False
        ]
        self.assertEqual(len(flagged), len(results["failures"]))

    def test_score_is_split_into_tuned_and_held_out(self):
        results = json.loads(vps.RESULTS_PATH.read_text(encoding="utf-8"))
        splits = results["score_by_split"]
        self.assertEqual(set(splits), {"tuned_against", "held_out"})
        self.assertEqual(sum(v["scored_metric_count"] for v in splits.values()), results["scored_metric_count"])
        self.assertEqual(sum(len(v["failures"]) for v in splits.values()), len(results["failures"]))
        self.assertGreater(splits["held_out"]["scored_metric_count"], 0)  # Hadjeb and Solanki (2026-12-01)

    def test_subramanian_gain_uses_printed_intake(self):
        data = json.loads(vps.OBS_PATH.read_text(encoding="utf-8"))
        rec = next(r for r in data["records"] if r["system_id"] == "subramanian_2025_al_ain_tilapia_lettuce")
        case = vps.subramanian_case(rec)
        self.assertEqual(case["validation_split"], "tuned_against")
        self.assertEqual(len(case["metrics"]), 6)
        self.assertIn("legacy_fcr_over_temperature", case["sensitivity"])
        gain60 = next(m for m in case["metrics"] if m["metric"].endswith("_60g_m2") and m["metric"].startswith("fish_gain"))
        self.assertAlmostEqual(gain60["observed"], 682.93)

    def test_ph_free_runs_are_reported_not_scored(self):
        results = json.loads(vps.RESULTS_PATH.read_text(encoding="utf-8"))
        for case in results["cases"][:2]:
            self.assertEqual(case["ph_free"]["status"], "reported, not scored")
            self.assertEqual(len(case["ph_free"]["runs"]), 6)
        self.assertEqual(results["ph_buffer_checks"]["uvi_base_use"]["status"], "reported, not scored")

    def test_unscored_metrics_carry_a_reason(self):
        results = json.loads(vps.RESULTS_PATH.read_text(encoding="utf-8"))
        unscored = [m for c in results["cases"] for m in c["metrics"] if not m["scored"]]
        self.assertEqual(len(unscored), len(results["excluded_from_score"]))
        for m in unscored:
            self.assertTrue(m["excluded_reason"])
        self.assertEqual(results["scored_metric_count"],
                         sum(1 for c in results["cases"] for m in c["metrics"] if m["scored"]))


class HeldOutWarmClimateAndBasilTests(unittest.TestCase):
    def setUp(self):
        data = json.loads(vps.OBS_PATH.read_text(encoding="utf-8"))
        self.obs = {r["system_id"]: r for r in data["records"]}

    def test_new_cases_are_held_out_with_reliability(self):
        for key in (*vps.FISH_RATION_CASES, *vps.BASIL_LIGHT_CASES):
            rec = self.obs[key]
            self.assertEqual(rec["validation_split"], "held_out", key)
            self.assertIn(rec["review_metadata"]["corroboration"]["status"], ("corroborated", "single_source", "conflicting"))

    def test_ration_grow_out_legacy_fcr_is_default_at_full_temperature_factor(self):
        model = vps.fish_growth.load_model()
        end, fcr = vps.ration_grow_out(20.0, 30, 3.0, 30.0, model, legacy=True)
        self.assertGreater(end, 20.0)
        self.assertAlmostEqual(fcr, model["feed_conversion_ratio"]["simulation_default"], places=6)
        self.assertGreater(vps.ration_grow_out(20.0, 30, 3.0, 30.0, model)[0], 20.0)

    def test_fish_cases_report_the_batch_003_rule_as_sensitivity(self):
        case = vps.fish_ration_case(self.obs["solanki_2023_rohtak_gift_tilapia_clear_water"])
        self.assertIn("fish_end_mean_g", case["sensitivity"]["legacy_batch_003_fcr_over_temperature"]["all"])

    def test_hadjeb_scores_only_the_low_density_treatment(self):
        case = vps.fish_ration_case(self.obs["hadjeb_2026_biskra_tilapia_lettuce_nft"])
        scored = [m["metric"] for m in case["metrics"] if m["scored"]]
        self.assertEqual(sorted(scored), ["fcr_d1_5", "fish_end_mean_g_d1_5"])

    def test_unscorable_fish_records_are_reported_only(self):
        for key in ("hundley_2018_brasilia_tilapia_basil_gravel", "espinosa_moya_2018_irapuato_tilapia_herbs"):
            case = vps.fish_ration_case(self.obs[key])
            self.assertTrue(case["metrics"])
            self.assertFalse(any(m["scored"] for m in case["metrics"]), key)

    def test_basil_light_bands_are_reported_not_scored(self):
        results = json.loads(vps.RESULTS_PATH.read_text(encoding="utf-8"))
        bands = results["basil_light_bands"]
        self.assertEqual(set(bands), {"harika_2023_mumbai_pangasius_basil_nft", "fernandez_cabanas_2020_davis_basil_decoupled"})
        for band in bands.values():
            self.assertEqual(band["status"], "reported, not scored")
        basil_cases = [c for c in results["cases"] if c["system_id"] in vps.BASIL_LIGHT_CASES]
        self.assertFalse(any(m["scored"] for c in basil_cases for m in c["metrics"]))


if __name__ == "__main__":
    unittest.main()
