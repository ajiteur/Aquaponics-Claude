"""Validate the daily simulation against published aquaponics systems beyond UVI.

Observations: data/knowledge/validation/published_system_observations.json.
Writes data/simulation/results/published_system_validation.json.

Each case builds a scenario from the UVI crop-cycle scenario plus the published
inputs, runs it, and reports model vs observed with the error for each metric.
Inputs a paper does not report are filled with a labelled assumption. All results
are scenario estimates, not validated.

Usage: python scripts/validate_published_systems.py
"""

from __future__ import annotations

import copy
import json
import sys
import tempfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import fish_growth  # noqa: E402
from simulate_crop_cycle import run_cycle  # noqa: E402

OBS_PATH = PROJECT_ROOT / "data" / "knowledge" / "validation" / "published_system_observations.json"
BASE_SCENARIO = PROJECT_ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle_uvi_feed_ratio.json"
RESULTS_PATH = PROJECT_ROOT / "data" / "simulation" / "results" / "published_system_validation.json"
FAIL_THRESHOLD = 0.25
GRAVEL_VARIANT = "media_bed_gravel_ebb_flow"
GRAVEL_LOADING_PRIMARY = 3.6  # SRAC 453 trickling-filter design criterion, kg feed/m3/day
OPEN_CANOPY_B = 0.394  # Ciriello 2021 exponent, open-canopy sensitivity
# Held-out systems added 2026-12-01 (warm-climate fish, India, basil). See the records.
FISH_RATION_CASES = (
    "hadjeb_2026_biskra_tilapia_lettuce_nft",
    "solanki_2023_rohtak_gift_tilapia_clear_water",
    "hundley_2018_brasilia_tilapia_basil_gravel",
    "espinosa_moya_2018_irapuato_tilapia_herbs",
)
BASIL_LIGHT_CASES = (
    "harika_2023_mumbai_pangasius_basil_nft",
    "fernandez_cabanas_2020_davis_basil_decoupled",
    "howell_askarian_2026_texas_koi_basil",
)


def hold_published_ph(scenario: dict) -> None:
    """Keep pH at the published trial mean for the whole run.

    The daily model's pH drift (0.01 per mg/L TAN nitrified) has no alkalinity buffer,
    so a system the paper reports at a steady mean pH would otherwise drift down and
    change the plant score part-way through the run (UQ-018).
    """
    scenario["nitrogen_model"]["pH_drift_per_mg_l_tan_removed"] = 0.0


# pH-free runs (UQ-018): the carbonate alkalinity buffer with pH not held. Start and
# source-water alkalinity are not reported by Knaus or Savidov, so each run is an
# assumption band, reported but not scored.
PH_FREE_ALKALINITY_BAND = {
    "soft_50": 50.0,     # near the Dutch legal minimum (60 mg/L HCO3- = 49 as CaCO3)
    "tap_140": 140.0,    # Dutch tap water, Waternet/Dunea 131 to 156 as CaCO3
    "hard_250": 250.0,   # South Indian borewell range 150 to 400+
}
PH_FREE_RETURNS = {
    "nitrification_only": {},
    "all_returns_upper": {"nh3_excretion_credit_g_CaCO3_per_g_N": 3.57,
                          "denitrified_share_of_residual_n_loss": 1.0,
                          "plant_uptake_return_eq_per_mol_N": 1.0},
}
UVI_RAINWATER_EXCHANGE = 0.024  # ISTA6: 2.61 m3/day of rainwater on 111.2 m3
UVI_RAINWATER_ALKALINITY = 0.0  # rainwater; assumption (no cited value)
UVI_BASE_G_PER_KG_FEED = {"min": 11.2, "max": 12.5}  # derived from Rakocy et al. ISTA6 doses


def free_ph(scenario: dict, start_alk: float, source_alk: float, returns: dict | None = None,
            exchange: float | None = None, target_ph: float | None = None) -> None:
    """Turn on the carbonate alkalinity buffer and let pH move (no hold)."""
    scenario["water_chemistry"] = {
        "model": "carbonate_alkalinity_buffer",
        "source_water_alkalinity_mg_L_as_CaCO3": source_alk,
        "water_exchange_fraction_per_day": exchange,
        **(returns or {}),
    }
    scenario["water_state"]["alkalinity_mg_L_as_CaCO3"] = start_alk
    scenario["water_state"].pop("dissolved_co2_mg_L", None)
    policy = scenario["operations_policy"]
    policy["pH_control_enabled"] = target_ph is not None
    policy["base_dosing_enabled"] = target_ph is not None
    if target_ph is not None:
        scenario["water_chemistry"]["target_pH"] = target_ph


def ph_trace(daily: list[dict]) -> dict:
    ph = [d["pH"] for d in daily]
    return {"start": ph[0], "day_25": ph[min(24, len(ph) - 1)], "end": ph[-1], "mean": round(sum(ph) / len(ph), 3)}


