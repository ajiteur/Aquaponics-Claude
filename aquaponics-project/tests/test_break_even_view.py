import importlib.util
import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

_spec = importlib.util.spec_from_file_location("break_even_view", PROJECT_ROOT / "scripts" / "break_even_view.py")
bev = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bev)

import export_dashboard_data as edd  # noqa: E402

RUN_FILE = PROJECT_ROOT / "runs" / "break_even_view.json"


def price_item(**extra):
    item = {"value": {"low": 10.0, "high": 20.0}, "approval_status": "approved", "confidence": "low"}
    item.update(extra)
    return item


class PriceTests(unittest.TestCase):
    def resolve(self, item, tax_rules=None):
        locations = {"here": {"x_price_per_kg": item}}
        return bev.resolve_price({"ref": "locations.here.x_price_per_kg"}, "r", {}, locations, tax_rules or {}, "here")

    def test_gap_stays_a_gap(self):
        self.assertEqual(bev.resolve_price({"gap": "no price"}, "r", {}, {}, {}, "here"), {"gap": "no price"})

    def test_unapproved_price_is_a_gap(self):
        p = self.resolve(price_item(approval_status="pending_ajit_approval"))
        self.assertIn("gap", p)
        self.assertNotIn("low", p)

    def test_missing_ref_is_a_gap(self):
        p = bev.resolve_price({"ref": "locations.here.nothing"}, "r", {}, {}, {}, "here")
        self.assertIn("gap", p)

    def test_bad_ref_is_an_error(self):
        with self.assertRaises(bev.ConfigError):
            bev.resolve_price({"ref": "somewhere.else"}, "r", {}, {}, {}, "here")

    def test_vat_basis_not_recorded_moves_nothing(self):
        p = self.resolve(price_item())
        self.assertEqual((p["low"], p["high"]), (10.0, 20.0))
        self.assertIsNone(p["incl_vat"])
        self.assertEqual(p["vat_basis"], "not recorded")

    def test_vat_moved_only_when_basis_and_rate_are_known(self):
        p = self.resolve(price_item(tax={"vat_included": False}), {"here": {"reduced_rate": 0.1}})
        self.assertEqual(p["incl_vat"], {"low": 11.0, "high": 22.0})
        self.assertEqual(p["excl_vat"], {"low": 10.0, "high": 20.0})

    def test_catalog_ref_matches_region(self):
        catalog = {"running_inputs": [dict(price_item(), input_id="fish_sale_price_per_kg", region="a"),
                                      dict(price_item(value={"low": 1, "high": 2}), input_id="fish_sale_price_per_kg",
                                           region="b")]}
        p = bev.resolve_price({"ref": "catalog.running_inputs.fish_sale_price_per_kg", "region": "b"}, "a",
                              catalog, {}, {}, "here")
        self.assertEqual((p["low"], p["high"]), (1.0, 2.0))


class ChannelTests(unittest.TestCase):
    CATALOG = {"running_inputs": [
        dict(price_item(value={"low": 1, "high": 2}), input_id="fish_sale_price_per_kg", region="a", channel="bulk",
             scenario_case="base"),
        dict(price_item(value={"low": 5, "high": 6}), input_id="fish_sale_price_per_kg", region="a", channel="live",
             scenario_case="upside"),
    ]}

    def resolve(self, spec):
        return bev.resolve_price({"ref": "catalog.running_inputs.fish_sale_price_per_kg", **spec}, "a",
                                 self.CATALOG, {}, {}, "here")

    def test_channel_picks_its_price(self):
        self.assertEqual((self.resolve({"channel": "live"})["low"]), 5.0)
        self.assertEqual((self.resolve({"channel": "bulk"})["channel"]), "bulk")

    def test_two_channels_without_a_choice_is_an_error(self):
        with self.assertRaises(bev.ConfigError):
            self.resolve({})

    def test_unknown_channel_is_a_gap(self):
        self.assertIn("gap", self.resolve({"channel": "retail"}))

    def test_upside_spec_keeps_the_ref(self):
        up = bev.upside_spec({"ref": "x", "region": "a", "channel": "bulk", "upside": {"channel": "live"}})
        self.assertEqual(up, {"ref": "x", "region": "a", "channel": "live"})
        self.assertIsNone(bev.upside_spec({"ref": "x"}))

    def test_configurator_default_is_the_base_case(self):
        for order in (self.CATALOG["running_inputs"], list(reversed(self.CATALOG["running_inputs"]))):
            cat = bev.cs.Catalog({"running_inputs": order}, {}, {})
            self.assertEqual(cat.running[("fish_sale_price_per_kg", "a")]["channel"], "bulk")


class PerHeadTests(unittest.TestCase):
    def test_price_per_head_becomes_per_kg_with_the_builds_heads(self):
        case = {"sizing": {"plants_started_per_yr": 1000, "plant_kg_yr": 200}}
        self.assertEqual(bev.per_kg({"low": 1.0, "high": 2.0, "per": "head"}, case), {"low": 5.0, "high": 10.0})

    def test_price_per_kg_is_unchanged(self):
        p = {"low": 1.0, "high": 2.0, "per": "kg"}
        self.assertIs(bev.per_kg(p, {"sizing": {}}), p)

    def test_per_head_without_a_head_count_is_no_price(self):
        self.assertIsNone(bev.per_kg({"low": 1.0, "high": 2.0, "per": "head"}, {"sizing": {"plant_kg_yr": 200}}))

    def test_unit_per_head_is_read_from_canon(self):
        locations = {"here": {"x": dict(price_item(), unit="EUR/head")}}
        p = bev.resolve_price({"ref": "locations.here.x"}, "r", {}, locations, {}, "here")
        self.assertEqual(p["per"], "head")


