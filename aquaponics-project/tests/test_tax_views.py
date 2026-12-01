"""Tests for the VAT/GST tax tag and tax views in scripts/configure_system.py.

Numbers below are test-only, not evidence.
"""

import json
import tempfile
import unittest
from pathlib import Path

from test_configure_system import BUILD, cs, fixture_files


def tagged_files(tmp: Path, tank_tax=None, feed_tax=None, power_tax=None):
    c, s, l = fixture_files(tmp)
    comp = json.loads(c.read_text(encoding="utf-8"))
    for item in comp["components"]:
        if item["component_id"] == "tank_a" and tank_tax is not None:
            item["capex_per_unit"]["tax"] = tank_tax
    if feed_tax is not None:
        comp["running_inputs"][0]["currency_code"] = "EUR"
        comp["running_inputs"][0]["tax"] = feed_tax
    c.write_text(json.dumps(comp), encoding="utf-8")
    if power_tax is not None:
        loc = json.loads(l.read_text(encoding="utf-8"))
        loc["locations"]["here"]["electricity_per_kwh"]["tax"] = power_tax
        l.write_text(json.dumps(loc), encoding="utf-8")
    return c, s, l


class ApplyTaxTests(unittest.TestCase):
    RNG = {"low": 121.0, "high": 242.0}

    def test_as_listed_changes_nothing(self):
        self.assertEqual(cs.apply_tax(self.RNG, {"vat_included": True, "vat_rate": 0.21}, {}, "x", set()), self.RNG)

    def test_excl_removes_included_vat(self):
        out = cs.apply_tax(self.RNG, {"vat_included": True, "vat_rate": 0.21}, {"tax_view": "excl_vat"}, "x", set())
        self.assertAlmostEqual(out["low"], 100.0)
        self.assertAlmostEqual(out["high"], 200.0)

    def test_incl_adds_vat_to_net_price(self):
        out = cs.apply_tax({"low": 100.0, "high": 100.0}, {"vat_included": False, "vat_rate": 0.09},
                           {"tax_view": "incl_vat"}, "x", set())
        self.assertAlmostEqual(out["low"], 109.0)

    def test_unknown_basis_or_rate_is_a_gap_not_a_guess(self):
        gaps = set()
        out = cs.apply_tax(self.RNG, None, {"tax_view": "excl_vat"}, "thing", gaps)
        self.assertEqual(out, self.RNG)
        out = cs.apply_tax(self.RNG, {"vat_included": True, "vat_rate": None}, {"tax_view": "excl_vat"}, "other", gaps)
        self.assertEqual(out, self.RNG)
        self.assertEqual(len(gaps), 2)
        self.assertTrue(all(g.startswith("tax: ") for g in gaps))

    def test_no_vat_items_are_never_moved(self):
        gaps = set()
        out = cs.apply_tax(self.RNG, {"vat_applicable": False}, {"tax_view": "incl_vat"}, "wage", gaps)
        self.assertEqual(out, self.RNG)
        self.assertFalse(gaps)


class TaxViewTests(unittest.TestCase):
    def run_build(self, build=None, **tags):
        with tempfile.TemporaryDirectory() as tmp:
            c, s, l = tagged_files(Path(tmp), **tags)
            return cs.build_result(json.loads(json.dumps(build or BUILD)), c, s, l, run_simulation=False)

    def test_untagged_build_reports_both_views_and_gaps(self):
        res = self.run_build()
        self.assertEqual(res["tax_view"], "as_listed")
        tv = res["tax_views"]
        self.assertEqual(tv["excl_vat"]["cost_per_kg_plant"]["mid"], res["cases"]["mid"]["cost_per_kg_plant"])
        self.assertTrue(tv["excl_vat"]["prices_used_as_listed"])
        # Main cases never carry tax gaps when prices are used as listed.
        self.assertFalse([g for g in res["gaps"] if g.startswith("tax: ")])

    def test_tagged_prices_move_cost_per_kg(self):
        vat = {"vat_included": True, "vat_rate": 0.25}
        res = self.run_build(tank_tax=vat, feed_tax=vat, power_tax=vat)
        tv = res["tax_views"]
        listed = res["cases"]["mid"]["annual_cost_counted"]
        self.assertEqual(tv["incl_vat"]["annual_cost_counted"]["mid"], listed)
        self.assertLess(tv["excl_vat"]["annual_cost_counted"]["mid"], listed)
        # Feed 547.5 / 1.25 = 438 (saves 109.5); tank build 20/yr -> 16; pump power 87.6 -> 70.08.
        self.assertAlmostEqual(listed - tv["excl_vat"]["annual_cost_counted"]["mid"], 109.5 + 4.0 + 17.52, places=1)
        self.assertNotIn("tax: VAT basis not recorded for fish_feed_price_per_kg (here), used as listed",
                         tv["excl_vat"]["prices_used_as_listed"])

    def test_build_tax_view_sets_the_main_cases(self):
        build = dict(BUILD, tax_view="excl_vat")
        vat = {"vat_included": True, "vat_rate": 0.25}
        res = self.run_build(build, feed_tax=vat)
        self.assertEqual(res["cases"]["mid"]["annual_cost_counted"], res["tax_views"]["excl_vat"]["annual_cost_counted"]["mid"])

    def test_bad_tax_view_raises(self):
        with self.assertRaises(cs.ConfigError):
            self.run_build(dict(BUILD, tax_view="no_tax"))

    def test_catalog_tax_tags_are_well_formed(self):
        root = Path(__file__).resolve().parent.parent
        cat = json.loads((root / "data" / "catalog" / "components_v0.json").read_text(encoding="utf-8"))
        tags = [c["capex_per_unit"]["tax"] for c in cat["components"] if isinstance(c.get("capex_per_unit"), dict)
                and "tax" in c["capex_per_unit"]]
        tags += [r["tax"] for r in cat["running_inputs"] if "tax" in r]
        self.assertGreater(len(tags), 40)
        for t in tags:
            self.assertIn(t["vat_included"], (True, False, None))
            self.assertTrue(t["vat_rate"] is None or 0 <= t["vat_rate"] < 1)
            if t["vat_rate"] is not None:
                self.assertIsNotNone(t["vat_rate_basis"])
        for r in cat["running_inputs"]:
            if r.get("currency_code"):
                self.assertIn("tax", r, r["input_id"])


if __name__ == "__main__":
    unittest.main()