def ph_free_block(s: dict, days: int, per_plant, observed: float | None, observed_label: str) -> dict:
    """Run the scenario with pH free across the alkalinity and return-term bands."""
    runs = {}
    for alk_label, alk in PH_FREE_ALKALINITY_BAND.items():
        for ret_label, ret in PH_FREE_RETURNS.items():
            t = copy.deepcopy(s)
            free_ph(t, alk, alk, ret)
            r = run_scenario(t, days)
            value = per_plant(r)
            runs[f"{alk_label}__{ret_label}"] = {
                "pH": ph_trace(r["daily"]),
                "alkalinity_end_mg_L_as_CaCO3": r["final_state"]["water_state"]["alkalinity_mg_L_as_CaCO3"],
                observed_label: round(value, 3),
                "error_vs_observed": None if not observed else round(value / observed - 1, 3),
            }
    return {
        "status": "reported, not scored",
        "reason": "start and source-water alkalinity and the return terms are not reported, so each run is an assumption band (UQ-018)",
        "assumptions": [
            "Start alkalinity equals source-water alkalinity; dissolved CO2 held at the level implied by the published pH and that alkalinity.",
            "No base dosing (none reported).",
            "Exchange as in the scored run (nitrate_sinks: 1.5 percent a day).",
            "nitrification_only: 7.05 g CaCO3 per g N nitrified, no returns. all_returns_upper: plus NH3 excretion credit 3.57, all residual N loss denitrified, 1 eq per mol NO3-N taken up (upper bounds).",
        ],
        "runs": runs,
    }


def uvi_base_check(base: dict) -> dict:
    """Base the buffer model needs to hold UVI's pH, against UVI's recorded base use."""
    days = 28
    out = {}
    for ret_label, ret in PH_FREE_RETURNS.items():
        for alk in (88.6, 113.2):
            t = copy.deepcopy(base)
            t["scenario_id"] = f"validation_uvi_base_use_{ret_label}_{int(alk)}"
            t["water_state"]["pH"] = 7.25
            free_ph(t, alk, UVI_RAINWATER_ALKALINITY, ret, exchange=UVI_RAINWATER_EXCHANGE, target_ph=7.25)
            r = run_scenario(t, days)
            dosed = sum(sum((d.get("base_dose_g_total") or {}).values()) for d in r["daily"])
            feed = sum(d["daily_feed_kg"] or 0.0 for d in r["daily"])
            out[f"{ret_label}__start_alk_{alk}"] = {
                "base_g_per_kg_feed": round(dosed / feed, 1) if feed else None,
                "pH_end": r["daily"][-1]["pH"],
                "alkalinity_end_mg_L_as_CaCO3": r["final_state"]["water_state"]["alkalinity_mg_L_as_CaCO3"],
            }
    return {
        "check": "base needed to hold pH 7.25 (UVI range 7.0 to 7.5) with 2.4 percent a day rainwater exchange",
        "status": "reported, not scored",
        "observed_base_g_per_kg_feed": UVI_BASE_G_PER_KG_FEED,
        "observed_basis": "40.65 kg Ca(OH)2 + 38.85 kg KOH a year (projected), Rakocy et al. ISTA6; per kg feed is our arithmetic",
        "assumptions": [
            "Rainwater make-up alkalinity 0 mg/L (no cited value).",
            "Base mix 50/50 KOH and Ca(OH)2 by alkalinity; 28-day run of the UVI feed-ratio basil scenario.",
            "The whole 2.4 percent a day counts as exchange; part of UVI's make-up only replaces evapotranspiration, so this overstates the dilution loss.",
        ],
        "runs": out,
    }


def metric(name: str, model: float, observed: float, note: str | None = None) -> dict:
    error = model / observed - 1.0 if observed else None
    return {
        "metric": name,
        "model": round(model, 3),
        "observed": observed,
        "error_fraction": None if error is None else round(error, 3),
        "within_25_percent": None if error is None else abs(error) <= FAIL_THRESHOLD,
        "scored": True,
        "note": note,
    }


def unscored(m: dict, reason: str) -> dict:
    """Keep a metric in the report but out of the pass/fail count, with the reason."""
    m["scored"] = False
    m["excluded_reason"] = reason
    return m


def metric_range(name: str, model: float, low: float, high: float, note: str | None = None) -> dict:
    if model < low:
        error = model / low - 1.0
    elif model > high:
        error = model / high - 1.0
    else:
        error = 0.0
    return {
        "metric": name,
        "model": round(model, 3),
        "observed": {"min": low, "max": high},
        "error_fraction": round(error, 3),
        "error_basis": "distance to the nearest end of the published range",
        "within_25_percent": abs(error) <= FAIL_THRESHOLD,
        "scored": True,
        "note": note,
    }


def run_scenario(scenario: dict, days: int) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / f"{scenario['scenario_id']}.json"
        path.write_text(json.dumps(scenario, indent=2), encoding="utf-8")
        return run_cycle(path, days)


