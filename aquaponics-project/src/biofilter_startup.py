"""Biofilter start-up: the first weeks of a new unit, before the nitrifying bacteria have grown.

Candidate model, pending review (Approval Batch 051). Rules and values: data/knowledge/models/biofilter_startup_models.json.

Two bacteria groups, each held as a capacity in g N per day (what they could oxidise with enough substrate):

    ammonia oxidisers (AOB)   TAN -> nitrite    removal = C_A x min(1, TAN / TAN_sat) x f_pH x f_T x f_DO
    nitrite oxidisers (NOB)   nitrite -> nitrate removal = C_N x NO2 / (K_NO2 + NO2) x f_pH x f_T x f_DO

    growth   dC/dt = mu(T) x removal - b(T) x C, capped at the mature surface capacity (raft / media)
    mu(T)    = mu_ref x exp(k x (T - T_ref)), b = (b/mu) x mu

So the bacteria grow only on what they oxidise: a lightly fed unit grows a small biofilter, and a heavy first feed
outruns it. mu_ref per group and the start capacity are fitted to the published cycling times (see the model
file); k and b/mu are sourced. The mature capacity, TAN_sat, f_pH, f_T and f_DO are the existing nitrification model
(src/nitrification_model.py). Plants are not counted as an N sink (seedlings are small in the first weeks), so TAN
and nitrite are on the high side.

Start methods (location-agnostic: water temperature, pH, DO, volume, raft area and fish are inputs):
    fishless         ammonia dosed to a target while the bacteria grow; the full fish stock goes in when ready
    seeded           fishless, started with media from a working unit
    fish_in_full     all fish tanks stocked on day 1 and fed by the feeding plan
    fish_in_stagger  one tank stocked on day 1, the next one each stagger interval (Batch 041 C3 rule)
    fish_in_light    fish at the light start stocking (kg/m3 of fish tank), the rest when ready

Each method can run with the test-and-act rule: skip meals while TAN or nitrite is above the action level, and
exchange water down to the action level. Scenario estimate, not validated. Not fish safety.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import feeding_schedule
import fish_growth
import nitrification_model
import nitrogen_balance

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "biofilter_startup_models.json"
LABEL = "Scenario estimate, not validated. Not fish safety."
HOURS = 24


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def growth_rate(group: dict, temp_c: float, model: dict, case: str = "mid") -> tuple[float, float]:
    """(mu, b) per day for one bacteria group at temp_c."""
    k = model["temperature_response"]["k_per_c"]["mid"]
    mu = group["mu_ref_per_day"][case] * math.exp(k * (temp_c - model["temperature_response"]["t_ref_c"]))
    return mu, mu * model["decay"]["b_over_mu"]["value"]


def unit_setup(scenario: dict, nmodel: dict) -> dict:
    tan_per_g, _ = nitrification_model.tan_mg_per_g_feed(scenario["feeding"], scenario["nitrogen_model"])
    plant = nitrogen_balance.plant_setup(scenario)
    surfaces = nitrification_model.resolve_surfaces(scenario, plant["profile"])
    cap = nitrification_model.capacity_g_tan_day(surfaces, nmodel, tan_per_g,
                                                 nitrification_model.media_feed_loading_low_end())
    tan_sat = scenario["nitrogen_model"].get("tan_saturation_mg_L") or \
        nmodel["concentration_response"]["simulation_default_tan_saturation_mg_L"]
    return {"tan_per_g_feed_mg": tan_per_g, "surface_capacity_g_day": cap, "tan_sat_mg_l": tan_sat,
            "volume_l": scenario["system"]["water_volume_l"]}


def design_cohorts(scenario: dict, tanks: int) -> list[dict]:
    """The full fish stock of the unit (staggered tanks at their design ages), from src/nitrogen_balance.py."""
    return nitrogen_balance.staggered_cohorts(scenario, {"source": "feeding_schedule"}, tanks)


def design_tan_load_g_day(cohorts: list[dict], scenario: dict, unit: dict, fmodel: dict, gm: dict) -> float:
    water = scenario["water_state"]
    t, do = water["water_temperature_c"], water["dissolved_oxygen_mg_L"]
    feed = sum(c["count"] * c["average_weight_g"] *
               feeding_schedule.ration("tilapia", c["average_weight_g"], t, do, 0.0, fmodel, gm)["today_pct"] / 100.0
               for c in cohorts)
    return feed * unit["tan_per_g_feed_mg"] / 1000.0


def safe_capacities(c_a: float, c_n: float, f_env: float, unit: dict, model: dict, ph: float, temp_c: float) -> tuple[float, float]:
    """g N/day each group can oxidise while free ammonia stays at the growth level and nitrite at the guide limit."""
    lv = model["exposure_levels"]
    frac = nitrification_model.unionized_nh3(1.0, ph, temp_c)["nh3_n_mg_L"]
    tan_level = lv["nh3_n_growth_mg_l"]["value"] / frac if frac > 0 else unit["tan_sat_mg_l"]
    no2_level = lv["nitrite_guide_mg_n_l"]["value"]
    k_no2 = model["nitrite_oxidation"]["k_no2_mg_n_l"]["value"]
    return (c_a * f_env * min(1.0, tan_level / unit["tan_sat_mg_l"]),
            c_n * f_env * no2_level / (k_no2 + no2_level))


def run(scenario: dict, method: dict, *, days: int | None = None, temp_c: float | None = None,
        rate_case: str = "mid", test_and_act: bool | None = None, tanks: int = 4, model: dict | None = None) -> dict:
    model = model or load_model()
    nmodel = nitrification_model.load_model()
    fmodel, gm = feeding_schedule.load_model(), fish_growth.load_model()
    water = scenario["water_state"]
    t = float(temp_c if temp_c is not None else water["water_temperature_c"])
    ph, do = water["pH"], water["dissolved_oxygen_mg_L"]
    days = days or model["run_defaults"]["days"]
    unit = unit_setup(scenario, nmodel)
    vol = unit["volume_l"]
    cap_s = unit["surface_capacity_g_day"]
    f_env = (nitrification_model.ph_factor(ph, nmodel) * nitrification_model.temperature_factor(t, nmodel)
             * nitrification_model.do_factor(do, nmodel))
    k_no2 = model["nitrite_oxidation"]["k_no2_mg_n_l"]["value"]
    act = model["action_levels"]
    limit = act["tan_mg_l"]["value"]
    no2_limit = act["nitrite_mg_n_l"]["value"]
    tac = method.get("test_and_act", False) if test_and_act is None else test_and_act

    mu_a, b_a = growth_rate(model["groups"]["aob"], t, model, rate_case)
    mu_n, b_n = growth_rate(model["groups"]["nob"], t, model, rate_case)
    start = model["start_capacity_fraction"]["seeded" if method.get("seeded") else "unseeded"]["value"]
    c_a = c_n = start * cap_s

    full = design_cohorts(scenario, tanks)
    design_load = design_tan_load_g_day(full, scenario, unit, fmodel, gm)
    kind = method["kind"]
    tank_m3 = scenario["system"]["fish_tank_volume_l"] / 1000.0
    cohorts: list[dict] = []
    pending: list[tuple[int | None, dict]] = []  # (day to stock or None = when ready, cohort)
    if kind == "fish_in_full":
        cohorts = [dict(c) for c in full]
    elif kind == "fish_in_fingerlings":
        cohorts = [dict(c, average_weight_g=c["restock_weight_g"]) for c in full]
    elif kind == "fish_in_stagger":
        spacing = full[1]["age_days"] if len(full) > 1 else 0
        pending = [(i * spacing, dict(c, average_weight_g=c["restock_weight_g"])) for i, c in enumerate(full)]
    elif kind == "fish_in_light":
        kg_m3 = method.get("start_kg_m3", model["start_methods"]["fish_in_light"]["start_kg_m3"]["value"])
        first = dict(full[0])
        first["count"] = min(first["count"], max(1, math.floor(kg_m3 * tank_m3 * 1000.0 / first["average_weight_g"])))
        cohorts = [first]
        pending = [(None, dict(c)) for c in full[1:]]
    elif kind in ("fishless",):
        pending = [(None, dict(c)) for c in full]
    else:
        raise ValueError(f"unknown start method {kind!r}")

    dose_cfg = model["start_methods"]["fishless"]
    dose_target = method.get("dose_target_tan_mg_l", dose_cfg["dose_target_tan_mg_l"]["value"])
    dose_when_below = dose_cfg["dose_when_tan_below_mg_l"]["value"]
    fa_limit = model["nob_free_ammonia_flag"]["fa_mg_n_l"]["value"]

    tan, no2, no3 = 0.0, 0.0, 0.0
    ready_day = full_day = None
    need = min(cap_s, design_load / model["decay"]["b_over_mu"]["value"])
    rows = []
    tot = {"feed_g": 0.0, "feed_skipped_g": 0.0, "dose_g_n": 0.0, "exchange_l": 0.0}
    for d in range(days):
        # Stock what is due today, or everything left once the filter is ready.
        for when, c in list(pending):
            if (when is not None and d >= when) or (when is None and ready_day is not None):
                cohorts.append(c)
                pending.remove((when, c))
        # Morning test: fishless dosing, or test-and-act exchange and meal skip.
        dosing = kind == "fishless" and ready_day is None and not cohorts
        dose_g = 0.0
        if dosing and tan < dose_when_below:
            dose_g = (dose_target - tan) * vol / 1000.0
            tan = dose_target
            tot["dose_g_n"] += dose_g
        skip = False
        if tac and cohorts:
            worst = max(tan / limit, no2 / no2_limit)
            if worst > 1.0:
                keep = 1.0 / worst
                tot["exchange_l"] += (1.0 - keep) * vol
                tan, no2, no3 = tan * keep, no2 * keep, no3 * keep
                skip = True
        nh3_n = nitrification_model.unionized_nh3(tan, ph, t)["nh3_n_mg_L"]
        feed_g = 0.0
        for c in cohorts:
            pct = feeding_schedule.ration("tilapia", c["average_weight_g"], t, do, nh3_n, fmodel, gm)["today_pct"]
            per_fish = c["average_weight_g"] * pct / 100.0
            if skip:
                tot["feed_skipped_g"] += per_fish * c["count"]
                per_fish = 0.0
            feed_g += per_fish * c["count"]
            c["average_weight_g"] += fish_growth.fish_day(per_fish, c["average_weight_g"], t, gm, do_mg_l=do,
                                                          nh3_n_mg_l=nh3_n)["gain_g"]
            if c["average_weight_g"] >= c["market_weight_g"]:  # harvest and restock, as in src/nitrogen_balance.py
                c.update(average_weight_g=c["restock_weight_g"], count=c["stock_count"])
        tot["feed_g"] += feed_g
        tan_in_step = feed_g * unit["tan_per_g_feed_mg"] / 1000.0 / HOURS  # g N per hour

        peak = {"tan": tan, "no2": no2, "nh3_n": nh3_n, "fa_hours": 0}
        for _ in range(HOURS):
            tan_g, no2_g = tan * vol / 1000.0 + tan_in_step, no2 * vol / 1000.0
            r_a = min(tan_g, c_a * f_env * min(1.0, tan / unit["tan_sat_mg_l"]) / HOURS)
            r_n = min(no2_g + r_a, c_n * f_env * no2 / (k_no2 + no2) / HOURS) if no2 > 0 else 0.0
            tan_g -= r_a
            no2_g += r_a - r_n
            tan, no2 = tan_g * 1000.0 / vol, no2_g * 1000.0 / vol
            no3 += r_n * 1000.0 / vol
            c_a = min(cap_s, max(start * cap_s, c_a + mu_a * r_a - b_a * c_a / HOURS))
            c_n = min(cap_s, max(start * cap_s, c_n + mu_n * r_n - b_n * c_n / HOURS))
            nh3_h = nitrification_model.unionized_nh3(tan, ph, t)["nh3_n_mg_L"]
            peak["tan"], peak["no2"] = max(peak["tan"], tan), max(peak["no2"], no2)
            peak["nh3_n"] = max(peak["nh3_n"], nh3_h)
            peak["fa_hours"] += 1 if nh3_h > fa_limit else 0

        cap_tan, cap_no2 = safe_capacities(c_a, c_n, f_env, unit, model, ph, t)
        signs = model["ready_signs"]
        if (ready_day is None and tan <= signs["tan_mg_l"]["value"] and no2 <= signs["nitrite_mg_n_l"]["value"]
                and no3 > signs["nitrite_mg_n_l"]["value"] and (dose_g > 0 or not dosing)):
            ready_day = d + 1
        if full_day is None and min(c_a, c_n) >= 0.9 * need:
            full_day = d + 1
        biomass = sum(c["count"] * c["average_weight_g"] for c in cohorts) / 1000.0
        rows.append({"day": d + 1, "tan_mg_l": round(tan, 3), "nitrite_mg_n_l": round(no2, 3),
                     "nitrate_mg_n_l": round(no3, 2), "peak_tan_mg_l": round(peak["tan"], 3),
                     "peak_nitrite_mg_n_l": round(peak["no2"], 3), "peak_nh3_n_mg_l": round(peak["nh3_n"], 4),
                     "free_ammonia_hours_above_flag": peak["fa_hours"], "feed_g": round(feed_g, 1),
                     "meals_skipped": skip, "fish_present": bool(cohorts), "ammonia_dose_g_n": round(dose_g, 2), "fish_kg": round(biomass, 2),
                     "aob_capacity_g_n_day": round(c_a, 3), "nob_capacity_g_n_day": round(c_n, 3),
                     "safe_feed_g_day": round(min(cap_tan, cap_no2) / unit["tan_per_g_feed_mg"] * 1000.0, 1)})

    return {"estimate_status": "scenario_estimate", "label": LABEL, "method": method["id"], "kind": kind,
            "test_and_act": tac, "water_temp_c": t, "rate_case": rate_case, "days": days,
            "design_tan_load_g_day": round(design_load, 2),
            "design_feed_g_day": round(design_load / unit["tan_per_g_feed_mg"] * 1000.0, 1),
            "surface_capacity_g_day": round(cap_s, 2), "ready_day": ready_day, "full_capacity_day": full_day,
            "summary": summarise(rows, model, tot), "daily": rows}


def summarise(rows: list[dict], model: dict, tot: dict) -> dict:
    lim = model["exposure_levels"]

    def days_over(key: str, level: float) -> int:
        return sum(1 for r in rows if r["fish_present"] and r[key] > level)

    weekly = []
    for w in range(math.ceil(len(rows) / 7)):
        wk = rows[w * 7:(w + 1) * 7]
        weekly.append({"week": w + 1, "max_tan_mg_l": max(r["peak_tan_mg_l"] for r in wk),
                       "max_nitrite_mg_n_l": max(r["peak_nitrite_mg_n_l"] for r in wk),
                       "max_nh3_n_mg_l": max(r["peak_nh3_n_mg_l"] for r in wk),
                       "mean_feed_g_day": round(sum(r["feed_g"] for r in wk) / len(wk), 1),
                       "safe_feed_g_day_end": wk[-1]["safe_feed_g_day"]})
    return {
        "peak_tan_mg_l": max(r["peak_tan_mg_l"] for r in rows),
        "peak_tan_day": max(rows, key=lambda r: r["peak_tan_mg_l"])["day"],
        "peak_nitrite_mg_n_l": max(r["peak_nitrite_mg_n_l"] for r in rows),
        "peak_nitrite_day": max(rows, key=lambda r: r["peak_nitrite_mg_n_l"])["day"],
        "peak_nh3_n_mg_l": max(r["peak_nh3_n_mg_l"] for r in rows),
        "days_nh3_n_over_growth_level": days_over("peak_nh3_n_mg_l", lim["nh3_n_growth_mg_l"]["value"]),
        "days_tan_over_exchange_level": days_over("peak_tan_mg_l", lim["tan_exchange_mg_l"]["value"]),
        "days_nitrite_over_guide_limit": days_over("peak_nitrite_mg_n_l", lim["nitrite_guide_mg_n_l"]["value"]),
        "days_free_ammonia_over_nob_flag": sum(1 for r in rows if r["free_ammonia_hours_above_flag"] > 0),
        "peak_nitrite_with_fish_mg_n_l": max([r["peak_nitrite_mg_n_l"] for r in rows if r["fish_present"]] or [0.0]),
        "peak_tan_with_fish_mg_l": max([r["peak_tan_mg_l"] for r in rows if r["fish_present"]] or [0.0]),
        "feed_kg": round(tot["feed_g"] / 1000.0, 2), "feed_skipped_kg": round(tot["feed_skipped_g"] / 1000.0, 2),
        "ammonia_dosed_g_n": round(tot["dose_g_n"], 1), "water_exchanged_l": round(tot["exchange_l"]),
        "fish_kg_end": rows[-1]["fish_kg"], "weekly": weekly,
    }


def fit_rates(scenario: dict, model: dict, targets: dict) -> dict:
    """Fit mu_ref (AOB, NOB) and the seeded start fraction to the published cycling times (fishless, T_ref).

    targets: {"aob_days", "ready_days", "seeded_ready_days"}. The AOB time is the first morning the dosed TAN has
    fallen under the dose-again level; the ready time is the model's ready day. Bisection on each in turn."""
    m = json.loads(json.dumps(model))
    t_ref = m["temperature_response"]["t_ref_c"]
    fishless = {"id": "fit", "kind": "fishless"}

    def aob_day(mu: float) -> int:
        m["groups"]["aob"]["mu_ref_per_day"]["fit"] = mu
        m["groups"]["nob"]["mu_ref_per_day"]["fit"] = 50.0  # NOB not limiting while AOB is fitted
        r = run(scenario, fishless, temp_c=t_ref, rate_case="fit", model=m, days=120)
        doses = [x["day"] for x in r["daily"] if x["ammonia_dose_g_n"] > 0]
        return doses[1] - 1 if len(doses) > 1 else 999

    def ready(mu_n: float, seeded: bool = False) -> int:
        m["groups"]["nob"]["mu_ref_per_day"]["fit"] = mu_n
        r = run(scenario, dict(fishless, seeded=seeded), temp_c=t_ref, rate_case="fit", model=m, days=150)
        return r["ready_day"] or 999

    def bisect(f, target, lo, hi):
        for _ in range(40):
            mid = (lo + hi) / 2
            if f(mid) > target:
                lo = mid
            else:
                hi = mid
        return round(hi, 4)

    mu_a = bisect(aob_day, targets["aob_days"], 0.05, 10.0)
    m["groups"]["aob"]["mu_ref_per_day"]["fit"] = mu_a
    mu_n = bisect(ready, targets["ready_days"], 0.05, 10.0)
    m["groups"]["nob"]["mu_ref_per_day"]["fit"] = mu_n
    lo, hi = math.log(m["start_capacity_fraction"]["unseeded"]["value"]), 0.0
    for _ in range(40):
        mid = (lo + hi) / 2
        m["start_capacity_fraction"]["seeded"]["value"] = math.exp(mid)
        if ready(mu_n, seeded=True) > targets["seeded_ready_days"]:
            lo = mid
        else:
            hi = mid
    return {"aob_mu_ref_per_day": mu_a, "nob_mu_ref_per_day": mu_n,
            "seeded_start_fraction": float(f"{math.exp(hi):.3g}")}
