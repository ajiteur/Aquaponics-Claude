import json
import subprocess
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import export_dashboard_data as edd  # noqa: E402

BASIL = "data/simulation/scenarios/basil_raft_crop_cycle.json"


def has_ref(ref):
    return subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"], cwd=PROJECT_ROOT,
                          capture_output=True).returncode == 0


def snap(**layers):
    return {"day": 5, "layers": layers, "trust_summary": {"counts": {}}}


class DiffTests(unittest.TestCase):
    def test_snapshot_status_change_is_listed(self):
        old = snap(water={"pH": {"status": "placeholder"}, "tan_mg_L": {"status": "modelled"}})
        new = snap(water={"pH": {"status": "modelled", "basis": "carbonate"}, "tan_mg_L": {"status": "modelled"}},
                   fish={"count": {"status": "scenario_input"}})
        d = edd.diff_snapshot(old, new)
        self.assertEqual(d["status_changed"],
                         [{"reading": "water.pH", "from": "placeholder", "to": "modelled", "basis": "carbonate"}])
        self.assertEqual(d["readings_added"], [{"reading": "fish.count", "status": "scenario_input"}])

    def test_missing_old_run_is_reported_not_guessed(self):
        d = edd.diff_snapshot(None, snap())
        self.assertFalse(d["available"])
        self.assertEqual(d["status_changed"], [])

    def test_inventory_diff(self):
        old = {"models": {"a": {"status": "candidate"}}, "modules": {}, "components": {},
               "truths": {"T1": {"status": "provisional", "file": "f"}}}
        new = {"models": {"a": {"status": "accepted"}, "b": {"status": "candidate"}}, "modules": {"src/x.py": {}},
               "components": {}, "truths": {"T1": {"status": "accepted", "file": "f"}}}
        d = edd.diff_inventory(old, new)
        self.assertEqual([m["id"] for m in d["models"]["added"]], ["b"])
        self.assertEqual(d["models"]["status_changed"], [{"id": "a", "from": "candidate", "to": "accepted"}])
        self.assertEqual([m["id"] for m in d["modules"]["added"]], ["src/x.py"])
        self.assertEqual(d["truths"]["status_changed"], [{"id": "T1", "file": "f", "from": "provisional", "to": "accepted"}])

    def test_bad_scenario_spec(self):
        self.assertEqual(edd.parse_scenario("a/b.json:28"), ("a/b.json", 28))
        with self.assertRaises(ValueError):
            edd.parse_scenario("a/b.json")


class BuildDashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dash = edd.build_dashboard("test", None, [(BASIL, 28)])

    def test_basil_day_28_trust_counts(self):
        day28 = self.dash["scenarios"][0]["snapshots"][27]
        self.assertEqual(day28["day"], 28)
        self.assertEqual(day28["trust_summary"]["counts"]["modelled"], 35)  # 17 + 6 water use + 5 fish stage + 7 feeding plan readings

    def test_label_and_no_saleable_mass(self):
        self.assertEqual(self.dash["estimate_status"], "scenario_estimate")
        for s in self.dash["scenarios"][0]["snapshots"]:
            for event in s["events"]:
                self.assertIsNone(event.get("saleable_harvest_mass_kg"))
        json.dumps(self.dash)  # the file must be plain JSON

    def test_inventory_counts(self):
        counts = self.dash["inventory_counts"]
        self.assertGreater(counts["models"], 0)
        self.assertEqual(sum(counts["truths_by_status"].values()), counts["truths"])


@unittest.skipUnless(has_ref("save-point-014") and has_ref("save-point-015"), "save point tags not fetched")
class SavePointChangeTests(unittest.TestCase):
    def test_015_lists_decoupled_loop_and_ph_swing(self):
        d = edd.diff_inventory(edd.build_inventory(*edd.ref_access("save-point-014")),
                               edd.build_inventory(*edd.ref_access("save-point-015")))
        modules = [m["id"] for m in d["modules"]["added"]]
        self.assertIn("scripts/decoupled_loop_check.py", modules)
        self.assertIn("src/ph_swing.py", modules)
        self.assertIn("diel_co2_ph_swing", [m["id"] for m in d["models"]["added"]])


if __name__ == "__main__":
    unittest.main()