def knaus_case(rec: dict, base: dict) -> dict:
    i, o = rec["inputs"], rec["observed"]
    s = copy.deepcopy(base)
    s["scenario_id"] = "validation_knaus_2018_tilapia"
    bed = i["grow_bed"]
    vol = bed["gravel_volume_m3_total_derived"]
    mid_volume = round((vol["min"] + vol["max"]) / 2, 3)

    def gravel_surfaces(volume_m3: float, loading: float | None) -> dict:
        return {
            "raft_grow_area_m2": 0.0,
            "dedicated_biofilter": None,
            "media_beds": [{"variant_id": GRAVEL_VARIANT, "media_volume_m3": volume_m3, "feed_loading_kg_per_m3_day": loading}],
            "basis": "gravel ebb-and-flow beds as media volume x feed loading (candidate variant media_bed_gravel_ebb_flow)",
        }

    s["system"].update({
        "water_volume_l": float(i["water_volume_l"]),
        "fish_tank_volume_l": float(i["fish_tank_volume_l"]),
        "nitrification_surfaces": gravel_surfaces(mid_volume, GRAVEL_LOADING_PRIMARY),
    })
    s["water_state"].update({
        "pH": i["pH"], "water_temperature_c": i["water_temperature_c"], "air_temperature_c": i["water_temperature_c"],
        "dissolved_oxygen_mg_L": i["do_mg_L"], "tan_mg_L": o["tan_mg_L_mean"], "nitrate_mg_L": o["no3_n_mg_L_mean"],
    })
    hold_published_ph(s)
    s["fish_batch"].update({
        "count": i["fish_count"], "total_biomass_kg": i["fish_start_biomass_kg"],
        "average_weight_g": round(i["fish_start_biomass_kg"] * 1000 / i["fish_count"], 2),
    })
    s["plant_crop"]["plant_count"] = i["plant_count_derived"]
    s["plant_crop"]["planting_density_plants_m2"] = i["plant_count_derived"] / i["plant_area_m2_derived"]
    s["feeding"].update({"fixed_feed_kg_per_day": i["feed_kg_per_day"], "feed_protein_fraction": i["feed_protein_fraction"]})
    basil_by_dli = {}
    for label, dli in i["dli_mol_m2_day_derived"].items():
        s["light"] = {"dli_mol_m2_day": dli, "basis": i["dli_basis"]}
        r = run_scenario(s, i["days"])
        g = sum(e["harvested_mass_kg"] for e in r["harvest_events"]) * 1000 / i["plant_count_derived"]
        basil_by_dli[label] = g + r["final_state"]["plant_crop"].get("harvestable_cut_mass_g_per_plant", 0.0)
        run = r

    s["light"] = {"dli_mol_m2_day": i["dli_mol_m2_day_derived"]["mid"], "basis": i["dli_basis"]}

    def knaus_basil(r: dict) -> float:
        g = sum(e["harvested_mass_kg"] for e in r["harvest_events"]) * 1000 / i["plant_count_derived"]
        return g + r["final_state"]["plant_crop"].get("harvestable_cut_mass_g_per_plant", 0.0)

    ph_free = ph_free_block(s, i["days"], knaus_basil, o["basil_fresh_g_per_plant"], "basil_fresh_g_per_plant_dli_mid")

    # Nitrogen sensitivity: gravel volume and loading at the ends of their ranges, plus
    # the old raft-equivalent treatment, for comparison only.
    tan_sensitivity = {}
    for label, surfaces in {
        "low_capacity_fao_1_0_kg_m3_min_volume": gravel_surfaces(vol["min"], 1.0),
        "high_capacity_srac_3_6_kg_m3_max_volume": gravel_surfaces(vol["max"], 3.6),
        "old_raft_equivalent_10_m2": {"raft_grow_area_m2": i["plant_area_m2_derived"], "dedicated_biofilter": None,
                                      "basis": "previous assumption: gravel bed area as raft-equivalent surface"},
    }.items():
        t = copy.deepcopy(s)
        t["system"]["nitrification_surfaces"] = surfaces
        daily = run_scenario(t, i["days"])["daily"]
        tan_sensitivity[label] = {
            "tan_mg_L_mean": round(sum(d["tan_mg_L"] for d in daily) / len(daily), 3),
            "no3_n_mg_L_mean": round(sum(d["nitrate_mg_L"] for d in daily) / len(daily), 2),
        }

    basil_metrics = []
    for label, g in basil_by_dli.items():
        m = metric(f"basil_fresh_g_per_plant_dli_{label}", g, o["basil_fresh_g_per_plant"],
                   f"DLI {i['dli_mol_m2_day_derived'][label]} mol/m2/d; density "
                   f"{round(i['plant_count_derived'] / i['plant_area_m2_derived'], 1)} plants/m2; published SD {o['basil_fresh_g_per_plant_sd']} g")
        if label != "mid":
            unscored(m, "DLI bound (sensitivity band); the scored basil case is the midpoint DLI")
        basil_metrics.append(m)

    fish = run["final_state"]["fish_batch"]
    gain = fish["total_biomass_kg"] - i["fish_start_biomass_kg"]
    model_fcr = i["feed_kg_per_day"] * i["days"] / gain if gain > 0 else None
    nitrate = [d["nitrate_mg_L"] for d in run["daily"]]
    tan = [d["tan_mg_L"] for d in run["daily"]]
    return {
        "system_id": rec["system_id"],
        "assumptions": [
            f"Gravel beds counted as media volume ({mid_volume} m3, from 2,000 kg at a sand bulk-density proxy of 1,400 to 1,600 kg/m3) at the trickling-filter loading of {GRAVEL_LOADING_PRIMARY} kg feed/m3/day (SRAC 453); FAO 589 low end and the old raft-equivalent treatment are in the sensitivity block.",
            "Nitrate sinks use the UVI-calibrated residual loss and 1.5 percent daily exchange (Knaus exchange not reported).",
            "Start TAN and nitrate set to the published means (start values not reported).",
            "pH held at the published mean of 8.0 for all 70 days (the model's pH drift has no alkalinity buffer; without the hold pH fell to about 7.5 by day 25 and the basil score doubled).",
            "Basil is scored at the midpoint of the two DLI bounds (photoperiod not reported); the bounds are a sensitivity band, not scored.",
            "All 180 plant positions are treated as basil for N uptake and yield (the beds were mixed herbs); density 18 plants/m2 counts all herbs.",
            "Fish, TAN and nitrate metrics come from the high-DLI run (light does not change them except through plant N uptake).",
            "Basil per-plant density factor uses the closed-canopy rule (b = 0 above 8 plants/m2).",
        ],
        "ph_free": ph_free,
        "sensitivity": {
            "tan_and_nitrate_by_gravel_capacity": tan_sensitivity,
            "basil_dli_band_g_per_plant": {
                "low": round(basil_by_dli["low"], 2), "high": round(basil_by_dli["high"], 2),
                "observed_inside_band": basil_by_dli["low"] <= o["basil_fresh_g_per_plant"] <= basil_by_dli["high"],
            },
        },
        "metrics": [
            metric("fish_end_biomass_kg", fish["total_biomass_kg"], o["fish_end_biomass_kg"]),
            metric("fcr", model_fcr, o["fcr"], "model FCR = feed offered / gain (intake-limited structure with upkeep)"),
            metric("tan_mg_L_mean", sum(tan) / len(tan), o["tan_mg_L_mean"]),
            metric("no3_n_mg_L_mean", sum(nitrate) / len(nitrate), o["no3_n_mg_L_mean"],
                   f"published SD {o['no3_n_mg_L_sd']}; model end value {round(nitrate[-1], 2)}"),
            *basil_metrics,
        ],
    }


