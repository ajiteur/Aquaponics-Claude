"""Year-long nitrogen balance: fish feed (TAN made) against biofilter capacity and plant uptake.

Candidate model, pending review (Approval Batch 041). It joins the existing engine parts over a full year with
fish harvest and restock and plant cut and replant:

    fish      the scenario fish's growth model (src/fish_growth.py; tilapia, common carp), fed either a fixed % of body weight or the feeding
              plan (src/feeding_schedule.py); harvested at market size and restocked the same day
    deaths    daily background rate plus lethal-limit events (src/fish_mortality.py, candidate Batch 043),
              mid case by default; mortality=None turns deaths off
    TAN       feed x TAN per g feed (src/nitrification_model.py), removed by the raft biofilm (same module)
    nitrate   nitrified N - plant uptake - calibrated residual loss - water exchange (src/nitrate_sinks.py)
    plants    calibrated cut-mass gain (src/simulate_day.py), scaled by nitrate / anchor nitrate, times shoot
              dry matter x tissue N = N uptake; cut and replanted at the end of each growing period

Fish tanks and plant beds can be one batch or staggered (k tanks or beds started an equal part of a cycle apart).
Harvest options (candidate, Approval Batch 061; `harvest=` in run()): purge days with no feed before each harvest,
empty (fallow) days before restock, and sequential rearing (several cohorts in one tank, the cohort at market size
graded out and replaced with fingerlings). Defaults keep the approved run: no purge, restock the same day, one cohort
per tank.
Plant uptake can be even over the cycle (the daily engine) or rise with plant size: cumulative share of the
cycle's growth = (age / period)^k (shape exponent per crop in data/knowledge/models/nitrogen_balance_models.json).

pH, water temperature (constant or a seasonal sine) and DO are held at the scenario values. This is a mass
balance on the fish loop of a coupled raft unit. Scenario estimate, not validated. Not fish safety.

Usage (from the aquaponics-project folder):
    python src/nitrogen_balance.py --scenario data/simulation/scenarios/basil_raft_crop_cycle_ph_swing.json \
        --feeding plan --tanks 4 --beds 4
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import feeding_schedule
import fish_growth
import fish_mortality
import fish_stages
import nitrate_sinks
import nitrification_model
import simulate_day
import water_temperature

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "nitrogen_balance_models.json"
SIZING_PATH = PROJECT_ROOT / "data" / "catalog" / "species_sizing_v0.json"
LABEL = "Scenario estimate, not validated. Not fish safety."


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def feed_ratio_band(plant_key: str, path: Path = SIZING_PATH) -> dict | None:
    """UVI design feeding rate ratio (g feed / m2 plant area / day) from the species sizing catalog."""
    data = json.loads(path.read_text(encoding="utf-8"))
    entry = next((p for p in data["plants"] if p.get("species_key") == plant_key), None)

    def find(node):
        if isinstance(node, dict):
            if "feeding_rate_ratio_g_per_m2_day" in node:
                return node["feeding_rate_ratio_g_per_m2_day"]
            for v in node.values():
                hit = find(v)
                if hit:
                    return hit
        return None
    return find(entry) if entry else None


def plant_setup(scenario: dict) -> dict:
    """Plant profile pieces the balance needs; raises if the crop has no crop-cycle calibration."""
    plant_id = scenario["plant_crop"]["species_id"]
    category, filename = simulate_day.species_id_to_filename(plant_id)
    profile = simulate_day.load_json(simulate_day.SPECIES_DIR / category / filename)
    calib = simulate_day.crop_cycle_calibration(profile)
    uptake = profile.get("nutrient_response", {}).get("shoot_n_uptake_model")
    if calib is None or uptake is None:
        raise ValueError(f"{plant_id}: no crop-cycle calibration or shoot N uptake model in the profile")
    nr = profile.get("nutrient_response", {})
    anchor = nr.get("aquaponics_nitrate_minimal_spec_mg_L") or nr.get("aquaponics_nitrateN_anchor_mg_L")
    return {
        "plant_key": filename.replace(".json", ""),
        "profile": profile,
        "calibration": calib,
        "n_per_g_fresh": uptake["shoot_dry_matter_fraction"]["simulation_default"]
        * uptake["tissue_n_fraction_of_dry_mass"]["simulation_default"],
        "nitrate_anchor_mg_l": anchor,
    }


def growth_share(age_day: int, period: int, k: float) -> float:
    """Share of one cycle's cut-mass gain made on day age_day (0-based) when cumulative growth = (t/T)^k."""
    return ((age_day + 1) / period) ** k - (age_day / period) ** k


