"""Set-up parts, maintenance spares and GST rule (candidates, Approval Batch 044)."""
import json
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CANDIDATES = PROJECT_ROOT / "data" / "catalog" / "candidates_batch_044_v0.jsonl"
FACTS = PROJECT_ROOT / "data" / "knowledge" / "atomic_facts" / "maintenance_materials_facts.json"
PRICED = ("component", "consumable", "spare_part")


def rows():
    return [json.loads(line) for line in CANDIDATES.read_text(encoding="utf-8").splitlines() if line.strip()]


class CandidateTests(unittest.TestCase):
    def test_priced_rows_carry_reliability_and_tax(self):
        priced = [r for r in rows() if r["kind"] in PRICED]
        self.assertEqual(len(priced), 16)
        for r in priced:
            with self.subTest(item=r["item_id"]):
                for key in ("source_id", "source_gate", "source_gate_reason", "confidence", "confidence_reason", "urls"):
                    self.assertTrue(r.get(key), key)
                self.assertIn(r["source_tier"], ("tier_1", "tier_2", "tier_3"))
                self.assertIn(r["corroboration"]["status"], ("corroborated", "single_source", "conflicting"))
                self.assertIn(r["region"], ("netherlands", "india"))
                self.assertIn("vat_included", r["tax"])
                self.assertLessEqual(r["price_low"], r["price_high"])
                self.assertFalse(r["wired_into_catalog"])

    def test_vat_views_bracket_the_listed_price(self):
        for r in rows():
            if r["kind"] not in PRICED or r["price_ex_vat"] is None:
                continue
            with self.subTest(item=r["item_id"]):
                self.assertLessEqual(r["price_ex_vat"]["low"], r["price_low"])
                self.assertGreaterEqual(r["price_incl_vat"]["high"], r["price_high"])

    def test_unknown_gst_rate_gives_no_views(self):
        cocopeat = next(r for r in rows() if r.get("item_id") == "in_cocopeat_block_low_ec")
        self.assertIsNone(cocopeat["tax"]["vat_rate"])
        self.assertIsNone(cocopeat["price_ex_vat"])

    def test_truths_are_batch_044(self):
        facts = json.loads(FACTS.read_text(encoding="utf-8"))["facts"]
        self.assertEqual([f["fact_id"] for f in facts], [f"MNT_{i:04d}" for i in range(1, 16)])
        for f in facts:
            self.assertEqual(f["approval_batch"], "batch_044")
            self.assertIn("maintenance-materials", f["contributes_to"]["concepts"])


if __name__ == "__main__":
    unittest.main()