def savidov_case(rec: dict, base: dict) -> dict:
    i, o = rec["inputs"], rec["observed"]
    s = copy.deepcopy(base)
    s["scenario_id"] = "validation_savidov_2005_basil"
    s["water_state"].update({"pH": i["pH"], "water_temperature_c": i["water_temperature_c"], "air_temperature_c": i["water_temperature_c"]})
    hold_published_ph(s)
    anchor = run_scenario(s, i["basil_cycle_days_derived"])["harvest_events"][0]
    per_m2_year_anchor_density = anchor["harvested_mass_kg_per_m2"] * 365 / i["basil_cycle_days_derived"]
    s["plant_crop"]["planting_density_plants_m2"] = i["basil_density_plants_m2_derived"]
    event = run_scenario(s, i["basil_cycle_days_derived"])["harvest_events"][0]
    per_m2_year = event["harvested_mass_kg_per_m2"] * 365 / i["basil_cycle_days_derived"]
    s["plant_crop"]["yield_response_overrides"] = {"density_exponent_b": OPEN_CANOPY_B}
    event_open = run_scenario(s, i["basil_cycle_days_derived"])["harvest_events"][0]
    per_m2_year_open = event_open["harvested_mass_kg_per_m2"] * 365 / i["basil_cycle_days_derived"]
    s["plant_crop"].pop("yield_response_overrides")

    s["plant_crop"]["planting_density_plants_m2"] = i["basil_density_plants_m2_derived"]
    cycle_days = i["basil_cycle_days_derived"]
    ph_free = ph_free_block(
        s, cycle_days, lambda r: r["harvest_events"][0]["harvested_mass_kg_per_m2"] * 365 / cycle_days,
        o["basil_kg_m2_trough_area_per_year_derived"], "basil_kg_m2_trough_per_year")
    ph_free["assumptions"].append("Savidov held pH 6.1 to 6.3 with base and acid dosing, so a free run shows the drift that dosing removed, not the published system.")

    feed = i["feed_pct_bw"]

    def savidov_rate(w: float, model: dict, pick: str = "mid") -> float:
        if w <= 100:
            return feed["at_100_g"]
        if w >= 400:
            return feed["at_400_g"]
        return feed["at_100_g"] + (feed["at_400_g"] - feed["at_100_g"]) * (w - 100) / 300

    model = fish_growth.load_model()

    def savidov_growout(legacy: bool = False) -> float:
        w = i["fish_start_mean_g"]
        for _ in range(i["fish_days"]):
            w += fish_growth.gain_g(w * savidov_rate(w, model) / 100.0, w, i["water_temperature_c"], model, legacy=legacy)
        return w

    w = savidov_growout()
    w_legacy = savidov_growout(legacy=True)
    return {
        "system_id": rec["system_id"],
        "assumptions": [
            "Feed per m2 not reported: the UVI feed ratio scenario supplies nitrogen, so nitrate is not limiting.",
            "Basil at Savidov's derived density of 31.8 plants/m2 through the candidate closed-canopy density rule (b = 0 above 8 plants/m2); the open-canopy exponent is in the sensitivity block.",
            "DLI not set: 16 h photoperiod with supplemental light of at least 300 umol/m2/s gives at least 17 mol/m2/d (derived), above the light plateau.",
            "Fish fed Savidov's schedule (2.5 percent at 100 g falling to 1.25 percent at 400 g), linear between.",
            "pH held at the published 6.2 (the model's pH drift has no alkalinity buffer).",
            "Fish harvest weight is scored against the report's own per-fish range (0.50 to 0.64 kg); the 630 g point assumes no mortality and is kept in the note.",
        ],
        "metrics": [
            metric("basil_kg_m2_trough_per_year_at_savidov_density", per_m2_year, o["basil_kg_m2_trough_area_per_year_derived"],
                   "candidate closed-canopy density rule (b = 0)"),
            metric("basil_kg_m2_trough_per_year_at_uvi_density", per_m2_year_anchor_density,
                   o["basil_kg_m2_trough_area_per_year_derived"], "reference: model run at the UVI anchor density (8 plants/m2)"),
            metric_range("fish_harvest_mean_g", w, o["fish_harvest_mean_g_text_range"]["min"], o["fish_harvest_mean_g_text_range"]["max"],
                         f"derived point {o['fish_harvest_mean_g_derived']} g ({o['fish_harvest_basis']}); model vs that point {w / o['fish_harvest_mean_g_derived'] - 1:+.1%}"),
        ],
        "ph_free": ph_free,
        "sensitivity": {
            "fish_harvest_mean_g_legacy_fcr_over_temperature": round(w_legacy, 1),
            "basil_kg_m2_trough_per_year_open_canopy_b_0_394": round(per_m2_year_open, 2),
            "error_fraction": round(per_m2_year_open / o["basil_kg_m2_trough_area_per_year_derived"] - 1, 3),
        },
    }