def temp_function(water: Any, default_c: float):
    """Constant temperature, {"monthly_c": [12 values], "start_day_of_year"} (src/water_temperature.py),
    or {"winter_c", "summer_c", "start_day_of_year"} as a seasonal sine."""
    if isinstance(water, dict) and "monthly_c" in water:
        monthly, start = [float(t) for t in water["monthly_c"]], water.get("start_day_of_year", 0)
        return lambda d: monthly[water_temperature.month_of_day(d, start)]
    if isinstance(water, dict):
        return lambda d: fish_growth.seasonal_temp_c(d, water["winter_c"], water["summer_c"],
                                                     water.get("start_day_of_year", 0))
    value = default_c if water is None else float(water)
    return lambda d: value


def fish_key(scenario: dict) -> str:
    """Species key of the scenario fish ("tilapia" when the scenario names none)."""
    return ((scenario.get("fish_batch") or {}).get("species_id") or "fish_tilapia").removeprefix("fish_")


def market_size_g(stage: dict, model: dict, species: str) -> float:
    """Low end of the market size for the species' default channel (nitrogen_balance_models.json defaults)."""
    channel = model["defaults"].get("market_channel_by_species", {}).get(species, model["defaults"]["market_channel"])
    return stage["market_size_g_by_channel"][channel]["low"]


def ration_pct(feeding: dict, weight_g: float, temp_c: float, do: float, nh3_n: float, fmodel: dict, gm: dict,
               species: str = "tilapia") -> float:
    if feeding["source"] == "fixed_pct":
        return float(feeding["pct_body_weight"])
    if feeding["source"] == "feeding_schedule":
        return feeding_schedule.ration(species, weight_g, temp_c, do, nh3_n, fmodel, gm)["today_pct"]
    raise ValueError(f"unknown feeding source {feeding['source']!r}")


def cycle_days(feeding: dict, stock_g: float, market_g: float, temp_for_day, do: float, gm: dict, fmodel: dict,
               limit: int = 2000, species: str = "tilapia") -> int | None:
    """Days for one fish to grow from stock to market size at clean water (NH3 0). None if not within limit."""
    w = stock_g
    for d in range(limit):
        t = temp_for_day(d)
        feed = w * ration_pct(feeding, w, t, do, 0.0, fmodel, gm, species) / 100.0
        w += fish_growth.fish_day(feed, w, t, gm, do_mg_l=do)["gain_g"]
        if w >= market_g:
            return d + 1
    return None


def harvest_policy(harvest: dict | None, model: dict | None = None) -> dict:
    """Harvest options: the model defaults (no purge, restock the same day, one cohort per tank) with the caller's
    values on top. purge_days: days with no feed between market size and harvest. fallow_days: days a harvested tank
    stays empty before restock. cohorts_per_tank: age groups that share one tank (sequential rearing)."""
    model = model or load_model()
    h = {k: v["value"] for k, v in model["harvest_options"].items() if not k.startswith("_")}
    h.update(harvest or {})
    for key in ("purge_days", "fallow_days"):
        if int(h[key]) < 0:
            raise ValueError(f"{key} must be 0 or more")
    if int(h["cohorts_per_tank"]) < 1:
        raise ValueError("cohorts_per_tank must be 1 or more")
    return {k: int(h[k]) for k in ("purge_days", "fallow_days", "cohorts_per_tank")}


