"""Pump and aerator sizing, on/off control and an hourly dissolved-oxygen balance (candidate model).

Canon: data/knowledge/models/motor_control_models.json. It reuses the Batch 013 oxygen model
(src/oxygen_aeration.py) and the draft pump turnover target (pump_aeration_models.json). Parts and
their rated watts come from the component catalog, picked by region or by component id, so the
model has no market of its own.

    size_pump(...)       pumps = ceil(turnover volume / turnover time / rated flow)
    size_aerator(...)    units = ceil(peak O2 rate / transfer per unit at the DO target)
    fish_o2_kg_day(...)  fish respiration from the size-by-temperature table (src/fish_stages.py)
    design_point(...)    the harvest load the aerator is sized for
    simulate_do_day(...) DO step by step over 24 h with the on/off rules
    step_day(scenario, feed_kg_day)   the daily-engine hook (scenario["motor_control"])

Scenario estimate, not validated. Not aeration adequacy, oxygen-transfer capacity, total oxygen
demand or fish safety. Motor watts are rated part power, not measured power.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import fish_growth
import fish_stages
import oxygen_aeration as oa

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "motor_control_models.json"
PUMP_MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "pump_aeration_models.json"
CATALOG_PATH = PROJECT_ROOT / "data" / "catalog" / "components_v0.json"
SPECIES_DIR = PROJECT_ROOT / "data" / "simulation" / "species" / "fish"
MODEL_ID = "motor_control_v0"
LABEL = "Scenario estimate, not validated."
STEP_H = 0.1
PUMP_MODES = ("continuous", "off_at_night")
AERATOR_MODES = ("continuous", "do_band", "off_at_night")


def _records(path: Path) -> dict[str, dict]:
    return {r["model_id"]: r for r in json.loads(path.read_text(encoding="utf-8"))["records"]}


def load_models() -> dict[str, dict]:
    return {"motor": _records(MODEL_PATH), "pump": _records(PUMP_MODEL_PATH), "oxygen": oa.load_models(),
            "stages": fish_stages.load_model()}


def load_catalog(path: Path = CATALOG_PATH) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))["components"]


def _watts(part: dict) -> float:
    p = part["energy"]["power_w_per_unit"]
    return (float(p["low"]) + float(p["high"])) / 2


def _part_row(part: dict, units: int) -> dict:
    return {"component_id": part["component_id"], "name": part["name"], "units": units,
            "rated_w_per_unit": _watts(part), "rated_w_total": round(_watts(part) * units, 1),
            "capacity_per_unit": part["sizing"]["capacity_per_unit"]}


def _candidates(catalog: list[dict], role: str, region: str | None, component_id: str | None) -> list[dict]:
    if component_id:
        parts = [c for c in catalog if c["component_id"] == component_id]
        if not parts:
            raise ValueError(f"unknown component: {component_id}")
        return parts
    parts = [c for c in catalog if c.get("role") == role and (region is None or c.get("region") == region)]
    if not parts:
        raise ValueError(f"no {role} part in the catalog for region {region!r}")
    return parts


def turnover_time_h(models: dict) -> float:
    targets = models["pump"]["pump_turnover_targets"]["targets"]
    return float(next(t["value"] for t in targets if t["parameter"] == "rearing_tank_design_target"))


def size_pump(turnover_volume_l: float, region: str | None = None, component_id: str | None = None,
              head_m: float | None = None, models: dict | None = None, catalog: list[dict] | None = None) -> dict:
    """Pick the catalog pump (by region or id) with the lowest total rated watts that meets the turnover flow."""
    models, catalog = models or load_models(), catalog or load_catalog()
    t_h = turnover_time_h(models)
    flow = turnover_volume_l / t_h
    best = min(((p, max(1, math.ceil(flow / p["sizing"]["capacity_per_unit"])))
                for p in _candidates(catalog, "water_pump", region, component_id)),
               key=lambda pu: (_watts(pu[0]) * pu[1], pu[0]["component_id"]))
    row = _part_row(*best)
    out = {"required_flow_lph": round(flow, 1), "turnover_time_h": t_h, "turnover_volume_l": turnover_volume_l,
           "part": row, "rated_flow_lph_total": row["capacity_per_unit"] * row["units"], "head_m": head_m,
           "hydraulic_power_w": None, "implied_wire_to_water_efficiency": None,
           "gaps": list(models["motor"]["pump_flow_from_turnover"]["gaps"])}
    if head_m is not None:
        hyd = 1000.0 * 9.81 * (flow / 1000.0 / 3600.0) * float(head_m)
        out["hydraulic_power_w"] = round(hyd, 2)
        out["implied_wire_to_water_efficiency"] = round(hyd / row["rated_w_total"], 4)
    return out


def _transfer_kg_h_per_kw(t_c: float, do_mg_l: float, p_atm: float, case: str, models: dict) -> float:
    """Delivered kg O2 per hour per rated kW at a tank DO (0 at or above beta x saturation)."""
    ox = models["oxygen"]
    prm = ox["aerator_field_transfer"]["parameters"]
    if case == "mid":
        sae = (float(prm["sae_kg_o2_per_kwh"]["low"]) + float(prm["sae_kg_o2_per_kwh"]["high"])) / 2
        alpha, beta = prm["alpha"]["mean"], prm["beta"]["mean"]
    else:
        sae, alpha, beta = float(prm["sae_kg_o2_per_kwh"]["low"]), prm["alpha"]["low"], prm["beta"]["low"]
    return sae * oa.field_factor(t_c, do_mg_l, p_atm, alpha, beta, ox)


def size_aerator(feed_kg_day: float, water_temp_c: float, do_target_mg_l: float, pressure_atm: float,
                 region: str | None = None, component_id: str | None = None, protein_fraction: float | None = None,
                 models: dict | None = None, catalog: list[dict] | None = None,
                 fish_o2_kg_day: float | None = None) -> dict:
    """Pick the catalog air pump or blower with the lowest total rated watts that meets the peak O2 rate.
    With fish_o2_kg_day (size table), it replaces the feed-based fish term; bacteria stay per kg feed."""
    models, catalog = models or load_models(), catalog or load_catalog()
    peak = models["motor"]["aerator_sizing_from_demand"]["inputs"]["peak_factor"]["value"]
    demand = oa.oxygen_demand_kg_per_kg_feed(protein_fraction, models["oxygen"])
    fish = feed_kg_day * demand["split"]["fish"]["high"] if fish_o2_kg_day is None else fish_o2_kg_day
    bacteria = feed_kg_day * (demand["high"] - demand["split"]["fish"]["high"])
    need = (fish + bacteria) * peak / 24.0
    per_kw = _transfer_kg_h_per_kw(water_temp_c, do_target_mg_l, pressure_atm, "low_efficiency", models)

    def units(p):
        per_unit = per_kw * _watts(p) / 1000.0
        return max(1, math.ceil(need / per_unit)) if per_unit > 0 else None

    options = [(p, units(p)) for p in _candidates(catalog, "aeration", region, component_id)]
    options = [o for o in options if o[1] is not None]
    if not options:
        raise ValueError("DO target is at or above saturation: no aerator can reach it")
    best = min(options, key=lambda pu: (_watts(pu[0]) * pu[1], pu[0]["component_id"]))
    row = _part_row(*best)
    return {"design_o2_kg_h": round(need, 5), "peak_factor": peak, "do_target_mg_l": do_target_mg_l,
            "fish_o2_basis": "per kg feed (high end)" if fish_o2_kg_day is None else "fish size table",
            "transfer_kg_h_per_rated_kw_at_target": round(per_kw, 5),
            "capacity_kg_h_at_target": round(per_kw * row["rated_w_total"] / 1000.0, 5), "part": row}


def _in_night(hour: float, night: list | None) -> bool:
    if not night:
        return False
    start, end = float(night[0]), float(night[1])
    return (start <= hour < end) if start < end else (hour >= start or hour < end)


def simulate_do_day(do_start: float, feed_kg_day: float, water_temp_c: float, pressure_atm: float,
                    system_volume_l: float, fish_tank_volume_l: float, aerator_kw: float,
                    pump_mode: str = "continuous", aerator_mode: str = "continuous", night_hours: list | None = None,
                    band: tuple[float, float] | None = None, case: str = "mid", aerator_on: bool = True,
                    protein_fraction: float | None = None, models: dict | None = None,
                    fish_o2_kg_day: float | None = None, cuts: list | None = None) -> dict:
    """Step DO through one day (0-24 h). Returns hourly DO, on-hours and the end state.
    With fish_o2_kg_day (size table), it replaces the feed-based fish term in both cases.
    cuts: power-cut windows [(start_h, end_h, backup_aerator_kw)]: the pump stops and the aerator runs at
    backup_aerator_kw (0 = no air) inside the window (src/power_cut.py)."""
    models = models or load_models()
    if pump_mode not in PUMP_MODES or aerator_mode not in AERATOR_MODES:
        raise ValueError(f"unknown mode: pump {pump_mode!r}, aerator {aerator_mode!r}")
    if (pump_mode == "off_at_night" or aerator_mode == "off_at_night") and not night_hours:
        raise ValueError("off_at_night needs night_hours [start, end]")
    demand = oa.oxygen_demand_kg_per_kg_feed(protein_fraction, models["oxygen"])
    pick = (lambda r: (r["low"] + r["high"]) / 2) if case == "mid" else (lambda r: r["high"])
    use_fish = (feed_kg_day * pick(demand["split"]["fish"]) if fish_o2_kg_day is None else fish_o2_kg_day) / 24.0
    use_all = use_fish + feed_kg_day * (pick(demand) - pick(demand["split"]["fish"])) / 24.0
    sat = oa.do_saturation_mg_l(water_temp_c, pressure_atm, models["oxygen"])
    on_below, off_above = band or (None, None)
    do, on = min(max(do_start, 0.0), sat), aerator_on
    steps = round(24 / STEP_H)
    hourly, pump_h, aer_h, below = [], 0.0, 0.0, {}
    flags = models["motor"]["motor_on_off_rules"]["do_flags_mg_L"]
    below = {k: 0.0 for k in flags}
    do_min, do_sum = do, 0.0
    for i in range(steps):
        hour = i * STEP_H
        pump_on = not (pump_mode == "off_at_night" and _in_night(hour, night_hours))
        if aerator_mode == "continuous":
            on = True
        elif aerator_mode == "off_at_night":
            on = not _in_night(hour, night_hours)
        else:  # do_band: hysteresis on the DO at the start of the step
            if do < on_below:
                on = True
            elif do > off_above:
                on = False
        cut = next((c for c in cuts or () if _in_night(hour, c[:2])), None)
        kw = aerator_kw
        if cut:
            pump_on, on, kw = False, cut[2] > 0, cut[2]
        volume, use = (system_volume_l, use_all) if pump_on else (fish_tank_volume_l, use_fish)
        add = kw * _transfer_kg_h_per_kw(water_temp_c, do, pressure_atm, case, models) if on else 0.0
        do = min(max(do + (add - use) * 1e6 / volume * STEP_H, 0.0), sat)
        pump_h += STEP_H if pump_on else 0.0
        aer_h += STEP_H if on else 0.0
        for k, f in flags.items():
            below[k] += STEP_H if do < f["value"] else 0.0
        do_min, do_sum = min(do_min, do), do_sum + do
        if round((i + 1) * STEP_H, 6) % 1 == 0:
            hourly.append(round(do, 3))
    return {"case": case, "do_start_mg_L": round(do_start, 3), "do_end_mg_L": round(do, 3),
            "do_min_mg_L": round(do_min, 3), "do_mean_mg_L": round(do_sum / steps, 3),
            "do_saturation_mg_L": round(sat, 3), "hourly_do_mg_L": hourly,
            "pump_on_hours": round(pump_h, 2), "aerator_on_hours": round(aer_h, 2),
            "aerator_on_at_end": on, "hours_below_mg_L": {k: round(v, 2) for k, v in below.items()},
            "o2_use_kg_day_pump_on": round(use_all * 24, 5)}


def fish_o2_kg_day(species: str, cohorts: list[dict], temp_c: float, models: dict | None = None) -> dict | None:
    """Fish respiration (kg O2/day) summed over the cohorts, from the size-by-temperature table.
    None when the species has no table (carp, Batch 036 B4): the caller keeps the per-feed fish term."""
    models = models or load_models()
    try:
        rows = [(c, fish_stages.oxygen_use(species, float(c["average_weight_g"]), temp_c, models["stages"])) for c in cohorts]
    except KeyError:
        return None
    if any(r["mg_per_kg_h"] is None for _, r in rows):
        return None
    kg = sum(r["mg_per_kg_h"] * float(c["total_biomass_kg"]) * 24.0 / 1e6 for c, r in rows)
    return {"kg_day": round(kg, 5), "mg_per_kg_h": [r["mg_per_kg_h"] for _, r in rows],
            "in_measured_range": all(r["in_measured_range"] for _, r in rows), "fact_ids": rows[0][1]["fact_ids"]}


def meal_peak(fish_kg_day: float, meals_per_day: int, models: dict) -> dict:
    """Fish O2 at the meal peak (kg/h) = daily mean x (max / mean) for the listed feeding frequency at
    or just below meals_per_day (FST_0016). Report only: the hourly DO balance stays even."""
    check = models["motor"]["fish_o2_by_size"]["inputs"]["meal_peak_check"]
    rows = sorted(check["by_meals_per_day"], key=lambda r: r["meals_per_day"])
    row = next((r for r in reversed(rows) if r["meals_per_day"] <= meals_per_day), rows[0])
    ratio = row["max_mg_per_kg_h"] / row["mean_mg_per_kg_h"]
    return {"meals_per_day": meals_per_day, "table_meals_per_day": row["meals_per_day"], "peak_to_mean": round(ratio, 3),
            "fish_o2_peak_kg_h": round(fish_kg_day / 24.0 * ratio, 5), "fact_ids": check["fact_ids"]}


def design_point(scenario: dict, cfg: dict, models: dict) -> dict | None:
    """The harvest load: all fish at the design weight, capped at the tank's density limit (the move rule
    splits the tank there). Design weight = motor_control.design_weight_g, else the market size for
    motor_control.market_channel (default small_scale_aquaponics). None when the species has no stage data."""
    batch, stages = scenario["fish_batch"], models["stages"]
    species = batch["species_id"]
    cohorts = batch.get("cohorts") or [batch]
    try:
        spec = fish_stages.species_entry(species, stages)
        limit = fish_stages.density_limit(species, fish_stages.density_context(scenario, stages), stages)
    except KeyError:
        return None
    if cfg.get("design_weight_g"):
        weight, basis = float(cfg["design_weight_g"]), "scenario design_weight_g"
    else:
        channel = cfg.get("market_channel", "small_scale_aquaponics")
        size = spec["market_size_g_by_channel"][channel]
        weight, basis = float(size.get("typical", size["high"])), f"market size, {channel}"
    weight = max(weight, *(float(c["average_weight_g"]) for c in cohorts))
    count = sum(int(c["count"]) for c in cohorts)
    cap = float(limit["high"]) * float(scenario["system"]["fish_tank_volume_l"]) / 1000.0
    biomass = min(count * weight / 1000.0, cap)
    profile = SPECIES_DIR / (species.replace("fish_", "", 1) + ".json")
    feed = None
    if profile.exists():
        growth = json.loads(profile.read_text(encoding="utf-8")).get("growth_feed_model")
        if growth:
            feed = round(biomass * fish_growth.feeding_rate_pct(weight, growth) / 100.0, 4)
    return {"weight_g": weight, "weight_basis": basis, "fish_count": count, "biomass_kg": round(biomass, 3),
            "density_cap_kg": round(cap, 3), "capped": count * weight / 1000.0 > cap, "feed_kg_day": feed,
            "feed_basis": "SRAC 282 band midpoint at the design weight (species profile)" if feed is not None else None}


def _meal_peak_check(fish: dict, scenario: dict, mid: dict, sizing: dict, models: dict) -> dict:
    """Today's O2 use at the meal peak against the aerator's capacity at the DO target (report only)."""
    meals = int(scenario["feeding"].get("feedings_per_day") or 1)
    peak = meal_peak(fish["kg_day"], meals, models)
    bacteria_kg_h = mid["o2_use_kg_day_pump_on"] / 24.0 - fish["kg_day"] / 24.0
    use = peak["fish_o2_peak_kg_h"] + bacteria_kg_h
    capacity = sizing["aerator"]["capacity_kg_h_at_target"]
    return {**peak, "o2_use_at_meal_peak_kg_h": round(use, 5), "aerator_capacity_kg_h_at_target": capacity,
            "peak_within_capacity": use <= capacity,
            "label": "Report only: the hourly DO balance spreads use evenly. Not aeration adequacy or fish safety."}


def _power_cut_windows(scenario: dict, sizing: dict, models: dict) -> dict | None:
    """Tonight's power cut from motor_control.power_cut {hours, start_hour, backup}: the backup runs first,
    then the air stops. backup: none | battery (one battery set) | generator. Start default: night start."""
    cfg = scenario["motor_control"]
    spec = cfg.get("power_cut") or {}
    hours = float(spec.get("hours") or 0.0)
    if hours <= 0:
        return None
    import power_cut  # power_cut imports this module
    start = float(spec.get("start_hour", (cfg.get("night_hours") or [22.0])[0])) % 24
    kind = spec.get("backup", "none")
    plan = power_cut.backup_plan(scenario, sizing, models)
    load = plan["backup_load_w"] if plan else sizing["aerator"]["part"]["rated_w_total"]
    covered = min(hours, power_cut.backup_hours(kind, load, cfg.get("region") or "netherlands"))
    if kind == "generator":
        load = sizing["aerator"]["part"]["rated_w_total"]
    dark = hours - covered
    windows = []
    if covered > 0:
        windows.append([start, (start + covered) % 24, load / 1000.0])
    if dark > 0:
        windows.append([(start + covered) % 24, (start + hours) % 24, 0.0])
    return {"hours": hours, "start_hour": start, "backup": kind, "backup_load_w": load, "backup_hours": round(covered, 2),
            "hours_without_air": round(dark, 2), "windows": windows, "backup_plan": plan, "label": power_cut.LABEL}


def _power_cut_tanks(scenario: dict, cut: dict, mid: dict, models: dict) -> dict:
    """Each fish tank alone after the air stops (rest case: a night cut): DO at the start of the dark hours
    from today's hourly DO, minutes to each flag and the lowest DO in the fullest tank."""
    import power_cut
    hourly = mid["hourly_do_mg_L"]
    dark_start = int((cut["start_hour"] + cut["backup_hours"]) % 24)
    do0 = hourly[dark_start - 1] if dark_start > 0 else mid["do_start_mg_L"]
    unit = power_cut.unit_check(scenario, do0, models)
    if unit is None:
        return {"worst_tank": {"lowest_do_mg_L": mid["do_min_mg_L"], "basis": "no O2 table for this species"}}
    worst = unit["tanks"][0]
    rest = worst["cases"]["rest"]
    lowest = power_cut.lowest_do(do0, rest["drop_mg_l_h"], cut["hours_without_air"])
    return {"worst_tank": {"tank": worst["tank"], "weight_g": worst["weight_g"], "density_kg_m3": worst["density_kg_m3"],
                           "do_start_mg_L": worst["do_start_mg_L"], "drop_mg_l_h": rest["drop_mg_l_h"],
                           "minutes_to": rest["minutes_to"], "minutes_to_after_meal": worst["cases"]["after_meal"]["minutes_to"],
                           "lowest_do_mg_L": lowest if cut["hours_without_air"] > 0 else worst["do_start_mg_L"]},
            "tanks": unit["tanks"]}