def khater_case(rec: dict) -> dict:
    i, o = rec["inputs"], rec["observed"]
    model = fish_growth.load_model()
    out, legacy, fcr_offered = {}, {}, {}
    for pick in ("mid", "high"):
        totals = {}
        end = fish_growth.grow_out(i["fish_start_mean_g"], i["days"], model, lambda d: i["water_temperature_c"], pick,
                                   feed_totals=totals)
        out[pick] = (end - i["fish_start_mean_g"]) / i["days"]
        fcr_offered[pick] = totals["offered_g"] / (end - i["fish_start_mean_g"])
        end_l = fish_growth.grow_out(i["fish_start_mean_g"], i["days"], model, lambda d: i["water_temperature_c"], pick,
                                     legacy=True)
        legacy[pick] = round((end_l - i["fish_start_mean_g"]) / i["days"], 3)
    return {
        "system_id": rec["system_id"],
        "assumptions": [
            "Feed not reported: SRAC 282 table, mid and high rows.",
            "FCR is reported but not scored: the published 0.92 to 1.20 is below the Tier 1 range of 1.4 to 1.8, feed intake is not printed so it cannot be checked, and Eq. 5 mixes per-fish gain with the final fish count (UQ-017).",
        ],
        "sensitivity": {
            "gain_g_per_day_legacy_fcr_over_temperature": legacy,
            "error_fraction_vs_published_max": round(fcr_offered["mid"] / o["fcr"]["max"] - 1, 3),
            "note": "Even with no temperature penalty on conversion, the model FCR (feed offered / gain) stays well above the published maximum.",
        },
        "metrics": [
            metric_range("fish_gain_g_per_day_mid_table_feed", out["mid"], o["fish_gain_g_per_day"]["min"], o["fish_gain_g_per_day"]["max"]),
            metric_range("fish_gain_g_per_day_high_table_feed", out["high"], o["fish_gain_g_per_day"]["min"], o["fish_gain_g_per_day"]["max"]),
            unscored(metric_range("fcr", fcr_offered["mid"], o["fcr"]["min"], o["fcr"]["max"],
                                  "model FCR = feed offered / gain at the SRAC mid ration, 23.5 C"),
                     "published FCR below the Tier 1 range and not checkable (feed intake not printed); see UQ-017"),
        ],
    }


