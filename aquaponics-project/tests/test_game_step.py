import copy
import importlib.util
import json
import re
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import farm_day_snapshot as fds  # noqa: E402
import game_step  # noqa: E402
import simulate_day  # noqa: E402

SCENARIO = PROJECT_ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle_ph_swing.json"


def strip_time(state):
    s = copy.deepcopy(state)
    s.pop("updated_at_utc", None)
    return s


class StepDayTests(unittest.TestCase):
    def test_in_memory_step_matches_the_command_line_run(self):
        """step_day in memory gives the same day snapshots as the file-based run (simulate_day main)."""
        days = 6
        via_files = fds.run_snapshots(SCENARIO, days)
        state = json.loads(SCENARIO.read_text(encoding="utf-8"))
        in_memory = []
        for _ in range(days):
            simulate_day.step_day(state)
            in_memory.append(fds.build_snapshot(state))
        self.assertEqual(in_memory, via_files)

    def test_step_day_writes_no_file(self):
        before = set((PROJECT_ROOT / "data" / "simulation" / "day_logs").glob("*"))
        state = json.loads(SCENARIO.read_text(encoding="utf-8"))
        simulate_day.step_day(state)
        self.assertEqual(set((PROJECT_ROOT / "data" / "simulation" / "day_logs").glob("*")), before)
        self.assertEqual(state["time"]["day"], 1)


class GameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = game_step.load_config()

    def play(self, start_id, days, actions_on=None):
        s = game_step.start(start_id, self.config)
        out = []
        for d in range(days):
            out.append(game_step.play_day(s, (actions_on or {}).get(d), self.config))
        return s, out

    def test_every_start_points_at_a_tracked_scenario(self):
        for entry in self.config["starts"]:
            self.assertTrue((PROJECT_ROOT / entry["scenario"]).exists(), entry["scenario"])

    def test_base_dosing_off_makes_ph_drift_show(self):
        _, off = self.play("tilapia_basil_coupled", 35, {0: {"base_dosing": False}})
        self.assertTrue(any("fish_ph_low" in r["new_problems"] for r in off))
        _, on = self.play("tilapia_basil_coupled", 35)
        self.assertFalse(any("fish_ph_low" in r["new_problems"] for r in on))

    def test_feed_action_changes_the_ration(self):
        s, out = self.play("tilapia_basil_coupled", 2, {1: {"feed": 0}})
        self.assertEqual(out[1]["snapshot"]["layers"]["fish"]["daily_feed_kg"]["value"], 0)
        self.assertEqual(out[1]["settings"]["feed"], 0)

    def test_unknown_action_is_refused(self):
        s = game_step.start("tilapia_basil_coupled", self.config)
        with self.assertRaises(ValueError):
            game_step.play_day(s, {"teleport": True}, self.config)

    def test_thresholds_come_from_the_species_profile(self):
        s = game_step.start("tilapia_basil_coupled", self.config)
        rule = next(r for r in self.config["problems"] if r["rule_id"] == "nh3_warning")
        profile = json.loads((PROJECT_ROOT / "data/simulation/species/fish/tilapia.json").read_text(encoding="utf-8"))
        low, high, sources, _ = game_step.thresholds(rule, s)
        self.assertEqual(high, profile["chemistry_response"]["unionized_nh3_warning_mg_L"])
        self.assertTrue(sources)

    def test_every_rule_resolves_a_threshold_for_every_start(self):
        for entry in self.config["starts"]:
            s = game_step.start(entry["start_id"], self.config)
            for rule in self.config["problems"]:
                low, high, _, _ = game_step.thresholds(rule, s)
                needed = {"below": [low], "above": [high], "outside": [low, high]}[rule["compare"]]
                self.assertTrue(all(isinstance(v, (int, float)) for v in needed), (entry["start_id"], rule["rule_id"]))

    def test_harvest_shows_with_no_saleable_mass(self):
        _, out = self.play("tilapia_lettuce_coupled", 27)
        harvests = [r["harvest"] for r in out if r["harvest"]]
        self.assertTrue(harvests)
        self.assertIsNone(harvests[0]["saleable_harvest_mass_kg"])

    def test_countermeasure_truth_ids_exist(self):
        ids = set()
        for f in (PROJECT_ROOT / "data/knowledge/atomic_facts").glob("*.json"):
            ids.update(re.findall(r'"(?:fact_id|id)":\s*"([A-Z]+_\d{4})"', f.read_text(encoding="utf-8")))
        for rule in self.config["problems"]:
            for c in rule["countermeasures"]:
                for ref in re.findall(r"\b[A-Z]+_\d{4}\b", c["basis"]):
                    self.assertIn(ref, ids, (rule["rule_id"], ref))
                for key in (c.get("action") or {}):
                    self.assertIn(key, {a["action_id"] for a in self.config["actions"]})