def weight_path(feeding: dict, stock_g: float, days: int, temp_for_day, do: float, gm: dict, fmodel: dict,
                species: str = "tilapia") -> list[float]:
    """Weight of one fish on days 0..days at clean water (NH3 0), as in cycle_days()."""
    w, out = stock_g, [stock_g]
    for d in range(days):
        t = temp_for_day(d)
        feed = w * ration_pct(feeding, w, t, do, 0.0, fmodel, gm, species) / 100.0
        w += fish_growth.fish_day(feed, w, t, gm, do_mg_l=do)["gain_g"]
        out.append(w)
    return out


def peak_tank_load_g(path: list[float], purge_days: int, fallow_days: int, cohorts: int) -> float:
    """Largest grams of fish per stocked fish in one tank that holds `cohorts` age groups an equal part of the full
    cycle (grow + purge + fallow) apart. Fish hold their market weight in the purge days; the fallow days are empty."""
    grow = len(path) - 1
    full = grow + purge_days + fallow_days

    def load(age: int) -> float:  # weight at the end of day `age` (after that day's growth)
        age %= full
        return path[min(age + 1, grow)] if age < grow + purge_days else 0.0
    return max(sum(load(p + round(j * full / cohorts)) for j in range(cohorts)) for p in range(full))


def staggered_cohorts(scenario: dict, feeding: dict, tanks: int, model: dict | None = None) -> list[dict]:
    """Fish cohorts for the daily engine (scenario fish_batch.cohorts): `tanks` tanks of equal volume, each stocked
    to reach the density limit at market size, at ages an equal part of one stock-to-market cycle apart (the
    stagger rule), with their weights read off one fish grown at the scenario's water temperature, DO and clean
    water. Tank 1 is the newest."""
    model = model or load_model()
    fish = fish_key(scenario)
    gm, fmodel, smodel = fish_growth.load_model(species=fish), feeding_schedule.load_model(), fish_stages.load_model()
    stage = smodel["species"][fish]
    stock_g = stage["min_growout_stocking_g"]["low"]
    market_g = market_size_g(stage, model, fish)
    limit = fish_stages.density_limit(fish, fish_stages.density_context(scenario, smodel), smodel)["high"]
    water = scenario["water_state"]
    temp, do = water.get("water_temperature_c", water.get("temperature_c")), water["dissolved_oxygen_mg_L"]
    tank_l = scenario["system"]["fish_tank_volume_l"] / tanks
    count = max(1, math.floor(limit * tank_l / 1000.0 * 1000.0 / market_g))
    cyc = cycle_days(feeding, stock_g, market_g, lambda d: temp, do, gm, fmodel, species=fish)
    if cyc is None:
        raise ValueError("fish do not reach market size at the scenario conditions")
    ages = [round(i * cyc / tanks) for i in range(tanks)]
    weights, w = {}, stock_g
    for d in range(max(ages) + 1):
        weights[d] = w
        feed = w * ration_pct(feeding, w, temp, do, 0.0, fmodel, gm, fish) / 100.0
        w += fish_growth.fish_day(feed, w, temp, gm, do_mg_l=do)["gain_g"]
    return [{"tank": i + 1, "tank_volume_l": round(tank_l, 1), "count": count, "age_days": a,
             "average_weight_g": round(weights[a], 2), "total_biomass_kg": round(count * weights[a] / 1000.0, 4),
             "restock_weight_g": stock_g, "market_weight_g": market_g, "stock_count": count} for i, a in enumerate(ages)]