def subramanian_case(rec: dict) -> dict:
    """Fish gain and FCR from the printed feed intake at three rations.

    Feed per fish per day = printed intake / derived feeding days; with the intake-limited
    structure the trial length now matters, so the derived length is used.
    """
    i, o = rec["inputs"], rec["observed"]
    model = fish_growth.load_model()
    fcr_default = model["feed_conversion_ratio"]["simulation_default"]
    metrics, legacy, nocap, eaten_share = [], {}, {}, {}

    def growout(key: str, **kw) -> tuple[float, float]:
        w = i["fish_start_mean_g"][key]
        days = i["feeding_days_derived"][key]
        per_day = i["feed_intake_g_per_fish"][key] / days
        eaten = 0.0
        for _ in range(int(round(days))):
            d = fish_growth.fish_day(per_day, w, i["water_temperature_c_by_treatment_derived"][key], model, **kw)
            eaten += d["eaten_g"]
            w += d["gain_g"]
        return w - i["fish_start_mean_g"][key], eaten

    def growout_days(key: str, days: int) -> float:
        w = i["fish_start_mean_g"][key]
        per_day = i["feed_intake_g_per_fish"][key] / days
        for _ in range(days):
            w += fish_growth.fish_day(per_day, w, i["water_temperature_c_by_treatment_derived"][key], model)["gain_g"]
        return w - i["fish_start_mean_g"][key]

    phases_days = 274  # three 3-month phases as the paper describes them (our reading; length not printed)
    trial_length = {}
    for key in ("g20", "g40", "g60"):
        g_p = growout_days(key, phases_days)
        trial_length[f"{key[1:]}g_m2"] = {"gain_g_per_fish": round(g_p, 1),
                                          "error_fraction": round(g_p / o["fish_gain_g_per_fish"][key] - 1, 3)}

    for key in ("g20", "g40", "g60"):
        temp = i["water_temperature_c_by_treatment_derived"][key]
        intake = i["feed_intake_g_per_fish"][key]
        gain, eaten = growout(key)
        ration = key[1:]
        metrics.append(metric(f"fish_gain_g_per_fish_from_printed_intake_{ration}g_m2", gain, o["fish_gain_g_per_fish"][key],
                              f"intake {intake} g/fish over {i['feeding_days_derived'][key]} d at {temp} C; model ate {eaten / intake:.0%} of it"))
        metrics.append(metric(f"fcr_{ration}g_m2", intake / gain, o["fcr"][key], "model FCR = printed intake / model gain"))
        eaten_share[f"{ration}g_m2"] = round(eaten / intake, 3)
        g_nc, _ = growout(key, cap=False)
        nocap[f"{ration}g_m2"] = {"gain_g_per_fish": round(g_nc, 1), "fcr": round(intake / g_nc, 2),
                                  "error_fraction": round(g_nc / o["fish_gain_g_per_fish"][key] - 1, 3)}
        g_l = fish_growth.daily_gain_kg(intake, temp, model)
        legacy[f"{ration}g_m2"] = {"gain_g_per_fish": round(g_l, 1), "fcr": round(fcr_default / fish_growth.temperature_factor(temp, model), 2),
                                   "error_fraction": round(g_l / o["fish_gain_g_per_fish"][key] - 1, 3)}
    g = o["fish_gain_g_per_fish"]
    fi = i["feed_intake_g_per_fish"]
    slope = (g["g60"] - g["g20"]) / (fi["g60"] - fi["g20"])
    return {
        "system_id": rec["system_id"],
        "validation_split": rec.get("validation_split", "held_out"),
        "assumptions": [
            "Feed intake per fish (Table 5) is taken as offered; the model decides how much is eaten (intake capacity).",
            "Feed is spread evenly over the derived feeding days (Table 8 total feed / daily feed), which the paper does not print.",
            "Water temperature is the mean of the three period means in Table 3 (22.2 to 22.6 C); the model is run at that constant temperature.",
            "Tables read through a fetch summary (low confidence).",
            "Moved to tuned_against on 2026-12-01: this system's ration result (UQ-020) prompted the intake-limited structure, and its ration slope is one of the two marginal FCR values.",
        ],
        "sensitivity": {
            "model_share_of_printed_intake_eaten": eaten_share,
            "no_intake_cap": nocap,
            "legacy_fcr_over_temperature": legacy,
            "trial_length_274_days": trial_length,
            "trial_length_note": "UQ-021 review 2026-12-02: the paper prints total intake but no trial length. Spread over about 274 days (three 3-month phases, as the paper describes them) instead of the derived 139 to 142, the same intake is within the cap on most days and the default model lands within 25 percent on all three rations. The scored run keeps the derived length.",
            "observed_marginal_fcr_20_to_60_g_m2": round(1 / slope, 2),
            "observed_feed_not_converted_g_per_fish": round(fi["g20"] - g["g20"] / slope, 1),
            "note": "The printed 60 g ration is about 9 percent of body weight per day at stocking and about 3 percent on average at 22 C, above the model's intake capacity (SRAC 282 high band x f_T); see UQ-021. With no cap the fish eat it all and gain is close to observed.",
        },
        "metrics": metrics,
    }


def ration_grow_out(start_g: float, days: int, pct_bw: float, temp_c: float, model: dict, legacy: bool = False,
                    do_mg_l: float | None = None) -> tuple[float, float]:
    """Single fish offered a fixed percent of body weight a day under the model's default
    growth rule (legacy=True: the Batch 003 rule, gain = feed x f_T / FCR).
    do_mg_l: printed mean DO, used by the candidate low-DO intake factor (None: not applied).
    Returns (end weight g, FCR on feed offered, as papers print it)."""
    w, feed = start_g, 0.0
    for _ in range(days):
        f = w * pct_bw / 100.0
        feed += f
        kw = {} if legacy or do_mg_l is None else {"do_mg_l": do_mg_l}
        w += fish_growth.gain_g(f, w, temp_c, model, legacy=legacy, **kw)
    return w, (feed / (w - start_g) if w > start_g else float("inf"))