class PriorityTests(unittest.TestCase):
    def setUp(self):
        self.config = game_step.load_config()

    def problem(self, rule_id, severity, at_risk, *countermeasures):
        return {"rule_id": rule_id, "severity": severity, "at_risk": at_risk, "countermeasures": list(countermeasures)}

    def test_at_risk_then_severity(self):
        out = game_step.prioritise([
            self.problem("crop", "warning", "crop_stress"), self.problem("ph", "warning", "water_chemistry"),
            self.problem("nh3_warn", "warning", "fish_survival"), self.problem("nh3_high", "high", "fish_survival")],
            self.config)
        self.assertEqual([p["rule_id"] for p in out], ["nh3_high", "nh3_warn", "ph", "crop"])
        self.assertEqual([p["priority"] for p in out], [1, 2, 3, 4])

    def test_lower_problem_cannot_undo_a_higher_fix(self):
        nh3 = self.problem("nh3_warning", "warning", "fish_survival", {"text": "half", "action": {"feed": 0.5}})
        short = self.problem("nitrate_short", "info", "crop_stress", {"text": "full", "action": {"feed": 1}},
                             {"text": "more fish", "basis": "x"})
        out = game_step.prioritise([short, nh3], self.config)
        self.assertEqual(out[0]["fix"]["action"], {"feed": 0.5})
        self.assertEqual(out[1]["held_back"], [{"text": "full", "conflicts_with": "nh3_warning"}])
        self.assertEqual(out[1]["fix"]["text"], "more fish")

    def test_every_rule_has_an_at_risk_in_the_order(self):
        for rule in self.config["problems"]:
            self.assertIn(rule["at_risk"], self.config["priority"]["at_risk_order"], rule["rule_id"])

    def test_lethal_low_oxygen_kills_fish_and_shows_the_card(self):
        # Fish deaths (candidate, Batch 043): pump and aerator off at night drop DO to a lethal level.
        s = game_step.start("tilapia_basil_coupled", self.config, site="karnataka")
        self.assertEqual(s["fish_mortality"]["model"], "fish_mortality_v0")
        count = s["fish_batch"]["count"]
        r = game_step.play_day(s, {"aerator_mode": "off_at_night", "pump_mode": "off_at_night"}, self.config)
        fish = r["snapshot"]["layers"]["fish"]
        self.assertIn("fish_deaths_event", r["new_problems"])
        self.assertGreater(fish["deaths_today"]["value"], 0)
        self.assertEqual(fish["count"]["value"], count - fish["deaths_today"]["value"])

    def test_play_day_problems_carry_a_fix(self):
        s = game_step.start("tilapia_lettuce_coupled", self.config)
        out = game_step.play_day(s, None, self.config)
        self.assertTrue(out["problems"])
        for p in out["problems"]:
            self.assertIn("fix", p)
            self.assertIn("priority", p)


class PackTests(unittest.TestCase):
    def test_pack_holds_every_file_the_engine_reads(self):
        import builtins
        import export_game_pack as egp
        pack = egp.build_pack(None)
        read = set()
        real_open = builtins.open

        def spy(f, *a, **k):
            read.add(str(Path(f).resolve()))
            return real_open(f, *a, **k)

        builtins.open = spy
        try:
            for entry in pack["config"]["starts"]:
                s = game_step.start(entry["start_id"])
                for _ in range(3):
                    game_step.play_day(s)
        finally:
            builtins.open = real_open
        root = str(PROJECT_ROOT.resolve())
        needed = {str(Path(p).relative_to(root)).replace("\\", "/") for p in read if p.startswith(root)}
        self.assertFalse(needed - set(pack["files"]), sorted(needed - set(pack["files"])))
        self.assertIn("src/game_step.py", pack["files"])


if __name__ == "__main__":
    unittest.main()
