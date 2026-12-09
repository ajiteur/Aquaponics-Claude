"""Species legal status register and filter (Approval Batch 056)."""
from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from datetime import date
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import species_legal as sl  # noqa: E402

FACTS = PROJECT_ROOT / "data" / "knowledge" / "atomic_facts" / "species_legal_facts.json"


def load_script(name: str):
    spec = importlib.util.spec_from_file_location(name, PROJECT_ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault(name, mod)
    spec.loader.exec_module(mod)
    return mod


class RegisterTest(unittest.TestCase):
    def setUp(self):
        self.reg = sl.load_register()

    def test_rows_are_complete(self):
        vocab = {k for k in self.reg["status_vocabulary"] if not k.startswith("_")}
        truths = {f["fact_id"] for f in json.loads(FACTS.read_text(encoding="utf-8"))["facts"]}
        sources = set(self.reg["sources"])
        for row in self.reg["entries"]:
            name = f"{row['species']}@{row['jurisdiction']}"
            self.assertIn(row["status"], vocab, name)
            self.assertIn(row["jurisdiction"], self.reg["jurisdictions"], name)
            self.assertIn(row["activity"], self.reg["activities"], name)
            for key in ("rule", "legal_basis", "source_tier", "source_gate", "source_gate_reason", "confidence",
                        "confidence_reason", "corroboration", "checked_date", "recheck_by"):
                self.assertTrue(row.get(key), f"{name}: {key}")
            self.assertLess(date.fromisoformat(row["checked_date"]), date.fromisoformat(row["recheck_by"]), name)
            self.assertTrue(set(row["source_ids"]) <= sources, name)
            self.assertTrue(row["truth_ids"] and set(row["truth_ids"]) <= truths, name)
            if row["species"] == "*":
                self.assertIn(row.get("kind"), ("fish", "plant"), name)
            else:
                self.assertIsNotNone(sl.species_kind(row["species"], self.reg), name)

    def test_truths_are_candidates(self):
        for f in json.loads(FACTS.read_text(encoding="utf-8"))["facts"]:
            # Approval Batches 056 and 058 (Ajit, 2026-12-09) accepted five; the rest stay candidates.
            accepted = {"LEG_0001", "LEG_0004", "LEG_0008", "LEG_0012", "LEG_0016"}
            self.assertEqual(f["status"], "accepted" if f["fact_id"] in accepted else "provisional", f["fact_id"])
            self.assertIn(f["approval_batch"], ("batch_056", "batch_058"), f["fact_id"])


class StatusTest(unittest.TestCase):
    def test_catfish_banned_in_every_indian_state(self):
        for region in ("india", "karnataka", "tamil_nadu", "andhra_pradesh", "telangana"):
            r = sl.legal_status("african_catfish", region)
            self.assertEqual(r["status"], "banned", region)
            self.assertIn("LEG_0001", r["rules"][0]["truth_ids"])

    def test_many_species_shortlist_rows(self):
        """Batch 058: trout is Annex IV (allowed in the EU), the other new fish are alien (closed unit); the Dutch
        fish-farm permit is the strictest level for every fish in the Netherlands. None of the new fish is banned in
        India; the new crops are not on the EU invasive species list."""
        self.assertEqual(sl.legal_status("rainbow_trout", "hungary")["status"], "allowed")
        for fish in ("pangasius", "barramundi", "rohu"):
            self.assertEqual(sl.legal_status(fish, "hungary")["status"], "conditions", fish)
            self.assertEqual(sl.legal_status(fish, "netherlands")["status"], "permit_needed", fish)
        for fish in ("rainbow_trout", "pangasius", "rohu", "barramundi"):
            self.assertEqual(sl.legal_status(fish, "karnataka")["filter"], "keep", fish)
        for crop in ("tomato", "kale", "watercress", "water_spinach"):
            self.assertEqual(sl.legal_status(crop, "netherlands")["status"], "allowed", crop)
        self.assertEqual(sl.legal_status("water_spinach", "india")["status"], "allowed")
        self.assertEqual(sl.legal_status("kale", "india")["status"], "unknown")

    def test_state_chain_inherits_and_reports_unchecked_level(self):
        r = sl.legal_status("tilapia", "karnataka")
        self.assertEqual(r["chain"], ["IN-KA", "IN"])
        self.assertEqual(r["status"], "conditions")
        self.assertEqual(r["not_checked"], ["IN-KA"])

    def test_strictest_level_wins(self):
        # EU: catfish allowed (Annex IV); NL: every fish farm needs a permit -> permit_needed.
        self.assertEqual(sl.legal_status("african_catfish", "netherlands")["status"], "permit_needed")
        self.assertEqual(sl.legal_status("african_catfish", "hungary")["status"], "allowed")

    def test_unchecked_is_unknown_not_allowed(self):
        r = sl.legal_status("basil", "india")
        self.assertEqual(r["status"], "unknown")
        self.assertEqual(r["filter"], "flag")

    def test_wildcard_plant_row_applies_only_to_listed_species(self):
        self.assertEqual(sl.legal_status("basil", "netherlands")["status"], "allowed")
        reg = sl.load_register()
        reg["species"]["test_weed"] = {"scientific_name": "Testus", "kind": "plant"}
        self.assertEqual(sl.legal_status("test_weed", "netherlands", register=reg)["status"], "unknown")

    def test_unmapped_region_is_unknown_and_flagged(self):
        r = sl.legal_status("tilapia", "atlantis")
        self.assertEqual((r["status"], r["filter"], r["not_checked"]), ("unknown", "flag", ["atlantis"]))

    def test_seed_import_is_a_separate_activity(self):
        self.assertEqual(sl.legal_status("lettuce", "india", activity="import_seed")["status"], "conditions")
        self.assertEqual(sl.legal_status("lettuce", "india")["status"], "unknown")


class FilterTest(unittest.TestCase):
    def test_split_pairs_drops_banned_fish(self):
        pairs = [("basil", "b.json", "tilapia"), ("basil", "b.json", "african_catfish")]
        kept, excluded = sl.split_pairs(pairs, "karnataka")
        self.assertEqual([p[2] for p in kept], ["tilapia"])
        self.assertEqual(kept[0][3]["fish"]["status"], "conditions")
        self.assertEqual(excluded[0]["fish"], "african_catfish")
        self.assertIn("LEG_0001", excluded[0]["truth_ids"])
        kept, excluded = sl.split_pairs(pairs, "netherlands")
        self.assertEqual(len(kept), 2)
        self.assertEqual(excluded, [])

    def test_break_even_view_drops_banned_pair_before_building(self):
        bev = load_script("break_even_view")
        spec = {"unit_types": ["coupled"], "markets": {"karnataka": {
            "builds": {"basil": "runs/configure_basil_dwc_karnataka.json"},
            "fish_options": ["african_catfish"], "prices": {}}}}
        res = bev.run_view(spec)
        m = res["markets"][0]
        self.assertEqual(m["crops"], [])
        self.assertEqual(m["excluded_by_law"][0]["fish"], "african_catfish")
        self.assertTrue(any("NOT RANKED" in line for line in bev.summary_lines(res)))

    def test_configurator_reports_legal_status(self):
        cfg = load_script("configure_system")
        build = json.loads((PROJECT_ROOT / "runs" / "configure_basil_dwc_karnataka.json").read_text(encoding="utf-8"))
        build = build["configurator"]["build"]
        out = cfg.species_legal(build)
        self.assertEqual(out["fish"]["status"], "conditions")
        self.assertEqual(out["plant"]["species"], build["plant"])


if __name__ == "__main__":
    unittest.main()