def fish_ration_case(rec: dict) -> dict:
    """Held-out fish check for a trial fed a fixed percent of body weight a day.

    Scores end weight and FCR for the treatments listed in scored_treatments (all, if
    the record has no treatments); a record with score false is reported only.
    """
    i, o = rec["inputs"], rec["observed"]
    model = fish_growth.load_model()
    treatments = i.get("treatments") or {"all": {"fish_start_mean_g": i["fish_start_mean_g"], "water_temperature_c": i["water_temperature_c"]}}
    scored_keys = set(rec.get("scored_treatments", treatments))
    metrics, legacy = [], {}

    def pick(v, key):
        return v[key] if isinstance(v, dict) and key in v else v

    for key, t in treatments.items():
        start, temp = t["fish_start_mean_g"], t["water_temperature_c"]
        do = t.get("do_mg_L", i.get("do_mg_L"))
        end, fcr = ration_grow_out(start, i["days"], i["feed_pct_body_weight_per_day"], temp, model, do_mg_l=do)
        f_t = fish_growth.temperature_factor(temp, model)
        suffix = "" if key == "all" else f"_{key}"
        do_note = "" if do is None else f"; DO {do} mg/L, f_DO at start {fish_growth.oxygen_factor(do, start, model):.2f}"
        note = (f"{i['feed_pct_body_weight_per_day']} percent body weight a day offered for {i['days']} days at {temp} C; "
                f"f_T {f_t:.3f}{do_note}; default model ({fish_growth.structure(model)})")
        obs_end = pick(o.get("fish_end_mean_g"), key)
        ms = [] if obs_end is None else [metric_range(f"fish_end_mean_g{suffix}", end, obs_end["min"], obs_end["max"], note) if isinstance(obs_end, dict) and "min" in obs_end
              else metric(f"fish_end_mean_g{suffix}", end, obs_end, note)]
        if "fcr" in o:
            ms.append(metric(f"fcr{suffix}", fcr, pick(o["fcr"], key), "FCR on feed offered (default model)"))
        for m in ms:
            if rec.get("score") is False:
                unscored(m, rec["excluded_reason"])
            elif key not in scored_keys:
                unscored(m, rec["unscored_treatment_reason"])
        metrics.extend(ms)
        end_l, fcr_l = ration_grow_out(start, i["days"], i["feed_pct_body_weight_per_day"], temp, model, legacy=True)
        legacy[key] = {"fish_end_mean_g": round(end_l, 1), "fcr": round(fcr_l, 2)}
        if obs_end is not None and not isinstance(obs_end, dict):
            legacy[key]["error_fraction_end_g"] = round(end_l / obs_end - 1, 3)
    return {
        "system_id": rec["system_id"],
        "validation_split": rec.get("validation_split", "held_out"),
        "assumptions": [
            "Each fish is offered the printed percent of body weight every day, recomputed daily (papers adjust it every one to two weeks); the default model caps what it eats.",
            "Water temperature held at the printed trial mean.",
            "Nothing in the model was changed for this system (held out).",
        ],
        "sensitivity": {
            "legacy_batch_003_fcr_over_temperature": legacy,
            "note": "Same ration under the old Batch 003 rule (gain = feed x f_T / 1.7), for comparison; not scored.",
        },
        "metrics": metrics,
    }


def scaled_basil_scenario(base: dict, rec: dict) -> dict:
    """Base scenario resized to a small published unit; pH held at the published mean."""
    i = rec["inputs"]
    s = copy.deepcopy(base)
    s["scenario_id"] = f"validation_{rec['system_id']}"
    if "pH" in i:
        s["water_state"]["pH"] = i["pH"]
    if "water_temperature_c" in i:
        s["water_state"].update({"water_temperature_c": i["water_temperature_c"], "air_temperature_c": i["water_temperature_c"]})
    hold_published_ph(s)
    s["plant_crop"]["plant_count"] = i["plant_count"]
    s["plant_crop"]["planting_density_plants_m2"] = i["planting_density_plants_m2"]
    s["plant_crop"]["harvest_policy"]["growing_period_days"] = i["days"]
    if "water_volume_l" in i:
        s["system"]["water_volume_l"] = float(i["water_volume_l"])
        s["system"]["fish_tank_volume_l"] = float(i.get("fish_tank_volume_l", i["water_volume_l"] / 2))
        s["system"]["nitrification_surfaces"] = {"raft_grow_area_m2": i["plant_count"] / i["planting_density_plants_m2"],
                                                 "dedicated_biofilter": None, "basis": "published plant area as the nitrifying surface"}
        s["water_state"]["nitrate_mg_L"] = i["nitrate_n_mg_L"]
    if "fixed_feed_kg_per_day_derived" in i:
        s["feeding"]["fixed_feed_kg_per_day"] = i["fixed_feed_kg_per_day_derived"]
    return s


def basil_harvest(r: dict, plant_count: int, area_m2: float) -> dict:
    kg = sum(e["harvested_mass_kg"] for e in r["harvest_events"])
    kg += r["final_state"]["plant_crop"].get("harvestable_cut_mass_g_per_plant", 0.0) * plant_count / 1000.0
    return {"g_per_plant": kg * 1000 / plant_count, "kg_m2": kg / area_m2}


def basil_light_case(rec: dict, base: dict) -> dict:
    """Held-out basil diagnostic: model yield across a DLI sweep (light not measured) or at
    the measured DLI. Reported, not scored, with the DLI band where the model matches."""
    i, o = rec["inputs"], rec["observed"]
    s = scaled_basil_scenario(base, rec)
    area = i["plant_count"] / i["planting_density_plants_m2"]
    out = {"system_id": rec["system_id"], "validation_split": rec.get("validation_split", "held_out"), "metrics": []}
    if "dli_sweep_mol_m2_day" in i:
        if "kg_m2_if_per_unit" in o:
            lo, hi = o["kg_m2_if_per_unit"]["min"], o["kg_m2_if_per_unit"]["max"]
        else:
            lo = hi = o["basil_kg_m2_per_cycle_horizontal"]
        sweep = {}
        for dli in i["dli_sweep_mol_m2_day"]:
            s["light"] = {"dli_mol_m2_day": dli, "basis": "sweep: light not measured in the paper"}
            sweep[str(dli)] = round(basil_harvest(run_scenario(s, i["days"]), i["plant_count"], area)["kg_m2"], 3)
        matching = [float(d) for d, v in sweep.items() if lo * (1 - FAIL_THRESHOLD) <= v <= hi * (1 + FAIL_THRESHOLD)]
        out["light_band"] = {
            "status": "reported, not scored",
            "reason": rec["excluded_reason"],
            "observed_kg_m2": {"min": lo, "max": hi},
            "model_kg_m2_by_dli": sweep,
            "dli_where_model_within_25_percent": matching or None,
        }
    else:
        s["light"] = {"dli_mol_m2_day": i["dli_mol_m2_day_derived"], "basis": i["dli_basis"]}
        h = basil_harvest(run_scenario(s, i["days"]), i["plant_count"], area)
        obs = o["basil_fresh_g_per_plant_cycle_2_source_estimate"]
        out["metrics"].append(unscored(metric_range("basil_fresh_g_per_plant", h["g_per_plant"], obs["min"], obs["max"],
                                                    f"DLI {i['dli_mol_m2_day_derived']} mol/m2/d; {i['planting_density_plants_m2']} plants/m2; {i['days']} days"),
                                       rec["excluded_reason"]))
    out["assumptions"] = [
        "UVI crop-cycle scenario with the published plant count, density, cycle length and (where printed) water volume, start nitrate-N, water temperature and pH; pH held. Where the volume is printed the plant area is the only nitrifying surface.",
        "One harvest at the end of the cycle; Harika's three leaf picks at day 30, 60 and 90 are compared as one 90-day total.",
        "Model yield is harvested shoot fresh mass; Harika weighed leaves only, so the model is an upper reading there.",
        "Feed and nitrogen: " + i.get("feed_basis", i.get("nitrogen_basis", "base scenario")) + ".",
        "Nothing in the model was changed for this system (held out).",
    ]
    return out