def step_day(scenario: dict, feed_kg_day: float, models: dict | None = None, catalog: list[dict] | None = None) -> dict:
    """Daily-engine hook. Sizes the motors once, runs today's DO (mid and high demand), updates
    water_state DO (daily mean, used by fish growth tomorrow) and the equipment pump and aerator
    watts and hours (used for daily energy). Returns the day summary for derived.motors."""
    models = models or load_models()
    cfg = scenario["motor_control"]
    system, water = scenario["system"], scenario["water_state"]
    state = cfg.setdefault("state", {})
    t_c = float(water["water_temperature_c"])
    p_atm = oa.pressure_atm_from_elevation(float(cfg.get("elevation_m") or 0.0), models["oxygen"])
    rule = next(r for r in models["motor"]["motor_on_off_rules"]["rules"] if r.get("mode") == "do_band")
    band = (float(cfg.get("on_below_mg_L", rule["default_on_below_mg_L"]["value"])),
            float(cfg.get("off_above_mg_L", rule["default_off_above_mg_L"]["value"])))
    if "sizing" not in state:
        # Size once, on the first day's feed: the farm buys its motors at the start.
        # The aerator is sized for the harvest load (plan A, Ajit 2026-12-06), not for day 1.
        catalog = catalog or load_catalog()
        design = design_point(scenario, cfg, models)
        design_t = float(cfg.get("design_water_temp_c") or t_c)
        size_feed = float(cfg.get("design_feed_kg_day") or (design or {}).get("feed_kg_day") or feed_kg_day)
        design_fish = (fish_o2_kg_day(scenario["fish_batch"]["species_id"],
                                      [{"average_weight_g": design["weight_g"], "total_biomass_kg": design["biomass_kg"]}],
                                      design_t, models) if design else None)
        state["sizing"] = {
            "pump": size_pump(float(system["fish_tank_volume_l"]), cfg.get("region"), cfg.get("pump_component_id"),
                              cfg.get("head_m"), models, catalog),
            "aerator": size_aerator(size_feed, design_t, band[0], p_atm, cfg.get("region"), cfg.get("aerator_component_id"),
                                    scenario["feeding"].get("feed_protein_fraction"), models, catalog,
                                    fish_o2_kg_day=(design_fish or {}).get("kg_day")),
            "design_feed_kg_day": size_feed, "design_point": design, "design_water_temp_c": design_t,
            "design_fish_o2": design_fish,
        }
    sizing = state["sizing"]
    pump_part, aer_part = sizing["pump"]["part"], sizing["aerator"]["part"]
    do_start = float(state.get("do_mg_L", water["dissolved_oxygen_mg_L"]))
    batch = scenario["fish_batch"]
    fish = fish_o2_kg_day(batch["species_id"], batch.get("cohorts") or [batch], t_c, models)
    common = dict(feed_kg_day=feed_kg_day, water_temp_c=t_c, pressure_atm=p_atm,
                  system_volume_l=float(system["water_volume_l"]), fish_tank_volume_l=float(system["fish_tank_volume_l"]),
                  aerator_kw=aer_part["rated_w_total"] / 1000.0, pump_mode=cfg.get("pump_mode", "continuous"),
                  aerator_mode=cfg.get("aerator_mode", "continuous"), night_hours=cfg.get("night_hours"), band=band,
                  aerator_on=state.get("aerator_on", True), protein_fraction=scenario["feeding"].get("feed_protein_fraction"),
                  models=models, fish_o2_kg_day=(fish or {}).get("kg_day"))
    cut = _power_cut_windows(scenario, sizing, models)
    if cut:
        common["cuts"] = cut["windows"]
    mid = simulate_do_day(do_start, case="mid", **common)
    high = simulate_do_day(float(state.get("do_mg_L_high", do_start)), case="high", **common)
    if cut:
        cut.update(_power_cut_tanks(scenario, cut, mid, models))
        mid["do_min_mg_L"] = min(mid["do_min_mg_L"], cut["worst_tank"]["lowest_do_mg_L"])
    state.update({"do_mg_L": mid["do_end_mg_L"], "do_mg_L_high": high["do_end_mg_L"], "aerator_on": mid["aerator_on_at_end"]})
    water["dissolved_oxygen_mg_L"] = mid["do_mean_mg_L"]
    water["dissolved_oxygen_min_mg_L"] = mid["do_min_mg_L"]
    eq = scenario["equipment"]
    eq.update({"pump_power_w": pump_part["rated_w_total"], "pump_hours_per_day": mid["pump_on_hours"],
               "aerator_power_w": aer_part["rated_w_total"], "aerator_hours_per_day": mid["aerator_on_hours"]})
    pump_kwh = pump_part["rated_w_total"] * mid["pump_on_hours"] / 1000.0
    aer_kwh = aer_part["rated_w_total"] * mid["aerator_on_hours"] / 1000.0
    return {
        "model_basis": f"{MODEL_ID} (candidate): hourly DO balance with {cfg.get('aerator_mode', 'continuous')} aerator "
                       f"and {cfg.get('pump_mode', 'continuous')} pump; catalog rated watts x on-hours",
        "label": LABEL, "pump_mode": common["pump_mode"], "aerator_mode": common["aerator_mode"],
        "night_hours": common["night_hours"], "do_band_mg_L": list(band) if common["aerator_mode"] == "do_band" else None,
        "sizing": sizing, "mid": mid,
        "fish_o2": {**fish, "basis": "fish size table (FST_0009, Kim & Jo 1999)",
                    "kg_per_kg_feed": round(fish["kg_day"] / feed_kg_day, 3) if feed_kg_day > 0 else None}
        if fish else {"basis": "per kg feed (no size table for this species)"},
        "meal_peak_check": _meal_peak_check(fish, scenario, mid, sizing, models) if fish else None,
        "high_demand": {k: high[k] for k in ("do_min_mg_L", "do_mean_mg_L", "aerator_on_hours", "hours_below_mg_L")},
        "power_cut": cut,
        "pump_kwh": round(pump_kwh, 3), "aerator_kwh": round(aer_kwh, 3), "motor_kwh": round(pump_kwh + aer_kwh, 3),
        "not_included": models["motor"]["hourly_do_balance"]["not_included"],
    }