class MathTests(unittest.TestCase):
    def test_margin_and_fish_credit(self):
        # cost 1000, 100 kg plant, 50 kg fish: cost/kg 10; fish at 4 -> net 8.
        self.assertEqual(bev.margin(12, 1000, 100, 0, None), 2)
        self.assertEqual(bev.margin(12, 1000, 100, 50, 4), 4)
        self.assertIsNone(bev.margin(None, 1000, 100, 0, None))

    def test_break_even_fish_price(self):
        self.assertEqual(bev.break_even_fish(1000, 100, 50, 6), 8)
        self.assertLessEqual(bev.break_even_fish(1000, 100, 50, 12), 0)
        self.assertIsNone(bev.break_even_fish(1000, 100, 0, 6))

    def test_score(self):
        self.assertEqual(bev.score(1, 5), "breaks_even_in_every_case")
        self.assertEqual(bev.score(-1, 5), "depends_on_price_and_cost_case")
        self.assertEqual(bev.score(-5, -1), "does_not_break_even")
        self.assertEqual(bev.score(-5, -1, fish_missing=True), "needs_fish_price")
        self.assertEqual(bev.score(None, None), "price_gap")


class RunViewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = json.loads(RUN_FILE.read_text(encoding="utf-8"))["break_even_view"]
        cls.res = bev.run_view(spec)

    def test_labelled_scenario_estimate(self):
        self.assertEqual(self.res["estimate_status"], "scenario_estimate")
        self.assertIn("not validated", self.res["label"])
        self.assertIn("transport", self.res["not_included"])

    def test_every_market_crop_and_unit_is_scored(self):
        self.assertEqual({m["market"] for m in self.res["markets"]}, {"karnataka", "netherlands"})
        for m in self.res["markets"]:
            self.assertEqual({c["crop"] for c in m["crops"]}, {"basil", "lettuce", "coriander"})
            # fish_options: every crop runs with every fish (a crop x fish grid), set in the run file only.
            self.assertEqual({(c["crop"], c["fish"]) for c in m["crops"]},
                             {(c, f) for c in ("basil", "lettuce", "coriander") for f in ("tilapia", "common_carp")})
            for c in m["crops"]:
                self.assertEqual([u["unit"] for u in c["units"]], list(bev.UNITS))
                for u in c["units"]:
                    self.assertIn(u["score"], bev.SCORES)
                    self.assertIsNotNone(u["cases"]["mid"]["cost_per_kg_plant"])

    def test_price_gap_gives_no_margin(self):
        for m in self.res["markets"]:
            for c in m["crops"]:
                if "gap" in c["plant_price"]:
                    for u in c["units"]:
                        self.assertEqual(u["score"], "price_gap")
                        self.assertEqual(u["margin_per_kg_plant_worst_mid_best"], [None, None, None])

    def test_fish_counted_only_with_a_fish_price(self):
        for m in self.res["markets"]:
            for c in m["crops"]:
                for u in c["units"]:
                    expected = u["unit"] != "no_fish" and "gap" not in c["fish_price"]
                    self.assertEqual(u["fish_sold_in_score"], expected)

    def test_mid_margin_matches_cost(self):
        m = next(x for x in self.res["markets"] if x["market"] == "netherlands")
        basil = next(c for c in m["crops"] if c["crop"] == "basil")
        no_fish = next(u for u in basil["units"] if u["unit"] == "no_fish")
        p = basil["plant_price"]
        expected = (p["low"] + p["high"]) / 2 - no_fish["cases"]["mid"]["cost_per_kg_plant"]
        self.assertAlmostEqual(no_fish["margin_per_kg_plant_worst_mid_best"][1], expected, places=1)

    def test_karnataka_tilapia_uses_bulk_with_live_upside(self):
        m = next(x for x in self.res["markets"] if x["market"] == "karnataka")
        basil = next(c for c in m["crops"] if c["crop"] == "basil")
        self.assertEqual(basil["fish_price"]["channel"], "farm_gate_bulk")
        self.assertEqual(basil["fish_price_upside"]["channel"], "live_direct")
        coupled = next(u for u in basil["units"] if u["unit"] == "coupled")
        self.assertEqual(coupled["upside"]["fish_channel"], "live_direct")
        # A higher fish price can only raise the margin.
        for base, up in zip(coupled["margin_per_kg_plant_worst_mid_best"],
                            coupled["upside"]["margin_per_kg_plant_worst_mid_best"]):
            self.assertGreater(up, base)
        self.assertIsNone(next(u for u in basil["units"] if u["unit"] == "no_fish")["upside"])

    def test_new_fish_never_takes_another_fishs_fingerling_price(self):
        m = next(x for x in self.res["markets"] if x["market"] == "netherlands")
        carp = next(c for c in m["crops"] if c["crop"] == "basil" and c["fish"] == "common_carp")
        coupled = next(u for u in carp["units"] if u["unit"] == "coupled")
        self.assertIn("Fingerlings: price (common_carp_fingerling_price_each for netherlands)", coupled["gaps_mid"])

    def test_crop_fish_pairs_default_to_the_builds_own_fish(self):
        market = {"builds": {"basil": "runs/configure_basil_dwc_karnataka.json"}}
        self.assertEqual(bev.crop_fish_pairs(market), [("basil", "runs/configure_basil_dwc_karnataka.json", "tilapia")])
        market["fish_options"] = ["common_carp"]
        self.assertEqual(bev.crop_fish_pairs(market)[0][2], "common_carp")

    def test_dashboard_export_carries_the_view(self):
        be = edd.break_even("runs/break_even_view.json")
        self.assertEqual(be["run_file"], "runs/break_even_view.json")
        self.assertEqual(len(be["markets"]), 2)


if __name__ == "__main__":
    unittest.main()
