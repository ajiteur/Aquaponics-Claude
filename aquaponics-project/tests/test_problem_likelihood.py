"""Problem likelihood per card: survey shares, year-run rule days, start-up events (candidate, Approval Batch 061 E)."""

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "data" / "knowledge" / "models" / "problem_likelihood_models.json"
GUIDE = ROOT / "data" / "game" / "problem_guide_v0.json"
FACTS = ROOT / "data" / "knowledge" / "atomic_facts" / "problem_frequency_facts.json"
RUN_FILE = ROOT / "runs" / "problem_likelihood.json"
CLASSES = {"common", "occasional", "rare", "up_to_common", "up_to_occasional", "up_to_rare", "every_start",
           "not_triggered", "gap"}


def load(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def load_script():
    spec = importlib.util.spec_from_file_location("problem_likelihood", ROOT / "scripts" / "problem_likelihood.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class ModelFileTests(unittest.TestCase):
    def test_every_card_has_one_entry(self):
        cards = {c["problem_id"] for c in load(GUIDE)["problems"]}
        self.assertEqual(set(load(MODEL)["cards"]), cards)

    def test_survey_shares_cite_candidate_truths(self):
        facts = {f["fact_id"]: f for f in load(FACTS)["facts"]}
        for pid, entry in load(MODEL)["cards"].items():
            for s in entry.get("survey") or []:
                self.assertIn(s["fact_id"], facts, pid)
                self.assertIn(s["scope"], ("card", "group"), pid)
                self.assertTrue(0 < s["share_pct"] <= 100, pid)
                text = facts[s["fact_id"]]["statement"].replace(" %", "%")
                self.assertTrue(f"{s['share_pct']}%" in text or f"{s['share_pct']}0%" in text, pid)

    def test_truths_are_candidates_with_reliability(self):
        for f in load(FACTS)["facts"]:
            # Approval Batch 061 E (Ajit, 2026-12-09) kept PFQ_0004 as a candidate.
            if f["fact_id"] == "PFQ_0004":
                self.assertEqual(f["status"], "provisional")
                self.assertEqual(f["provisional_reason"], "candidate_pending_user_review")
            else:
                self.assertEqual(f["status"], "accepted", f["fact_id"])
                self.assertEqual(f["review_metadata"]["approval"]["approved_by"], "Ajit")
            r = f["review_metadata"]
            for key in ("source_gate", "source_gate_reason", "confidence_reason", "corroboration"):
                self.assertTrue(r.get(key), (f["fact_id"], key))
            self.assertIn(f["source_metadata"]["source_tier"], ("tier_1", "tier_2", "tier_3"))


class RunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_script()
        cls.res = cls.mod.run_spec(load(RUN_FILE))
        cls.cards = {c["problem_id"]: c for c in cls.res["cards"]}

    def test_every_card_gets_a_known_class(self):
        self.assertEqual(len(self.cards), len(load(GUIDE)["problems"]))
        for pid, c in self.cards.items():
            self.assertIn(c["class"], CLASSES, pid)
        self.assertEqual(sum(self.res["class_counts"].values()), len(self.cards))

    def test_group_share_is_only_an_upper_bound(self):
        c = self.cards["strep_in_warm_water"]
        self.assertEqual(c["survey_scope"], "group")
        self.assertTrue(c["class"].startswith("up_to_"))
        self.assertEqual(self.cards["power_cut"]["class"], "occasional")

    def test_card_with_no_evidence_is_a_gap(self):
        self.assertEqual(self.cards["lettuce_tipburn"]["class"], "gap")

    def test_rule_days_follow_the_run(self):
        cases = {y["case"]: y["rule_days_pct"] for y in self.res["year_run_cases"]}
        self.assertEqual(cases["restock_same_day"]["fish_water_cool"], 0.0)
        unheated = [v for k, v in cases.items() if "unheated" in k]
        self.assertTrue(all(v["fish_water_cool"] > 50 for v in unheated))
        self.assertLess(cases["sequential_4x3"]["nitrate_short"], cases["restock_same_day"]["nitrate_short"])

    def test_cool_start_has_more_nitrite_days(self):
        s = {(x["method"], x["water_temp_c"]): x for x in self.res["startup_cases"]}
        self.assertGreater(s[("fish_in_fingerlings", 20)]["days_nitrite_over_guide_limit"],
                           s[("fish_in_fingerlings", 28)]["days_nitrite_over_guide_limit"])
        self.assertEqual(self.cards["nitrite_spike_new_unit"]["class"], "every_start")

    def test_label(self):
        self.assertEqual(self.res["estimate_status"], "scenario_estimate")


if __name__ == "__main__":
    unittest.main()
