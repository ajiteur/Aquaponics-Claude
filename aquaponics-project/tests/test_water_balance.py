import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import evaporative_cooling as evc  # noqa: E402
import reference_et as ret  # noqa: E402
import water_balance as wb  # noqa: E402

CATALOG = json.loads((PROJECT_ROOT / "data/catalog/components_v0.json").read_text(encoding="utf-8"))["design_rules"]
SPECIES = json.loads((PROJECT_ROOT / "data/catalog/species_sizing_v0.json").read_text(encoding="utf-8"))["plants"]


def rng(spec):
    return spec["low"], spec["high"]


BASE = dict(plant_kg_yr=2400.0, fish_kg_yr=1700.0, feed_kg_day=8.0, system_water_m3=45.0, fish_side_water_m3=15.0,
            et_l_per_kg_fresh=27.6, evaporation_fraction_per_day=0.0018, sludge_l_per_kg_feed=40.0)


class WaterBalanceTests(unittest.TestCase):
    def test_terms_add_up_to_the_total(self):
        out = wb.daily_water_balance(**BASE, flush_fraction=0.1, exchange_fraction_per_day=0.01)
        self.assertAlmostEqual(sum(out["terms_l_per_day"].values()), out["total_l_per_day"], delta=0.3)
        self.assertAlmostEqual(out["total_m3_per_yr"], out["total_l_per_day"] * 365 / 1000, delta=0.1)
        self.assertAlmostEqual(out["l_per_kg_plant"], out["total_l_per_day"] * 365 / 2400, delta=0.1)
        self.assertAlmostEqual(out["l_per_kg_fish"], out["total_l_per_day"] * 365 / 1700, delta=0.1)
        self.assertAlmostEqual(out["l_per_kg_plant_and_fish"], out["total_l_per_day"] * 365 / 4100, delta=0.1)

    def test_missing_input_leaves_total_missing(self):
        out = wb.daily_water_balance(**dict(BASE, et_l_per_kg_fresh=None))
        self.assertIsNone(out["total_l_per_day"])
        self.assertEqual(out["missing_terms"], ["transpiration_l"])

    def test_negative_input_is_rejected(self):
        with self.assertRaises(ValueError):
            wb.daily_water_balance(**dict(BASE, sludge_l_per_kg_feed=-1.0))

    def test_no_fish_needs_no_fish_side_rates(self):
        out = wb.daily_water_balance(**dict(BASE, fish_kg_yr=0.0, feed_kg_day=0.0, fish_side_water_m3=0.0,
                                            evaporation_fraction_per_day=None, sludge_l_per_kg_feed=None))
        self.assertEqual(out["terms_l_per_day"]["evaporation_l"], 0.0)
        self.assertEqual(out["terms_l_per_day"]["sludge_l"], 0.0)
        self.assertIsNone(out["l_per_kg_fish"])
        self.assertIsNotNone(out["total_l_per_day"])

    def test_uvi_like_unit_lands_near_its_measured_make_up(self):
        """UVI: 214 m2 basil, 60-100 g feed/m2/day, 110 m3, make-up 1-1.5 %/day (WAT_0005, NITR UVI truth)."""
        basil = next(p for p in SPECIES if p["species_key"] == "basil")["sizing"]
        fish_side = 4 * 7.8 + 2 * 3.8 + 4 * 0.7 + 0.7 + 0.6  # tanks, clarifiers, filter tanks, degasser, sump
        for feed_g in (60.0, 100.0):
            for case in (0, 1):
                out = wb.daily_water_balance(
                    plant_kg_yr=214 * rng(basil["yield_kg_per_m2_yr"])[case], fish_kg_yr=None,
                    feed_kg_day=214 * feed_g / 1000.0, system_water_m3=110.0, fish_side_water_m3=fish_side,
                    et_l_per_kg_fresh=rng(basil["evapotranspiration_l_per_kg_fresh"])[case],
                    evaporation_fraction_per_day=rng(CATALOG["fish_side_evaporation_fraction_per_day"])[case],
                    sludge_l_per_kg_feed=rng(CATALOG["sludge_water_l_per_kg_feed"])[case])
                # Within the 0.5-2 % band of the sources; tropical evaporation is not in the model yet.
                self.assertGreater(out["fraction_of_system_volume_per_day"], 0.005)
                self.assertLess(out["fraction_of_system_volume_per_day"], 0.02)


