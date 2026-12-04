"""Pump and aerator sizing, on/off control and an hourly dissolved-oxygen balance (candidate model).

Canon: data/knowledge/models/motor_control_models.json. It reuses the Batch 013 oxygen model
(src/oxygen_aeration.py) and the draft pump turnover target (pump_aeration_models.json). Parts and
their rated watts come from the component catalog, picked by region or by component id, so the
model has no market of its own.

    size_pump(...)       pumps = ceil(turnover volume / turnover time / rated flow)
    size_aerator(...)    units = ceil(peak O2 rate / transfer per unit at the DO target)
    simulate_do_day(...) DO step by step over 24 h with the on/off rules
    step_day(scenario, feed_kg_day)   the daily-engine hook (scenario["motor_control"])

Scenario estimate, not validated. Not aeration adequacy, oxygen-transfer capacity, total oxygen
demand or fish safety. Motor watts are rated part power, not measured power.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import oxygen_aeration as oa

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "motor_control_models.json"
PUMP_MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "pump_aeration_models.json"
CATALOG_PATH = PROJECT_ROOT / "data" / "catalog" / "components_v0.json"
MODEL_ID = "motor_control_v0"
LABEL = "Scenario estimate, not validated."
STEP_H = 0.1
PUMP_MODES = ("continuous", "off_at_night")
AERATOR_MODES = ("continuous", "do_band", "off_at_night")


def _records(path: Path) -> dict[str, dict]:
    return {r["model_id"]: r for r in json.loads(path.read_text(encoding="utf-8"))["records"]}


def load_models() -> dict[str, dict]:
    return {"motor": _records(MODEL_PATH), "pump": _records(PUMP_MODEL_PATH), "oxygen": oa.load_models()}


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
                 models: dict | None = None, catalog: list[dict] | None = None) -> dict:
    """Pick the catalog air pump or blower with the lowest total rated watts that meets the peak O2 rate."""
    models, catalog = models or load_models(), catalog or load_catalog()
    peak = models["motor"]["aerator_sizing_from_demand"]["inputs"]["peak_factor"]["value"]
    demand = oa.oxygen_demand_kg_per_kg_feed(protein_fraction, models["oxygen"])
    need = feed_kg_day * demand["high"] * peak / 24.0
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
                    protein_fraction: float | None = None, models: dict | None = None) -> dict:
    """Step DO through one day (0-24 h). Returns hourly DO, on-hours and the end state."""
    models = models or load_models()
    if pump_mode not in PUMP_MODES or aerator_mode not in AERATOR_MODES:
        raise ValueError(f"unknown mode: pump {pump_mode!r}, aerator {aerator_mode!r}")
    if (pump_mode == "off_at_night" or aerator_mode == "off_at_night") and not night_hours:
        raise ValueError("off_at_night needs night_hours [start, end]")
    demand = oa.oxygen_demand_kg_per_kg_feed(protein_fraction, models["oxygen"])
    pick = (lambda r: (r["low"] + r["high"]) / 2) if case == "mid" else (lambda r: r["high"])
    use_all = feed_kg_day * pick(demand) / 24.0
    use_fish = feed_kg_day * pick(demand["split"]["fish"]) / 24.0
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
        volume, use = (system_volume_l, use_all) if pump_on else (fish_tank_volume_l, use_fish)
        add = aerator_kw * _transfer_kg_h_per_kw(water_temp_c, do, pressure_atm, case, models) if on else 0.0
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
        catalog = catalog or load_catalog()
        size_feed = float(cfg.get("design_feed_kg_day") or feed_kg_day)
        state["sizing"] = {
            "pump": size_pump(float(system["fish_tank_volume_l"]), cfg.get("region"), cfg.get("pump_component_id"),
                              cfg.get("head_m"), models, catalog),
            "aerator": size_aerator(size_feed, t_c, band[0], p_atm, cfg.get("region"), cfg.get("aerator_component_id"),
                                    scenario["feeding"].get("feed_protein_fraction"), models, catalog),
            "design_feed_kg_day": size_feed,
        }
    sizing = state["sizing"]
    pump_part, aer_part = sizing["pump"]["part"], sizing["aerator"]["part"]
    do_start = float(state.get("do_mg_L", water["dissolved_oxygen_mg_L"]))
    common = dict(feed_kg_day=feed_kg_day, water_temp_c=t_c, pressure_atm=p_atm,
                  system_volume_l=float(system["water_volume_l"]), fish_tank_volume_l=float(system["fish_tank_volume_l"]),
                  aerator_kw=aer_part["rated_w_total"] / 1000.0, pump_mode=cfg.get("pump_mode", "continuous"),
                  aerator_mode=cfg.get("aerator_mode", "continuous"), night_hours=cfg.get("night_hours"), band=band,
                  aerator_on=state.get("aerator_on", True), protein_fraction=scenario["feeding"].get("feed_protein_fraction"),
                  models=models)
    mid = simulate_do_day(do_start, case="mid", **common)
    high = simulate_do_day(float(state.get("do_mg_L_high", do_start)), case="high", **common)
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
        "high_demand": {k: high[k] for k in ("do_min_mg_L", "do_mean_mg_L", "aerator_on_hours", "hours_below_mg_L")},
        "pump_kwh": round(pump_kwh, 3), "aerator_kwh": round(aer_kwh, 3), "motor_kwh": round(pump_kwh + aer_kwh, 3),
        "not_included": models["motor"]["hourly_do_balance"]["not_included"],
    }