def build() -> dict:
    obs = {r["system_id"]: r for r in json.loads(OBS_PATH.read_text(encoding="utf-8"))["records"]}
    base = json.loads(BASE_SCENARIO.read_text(encoding="utf-8"))
    cases = [
        knaus_case(obs["knaus_2018_rostock_tilapia"], base),
        savidov_case(obs["savidov_2005_alberta_basil"], base),
        khater_case(obs["khater_2023_benha_tilapia_lettuce"]),
        subramanian_case(obs["subramanian_2025_al_ain_tilapia_lettuce"]),
        *[fish_ration_case(obs[k]) for k in FISH_RATION_CASES],
        *[basil_light_case(obs[k], base) for k in BASIL_LIGHT_CASES],
    ]
    for c in cases:
        c.setdefault("validation_split", obs[c["system_id"]].get("validation_split", "tuned_against"))
    failures = [
        f"{c['system_id']}: {m['metric']} ({m['error_fraction']:+.0%})"
        for c in cases for m in c["metrics"] if m["scored"] and m["within_25_percent"] is False
    ]
    excluded = [
        f"{c['system_id']}: {m['metric']} ({m['error_fraction']:+.0%}): {m['excluded_reason']}"
        for c in cases for m in c["metrics"] if not m["scored"]
    ]
    scored = [m for c in cases for m in c["metrics"] if m["scored"]]
    by_split = {}
    for split in ("tuned_against", "held_out"):
        ms = [(c, m) for c in cases if c["validation_split"] == split for m in c["metrics"] if m["scored"]]
        by_split[split] = {
            "systems": sorted({c["system_id"] for c, _ in ms}),
            "scored_metric_count": len(ms),
            "within_25_percent": sum(1 for _, m in ms if m["within_25_percent"]),
            "failures": [f"{c['system_id']}: {m['metric']} ({m['error_fraction']:+.0%})" for c, m in ms if m["within_25_percent"] is False],
        }
    return {
        "estimate_status": "scenario_estimate",
        "label": "scenario estimate, not validated",
        "fail_threshold_abs_error_fraction": FAIL_THRESHOLD,
        "cases": cases,
        "scored_metric_count": len(scored),
        "score_by_split": by_split,
        "split_note": "tuned_against: systems the model was adjusted after (Knaus, Savidov, Khater, and Subramanian from 2026-12-01), so their pass rate is in-sample. held_out: systems added after the model was frozen, with no tuning (Hadjeb, Solanki and the reported-only fish and basil cases added 2026-12-01); this is the out-of-sample score.",
        "basil_light_bands": {c["system_id"]: c["light_band"] for c in cases if "light_band" in c},
        "failures": failures,
        "excluded_from_score": excluded,
        "ph_buffer_checks": {"uvi_base_use": uvi_base_check(base)},
        "ph_note": "Scored runs hold pH at the published mean (approved Batch 005, B1). pH-free runs with the candidate carbonate alkalinity buffer are in each case's ph_free block and in ph_buffer_checks; they are reported, not scored.",
    }


def main() -> None:
    results = build()
    RESULTS_PATH.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    for case in results["cases"]:
        print(case["system_id"])
        for m in case["metrics"]:
            print(f"  {m['metric']}: model {m['model']} vs {m['observed']} -> {m['error_fraction']}")
    print(f"Failures ({len(results['failures'])} of {results['scored_metric_count']} scored):", *results["failures"], sep="\n  ")
    for split, v in results["score_by_split"].items():
        print(f"{split}: {v['within_25_percent']} of {v['scored_metric_count']} within 25 percent")
    print("Reported, not scored:", *results["excluded_from_score"], sep="\n  ")
    for case in results["cases"]:
        for label, run in case.get("ph_free", {}).get("runs", {}).items():
            print(f"  pH free {case['system_id']} {label}: {run}")
    for label, run in results["ph_buffer_checks"]["uvi_base_use"]["runs"].items():
        print(f"  UVI base use {label}: {run}")


if __name__ == "__main__":
    main()