CLIMATE = {r["model_id"]: r for r in json.loads(
    (PROJECT_ROOT / "data/knowledge/models/greenhouse_heat_models.json").read_text(encoding="utf-8"))["records"]
    if r.get("kind") == "climate_normals"}


class ReferenceEtTests(unittest.TestCase):
    def test_fao_56_example_8_extraterrestrial_radiation(self):
        """FAO-56 Example 8: 20 degrees S on 3 September (J = 246), Ra = 32.2 MJ m-2 day-1."""
        self.assertAlmostEqual(ret.extraterrestrial_radiation(-20.0, 246), 32.2, delta=0.1)

    def test_bad_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            ret.extraterrestrial_radiation(95.0, 100)
        with self.assertRaises(ValueError):
            ret.hargreaves_et0(20.0, 10.0, 30.0)
        with self.assertRaises(ValueError):
            ret.monthly_et0(52.0, [1.0] * 11, [5.0] * 12)
        with self.assertRaises(ValueError):
            ret.crop_et_monthly([1.0] * 12, -0.1, 1.0)

    def test_warm_site_transpires_more_than_cool_site(self):
        def annual(model_id):
            c = CLIMATE[model_id]
            return ret.annual_mean(ret.monthly_et0(c["latitude_deg"], c["monthly"]["t_min_c"], c["monthly"]["t_max_c"]))
        self.assertGreater(annual("climate_normals_bengaluru_1991_2020"), annual("climate_normals_de_bilt_1991_2020"))

    def test_lettuce_climate_transpiration_is_near_the_measured_per_kg_range(self):
        """Cross-check: measured lettuce 10-21 L/kg (WAT_0008, WAT_0011); allow 5-40 for climate and yield spread."""
        lettuce = next(p for p in SPECIES if p["species_key"] == "lettuce")["sizing"]
        yld = sum(rng(lettuce["yield_kg_per_m2_yr"])) / 2
        frac = sum(rng(CATALOG["greenhouse_et0_fraction_of_outdoor"])) / 2
        for model_id, c in CLIMATE.items():
            et0 = ret.monthly_et0(c["latitude_deg"], c["monthly"]["t_min_c"], c["monthly"]["t_max_c"])
            l_per_m2_yr = ret.annual_mean(ret.crop_et_monthly(et0, frac, lettuce["crop_coefficient_kc"]["low"])) * 365
            self.assertTrue(5.0 < l_per_m2_yr / yld < 40.0, model_id)


class EvaporativeCoolingTests(unittest.TestCase):
    AIRFLOW = CATALOG["fan_pad_airflow_m3_per_s_per_m2_floor"]["high"]
    EFF = CATALOG["fan_pad_pad_efficiency"]["high"]

    def test_tucson_summer_lands_in_the_measured_pad_water_range(self):
        """Sabeh 2006 (WAT_0023): 0.145-0.387 g m-2 s-1 = 0.52-1.39 L/m2/h at 38.5 C, 15 % RH (Tucson, 728 m)."""
        out = evc.pad_water_l_per_m2_h(38.5, 15.0, 728.0, self.AIRFLOW, self.EFF)
        self.assertTrue(0.52 < out["l_per_m2_h"] < 1.39, out)
        self.assertLess(out["air_out_c"], 25.0)

    def test_humid_air_gives_less_water_and_less_cooling(self):
        dry = evc.pad_water_l_per_m2_h(33.0, 35.0, 920.0, self.AIRFLOW, self.EFF)
        wet = evc.pad_water_l_per_m2_h(33.0, 80.0, 920.0, self.AIRFLOW, self.EFF)
        self.assertGreater(dry["l_per_m2_h"], wet["l_per_m2_h"])
        self.assertLess(dry["air_out_c"], wet["air_out_c"])

    def test_bad_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            evc.pad_water_l_per_m2_h(30.0, 0.0, 0.0, self.AIRFLOW, self.EFF)
        with self.assertRaises(ValueError):
            evc.pad_water_l_per_m2_h(30.0, 50.0, 0.0, self.AIRFLOW, 1.5)
        with self.assertRaises(ValueError):
            evc.monthly_pad_water([30.0] * 11, [50.0] * 12, 0.0, self.AIRFLOW, self.EFF)

    def test_cooling_water_is_a_term_of_the_balance(self):
        out = wb.daily_water_balance(**BASE, cooling_l_per_day=500.0)
        self.assertEqual(out["terms_l_per_day"]["cooling_l"], 500.0)
        self.assertAlmostEqual(sum(out["terms_l_per_day"].values()), out["total_l_per_day"], delta=0.3)
        self.assertIsNone(wb.daily_water_balance(**BASE, cooling_l_per_day=None)["total_l_per_day"])


class ConfiguratorWaterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import decoupled_loop_check as dl
        spec = json.loads((PROJECT_ROOT / "runs/decoupled_basil_karnataka.json").read_text(encoding="utf-8"))
        spec = spec.get("decoupled_loop_check", spec)
        cls.units = {u: dl.cs.build_result(b, run_simulation=False)["cases"]["mid"]["sizing"]
                     for u, b in dl.builds(dl.lv.load_base(spec), spec).items()}

    def test_every_unit_type_has_a_balance_that_adds_up(self):
        for unit, s in self.units.items():
            w = s["water_balance"]
            self.assertIsNotNone(w["total_l_per_day"], unit)
            self.assertAlmostEqual(sum(w["terms_l_per_day"].values()), w["total_l_per_day"], delta=0.3, msg=unit)
            self.assertAlmostEqual(s["makeup_water_m3_yr"], w["total_m3_per_yr"], delta=0.01, msg=unit)

    def test_site_climate_drives_transpiration_when_the_build_has_one(self):
        for unit, s in self.units.items():
            w = s["water_balance"]
            self.assertEqual(w["transpiration_basis"], "site_climate", unit)
            area_l = s["grow_area_m2"] * w["crop_et_climate"]["annual_mean_l_per_m2_day"]
            self.assertAlmostEqual(w["terms_l_per_day"]["transpiration_l"], area_l, delta=0.2, msg=unit)

    def test_flush_only_where_plants_get_a_hydroponic_solution(self):
        self.assertEqual(self.units["coupled"]["water_balance"]["terms_l_per_day"]["flush_l"], 0.0)
        self.assertGreater(self.units["decoupled"]["water_balance"]["terms_l_per_day"]["flush_l"], 0.0)
        no_fish = self.units["no_fish"]["water_balance"]["terms_l_per_day"]
        self.assertGreater(no_fish["flush_l"], 0.0)
        self.assertEqual(no_fish["sludge_l"], 0.0)
        self.assertEqual(no_fish["evaporation_l"], 0.0)


class SnapshotWaterTests(unittest.TestCase):
    def test_decoupled_ph_swing_scenario_shows_water_use(self):
        """All optional daily models on (pH buffer, pH swing, decoupled plant loop): Lessons for Agents."""
        import farm_day_snapshot as fds
        snap = fds.run_snapshots(PROJECT_ROOT / "data/simulation/scenarios/basil_raft_decoupled_ph_swing.json", 2)[-1]
        water = snap["layers"]["water"]
        terms = [water[name]["value"] for name, term in fds.WATER_USE_READINGS if term]
        self.assertEqual(water["water_makeup_l"]["status"], "modelled")
        self.assertAlmostEqual(sum(terms), water["water_makeup_l"]["value"], delta=0.3)
        self.assertGreater(water["water_flush_l"]["value"], 0.0)


if __name__ == "__main__":
    unittest.main()