def run(scenario: dict, feeding: dict, *, tanks: int = 1, beds: int = 1, uptake_shape: str = "even",
        days: int | None = None, warmup_days: int | None = None, water_temp: Any = None, stock_g: float | None = None,
        market_g: float | None = None, density_context: str | None = None, fish_count_total: int | None = None,
        start_from_scenario: bool = False, model: dict | None = None,
        mortality: str | None = fish_mortality.load_model()["cases"]["default_case"],
        harvest: dict | None = None) -> dict:
    """Run the balance. Report `days` days after a warm-up (default: one fish cycle, so staggered tanks are all
    running). days=None reports a whole number of fish cycles of at least 365 days, so a one-batch tank is not cut
    mid-cycle; yearly totals are scaled to 365 days. start_from_scenario=True uses the scenario's own fish batch, TAN and nitrate, no warm-up,
    one tank and one bed (the check against the daily engine), and the scenario's own fish_mortality block.
    mortality is the fish deaths case ("low", "mid", "high") or None for no deaths. harvest sets the harvest options
    (harvest_policy()); with cohorts_per_tank n, `tanks` tanks hold tanks x n cohorts, and cohort i is in tank i % tanks."""
    model = model or load_model()
    fish = fish_key(scenario)
    gm = fish_growth.load_model(species=fish)
    fmodel = feeding_schedule.load_model()
    smodel = fish_stages.load_model()
    nmodel = nitrification_model.load_model()
    water, system = scenario["water_state"], scenario["system"]
    ph, do = water["pH"], water["dissolved_oxygen_mg_L"]
    temp_for_day = temp_function(water_temp, water.get("water_temperature_c", water.get("temperature_c")))
    volume_l = system["water_volume_l"]
    tank_l = system["fish_tank_volume_l"]
    plant = plant_setup(scenario)
    calib = plant["calibration"]
    period = int(calib["growing_period_days"])
    plants_total = scenario["plant_crop"]["plant_count"]
    shape = model["plant_uptake_shape"]
    k = 1.0 if uptake_shape == "even" else float(shape["crops"][plant["plant_key"]]["exponent_k"]["value"])

    # Fish design: stock and market size from the fish stage model, count so a tank reaches its density limit
    # at market size (the move rule), unless the caller fixes the count.
    stage = smodel["species"][fish]
    stock_g = stock_g or stage["min_growout_stocking_g"]["low"]
    context = density_context or fish_stages.density_context(scenario, smodel)
    market_g = market_g or market_size_g(stage, model, fish)
    limit_kg_m3 = fish_stages.density_limit(fish, context, smodel)["high"]
    if start_from_scenario:
        tanks, beds = 1, 1
        mcfg = scenario.get("fish_mortality") or {}
        mortality = mcfg.get("case", "mid") if mcfg.get("model") == fish_mortality.MODEL_ID else None
    mmodel = fish_mortality.load_model() if mortality else None
    hp = harvest_policy(None if start_from_scenario else harvest, model)
    purge, fallow, per_tank_cohorts = hp["purge_days"], hp["fallow_days"], hp["cohorts_per_tank"]
    per_tank_l = tank_l / tanks
    cyc = cycle_days(feeding, stock_g, market_g, temp_for_day, do, gm, fmodel, species=fish)
    full = cyc + purge + fallow if cyc else None
    if fish_count_total:
        per_tank_count = max(1, round(fish_count_total / (tanks * per_tank_cohorts)))
    elif per_tank_cohorts == 1:
        per_tank_count = max(1, math.floor(limit_kg_m3 * per_tank_l / 1000.0 * 1000.0 / market_g))
    else:
        # Sequential rearing: the tank holds several age groups; the count per group keeps the tank's peak load at
        # the density limit (the move rule applied to the whole tank).
        path = weight_path(feeding, stock_g, cyc or 365, temp_for_day, do, gm, fmodel, species=fish)
        per_tank_count = max(1, math.floor(limit_kg_m3 * per_tank_l / peak_tank_load_g(path, purge, fallow,
                                                                                        per_tank_cohorts)))
    n_cohorts = tanks * per_tank_cohorts
    spacing = (full or 365) / n_cohorts
    if days is None:
        days = math.ceil(365 / full) * full if full and not start_from_scenario else 365
    per_year = 365.0 / days
    if start_from_scenario:
        fb = scenario["fish_batch"]
        cohorts = [{"count": fb["count"], "w": fb["average_weight_g"], "start": 0, "active": True, "stocked": 0}]
        warmup = 0
    else:
        cohorts = [{"count": per_tank_count, "w": stock_g, "start": round(i * spacing), "active": False,
                    "stocked": None} for i in range(n_cohorts)]
        warmup = warmup_days if warmup_days is not None else (full or 365) + 1
    bed_plants = plants_total / beds
    bed_offsets = [round(i * period / beds) for i in range(beds)]
    bed_mass = [0.0] * beds  # cut mass g per plant on each bed

    tan_per_g_feed, tan_basis = nitrification_model.tan_mg_per_g_feed(scenario["feeding"], scenario["nitrogen_model"])
    surfaces = nitrification_model.resolve_surfaces(scenario, plant["profile"])
    capacity = nitrification_model.capacity_g_tan_day(surfaces, nmodel, tan_per_g_feed,
                                                      nitrification_model.media_feed_loading_low_end())
    smod = nitrate_sinks.load_model()
    sinks_cfg = system.get("nitrate_sinks") or {}
    exchange = sinks_cfg.get("water_exchange_fraction_per_day")
    if exchange is None:
        exchange = smod["water_exchange"]["fraction_of_system_volume_per_day"]
    residual = nitrate_sinks.calibrated_residual_loss_fraction(smod, tan_per_g_feed, plant["profile"]) or 0.0
    raft_m2 = surfaces.get("raft_grow_area_m2") or 0.0
    anchor = plant["nitrate_anchor_mg_l"]

    tan, nitrate = water["tan_mg_L"], water["nitrate_mg_L"]
    nh3_n = nitrification_model.unionized_nh3(tan, ph, temp_for_day(0))["nh3_n_mg_L"]
    nh3 = 0.0
    tot = {k2: 0.0 for k2 in ("feed_g", "tan_g", "nitrified_g", "uptake_g", "residual_g", "exchange_g",
                               "fish_harvest_kg", "plant_harvest_kg", "fingerlings", "stocked_kg",
                               "deaths", "dead_kg", "harvested_fish", "event_days")}
    fish_harvests, plant_harvests, daily = [], [], []
    biomass_start = None
    peak = {"biomass_kg": -1.0}  # day of the largest fish load in the report (for aerator and backup sizing)
    for d in range(warmup + days):
        report = d >= warmup
        t = temp_for_day(d)
        if report and biomass_start is None:
            biomass_start = sum(c["count"] * c["w"] for c in cohorts if c["active"]) / 1000.0
        feed_g = 0.0
        tank_kg = [0.0] * tanks
        for i, c in enumerate(cohorts):
            if not c["active"] and d >= c["start"]:
                c.update(active=True, stocked=d, w=stock_g)
                if report:
                    tot["fingerlings"] += c["count"]
                    tot["stocked_kg"] += c["count"] * stock_g / 1000.0
            if not c["active"]:
                continue
            purging = c.get("purge_left", 0) > 0
            if purging:  # purge: no feed, weight held (no sourced weight loss), deaths still run
                c["purge_left"] -= 1
            else:
                pct = ration_pct(feeding, c["w"], t, do, nh3_n, fmodel, gm, fish)
                per_fish = c["w"] * pct / 100.0
                feed_g += per_fish * c["count"]
                c["w"] += fish_growth.fish_day(per_fish, c["w"], t, gm, do_mg_l=do, nh3_n_mg_l=nh3_n)["gain_g"]
            if mortality:
                fm = fish_mortality.day_deaths(fish, c["count"], c["w"], mortality, carry=c.get("carry", 0.0),
                                               nh3_n_mg_l=nh3_n, do_min_mg_l=do, temp_c=t, model=mmodel)
                c["count"] -= fm["deaths"]
                c["carry"] = fm["carry"]
                if report:
                    tot["deaths"] += fm["deaths"]
                    tot["dead_kg"] += fm["deaths"] * c["w"] / 1000.0
                    tot["event_days"] += 1 if fm["events"] else 0
            tank_kg[i % tanks] += c["count"] * c["w"] / 1000.0
            if start_from_scenario or c["w"] < market_g or (c.get("purge_left", 0) > 0):
                continue
            if purge and not purging:
                c["purge_left"] = purge  # market size today; purge from tomorrow, harvest on the last purge day
                continue
            kg = c["count"] * c["w"] / 1000.0
            if report:
                fish_harvests.append({"day": d - warmup + 1, "tank": i % tanks + 1, "cohort": i + 1, "kg": round(kg, 2),
                                      "fish": c["count"], "days_in_tank": d - c["stocked"] + 1})
                tot["fish_harvest_kg"] += kg
                tot["harvested_fish"] += c["count"]
            if fallow:  # tank (or cohort place) stays empty; restocked by the start rule above
                c.update(active=False, start=d + 1 + fallow, w=stock_g, count=per_tank_count, carry=0.0)
                continue
            if report:
                tot["fingerlings"] += per_tank_count
                tot["stocked_kg"] += per_tank_count * stock_g / 1000.0
            c.update(w=stock_g, stocked=d + 1, count=per_tank_count, carry=0.0)
        density_share = max(kg_t / (per_tank_l / 1000.0) / limit_kg_m3 for kg_t in tank_kg)

        # Plants: gain from yesterday's nitrate, as in the daily engine.
        n_score = 1.0 if not anchor else max(0.0, min(1.0, nitrate / anchor))
        uptake_g = 0.0
        for b in range(beds):
            age = (d - bed_offsets[b]) % period if d >= bed_offsets[b] else None
            if age is None:
                continue
            gain = calib["target_cut_mass_g_per_plant"] * growth_share(age, period, k) * n_score
            bed_mass[b] += gain
            uptake_g += gain * bed_plants * plant["n_per_g_fresh"]
            if age == period - 1:
                kg = bed_mass[b] * bed_plants / 1000.0
                if report:
                    plant_harvests.append({"day": d - warmup + 1, "bed": b + 1, "kg": round(kg, 2)})
                    tot["plant_harvest_kg"] += kg
                bed_mass[b] = 0.0

        tan_in = feed_g * tan_per_g_feed / 1000.0
        step = nitrification_model.step_day(
            tan_mg_l=tan, daily_tan_input_g=tan_in, capacity_g_day=capacity, water_volume_l=volume_l, pH=ph,
            water_temp_c=t, do_mg_l=do, maturity=system.get("biofilter_maturity", 1.0), model=nmodel,
            tan_saturation_mg_l=scenario["nitrogen_model"].get("tan_saturation_mg_L"))
        tan = step["new_tan_mg_L"]
        nitrified_mg_l = step["tan_removed_mg_L"]
        uptake_mg_l = min(uptake_g * 1000.0 / volume_l, nitrate + nitrified_mg_l)
        sink = nitrate_sinks.apply_sinks(nitrate_mg_l=nitrate, nitrified_mg_l=nitrified_mg_l,
                                         plant_uptake_mg_l=uptake_mg_l, exchange_fraction=exchange,
                                         residual_loss_fraction=residual)
        nitrate = sink["new_nitrate_mg_L"]
        chem = nitrification_model.unionized_nh3(tan, ph, t)
        nh3_n, nh3 = chem["nh3_n_mg_L"], chem["nh3_mg_L"]
        if not report:
            continue
        live = [(i % tanks + 1, c) for i, c in enumerate(cohorts) if c["active"]]
        load_kg = sum(c["count"] * c["w"] for _, c in live) / 1000.0
        if load_kg > peak["biomass_kg"]:
            peak = {"day": d - warmup + 1, "biomass_kg": round(load_kg, 3),
                    "cohorts": [{"tank": t, "tank_volume_l": round(per_tank_l, 1), "count": c["count"],
                                 "average_weight_g": round(c["w"], 2),
                                 "total_biomass_kg": round(c["count"] * c["w"] / 1000.0, 4)} for t, c in live]}
        g = volume_l / 1000.0
        tot["feed_g"] += feed_g
        tot["tan_g"] += tan_in
        tot["nitrified_g"] += nitrified_mg_l * g
        tot["uptake_g"] += uptake_mg_l * g
        tot["residual_g"] += sink["residual_loss_mg_L"] * g
        tot["exchange_g"] += sink["water_exchange_loss_mg_L"] * g
        daily.append({
            "day": d - warmup + 1, "water_temp_c": round(t, 2), "feed_g": round(feed_g, 1),
            "feed_ratio_g_m2_day": round(feed_g / raft_m2, 2) if raft_m2 else None,
            "tan_in_g": round(tan_in, 3), "plant_n_demand_g": round(uptake_g, 3),
            "load_to_capacity": step["load_to_effective_capacity_ratio"],
            "tan_mg_L": round(tan, 3), "nh3_n_mg_L": round(nh3_n, 4), "nh3_mg_L": round(nh3, 4), "nitrate_n_mg_L": round(nitrate, 2),
            "nitrate_score": round(n_score, 3), "fish_biomass_kg": round(sum(c["count"] * c["w"] for c in cohorts
                                                                              if c["active"]) / 1000.0, 2),
            "density_share_of_limit": round(density_share, 3),
        })

    biomass_end = sum(c["count"] * c["w"] for c in cohorts if c["active"]) / 1000.0
    fish_gain_kg = tot["fish_harvest_kg"] + biomass_end - (biomass_start or 0.0) - tot["stocked_kg"]
    band = feed_ratio_band(plant["plant_key"])
    ratios = [x["feed_ratio_g_m2_day"] for x in daily if x["feed_ratio_g_m2_day"] is not None]
    return {
        "estimate_status": "scenario_estimate",
        "label": LABEL,
        "inputs": {
            "feeding": feeding, "fish_tanks": tanks, "plant_beds": beds, "uptake_shape": uptake_shape,
            "uptake_shape_exponent_k": k, "stock_g": stock_g, "market_g": market_g, "density_context": context,
            "density_limit_kg_m3": limit_kg_m3, "fish_per_tank": per_tank_count if not start_from_scenario else None,
            "fish_tank_volume_l": tank_l, "water_volume_l": volume_l, "raft_area_m2": raft_m2,
            "plants": plants_total, "growing_period_days": period, "pH": ph, "do_mg_L": do,
            "tan_mg_per_g_feed": round(tan_per_g_feed, 2), "tan_basis": tan_basis,
            "biofilter_capacity_g_tan_day": round(capacity, 2), "residual_loss_fraction": round(residual, 4),
            "water_exchange_fraction_per_day": exchange, "nitrate_anchor_mg_L": anchor,
            "warmup_days": warmup, "report_days": days, "harvest_options": hp,
        },
        "per_year_scale": round(per_year, 4),
        "fish": {
            "cycle_days_stock_to_market": cyc,
            "cycles_per_year_per_tank": round(365.0 / cyc, 2) if cyc else 0.0,
            "full_cycle_days": full,
            "harvest_interval_days": round(full / n_cohorts, 1) if full else None,
            "harvests": fish_harvests,
            "harvest_kg_per_year": round(tot["fish_harvest_kg"] * per_year, 1),
            "biomass_gain_kg_per_year": round(fish_gain_kg * per_year, 1),
            "feed_kg_per_year": round(tot["feed_g"] / 1000.0 * per_year, 1),
            "feed_per_kg_gain": round(tot["feed_g"] / 1000.0 / fish_gain_kg, 2) if fish_gain_kg > 0 else None,
            "fingerlings_per_year": round(tot["fingerlings"] * per_year, 1),
            "mortality_case": mortality,
            "deaths_per_year": round(tot["deaths"] * per_year, 1),
            "dead_kg_per_year": round(tot["dead_kg"] * per_year, 2),
            "lethal_event_tank_days": int(tot["event_days"]),
            "harvested_fish_per_year": round(tot["harvested_fish"] * per_year, 1),
            "max_density_share_of_limit": max((x["density_share_of_limit"] for x in daily), default=None),
            "peak_load": peak if daily else None,
        },
        "plants": {
            "harvests": len(plant_harvests),
            "harvest_kg_per_year": round(tot["plant_harvest_kg"] * per_year, 1),
            "harvest_kg_per_m2_year": round(tot["plant_harvest_kg"] * per_year / raft_m2, 2) if raft_m2 else None,
            "anchor_kg_per_m2_year": round(calib["yield_anchor_kg_m2_per_harvest"] * 365 / period, 2),
            "mean_nitrate_score": round(sum(x["nitrate_score"] for x in daily) / len(daily), 3) if daily else None,
            "share_of_days_nitrate_below_anchor": round(sum(1 for x in daily if x["nitrate_score"] < 1.0) / len(daily), 3)
            if daily else None,
        },
        "nitrogen_g_per_year": {key: round(tot[key] * per_year, 1) for key in
                                ("tan_g", "nitrified_g", "uptake_g", "residual_g", "exchange_g")},
        "plant_uptake_share_of_tan": round(tot["uptake_g"] / tot["tan_g"], 3) if tot["tan_g"] else None,
        "water": {
            "max_tan_mg_L": max((x["tan_mg_L"] for x in daily), default=None),
            "max_nh3_n_mg_L": max((x["nh3_n_mg_L"] for x in daily), default=None),
            "max_nh3_mg_L": max((x["nh3_mg_L"] for x in daily), default=None),
            "min_nitrate_n_mg_L": min((x["nitrate_n_mg_L"] for x in daily), default=None),
            "max_nitrate_n_mg_L": max((x["nitrate_n_mg_L"] for x in daily), default=None),
            "max_load_to_capacity": max((x["load_to_capacity"] or 0.0 for x in daily), default=None),
            "share_of_days_load_over_capacity": round(sum(1 for x in daily if (x["load_to_capacity"] or 0.0) >= 1.0)
                                                      / len(daily), 3) if daily else None,
        },
        "feed_ratio": {
            "min_g_m2_day": min(ratios, default=None), "mean_g_m2_day": round(sum(ratios) / len(ratios), 1)
            if ratios else None, "max_g_m2_day": max(ratios, default=None),
            "uvi_design_band": {"low": band["low"], "high": band["high"], "source_ids": band.get("source_ids")}
            if band else None,
            "raft_capacity_g_m2_day": next(a["value"] for a in nmodel["capacity_anchors"]
                                           if a["parameter"] == "raft_waste_treatment_capacity_feed_equivalent"),
        },
        "daily": daily,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--scenario", required=True)
    ap.add_argument("--feeding", default="plan", help="'plan' or a fixed %% of body weight, e.g. 1.0")
    ap.add_argument("--tanks", type=int, default=1)
    ap.add_argument("--beds", type=int, default=1)
    ap.add_argument("--shape", default="even", choices=["even", "size_driven"])
    a = ap.parse_args(argv)
    feeding = ({"source": "feeding_schedule"} if a.feeding == "plan"
               else {"source": "fixed_pct", "pct_body_weight": float(a.feeding)})
    scen = json.loads((PROJECT_ROOT / a.scenario).read_text(encoding="utf-8"))
    res = run(scen, feeding, tanks=a.tanks, beds=a.beds, uptake_shape=a.shape)
    res.pop("daily")
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
