"""Fish survival time in a power cut, and the backup that keeps the air running (candidate model).

Canon: data/knowledge/models/power_cut_models.json (Approval Batch 050). With the pump and the aerator
off, each fish tank stands alone and DO falls at the fish O2 use of that tank. The fish O2 use comes
from the size-by-temperature table (src/fish_stages.py, FST_0009); the after_meal case multiplies it by
the meal peak ratio (FST_0016). Backup parts and prices come from the component catalog by region.

    drop_mg_l_h(...)        DO drop per hour in one tank
    minutes_to_flags(...)   minutes from the start DO to each DO flag
    tank_check(...)         one tank: start DO, drop and minutes, for both cases
    grid(...)               fish size x density x temperature x start DO x case
    unit_check(scenario)    every fish tank of a scenario (cohorts), worst tank first
    min_air_w(...)          rated aerator W that holds the hold DO against fish O2 use at rest
    backup_options(...)     hours covered and price of each catalog backup for a load, by region
    lowest_do(...)          DO at the end of an outage of H hours (floored at 0)

Scenario estimate, not validated. Not fish safety, not aeration adequacy.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import fish_stages
import motor_control
import oxygen_aeration as oa

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "power_cut_models.json"
CANDIDATES_PATH = PROJECT_ROOT / "data" / "catalog" / "candidates_batch_002_v0.jsonl"
LABEL = "Scenario estimate, not validated. Not fish safety."
CASES = ("rest", "after_meal")


def load_model(path: Path = MODEL_PATH) -> dict[str, dict]:
    return {r["model_id"]: r for r in json.loads(path.read_text(encoding="utf-8"))["records"]}


def load_parts(path: Path = CANDIDATES_PATH) -> dict[str, dict]:
    parts = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line) if line.strip() else {}
        if row.get("component_id"):
            parts[row["component_id"]] = row
    for p in motor_control.load_catalog():
        parts.setdefault(p["component_id"], p)
    return parts


def flags(models: dict) -> dict[str, float]:
    return {k: float(f["value"]) for k, f in models["motor"]["motor_on_off_rules"]["do_flags_mg_L"].items()}


def case_factor(case: str, models: dict) -> float:
    if case == "rest":
        return 1.0
    if case == "after_meal":
        return motor_control.meal_peak(24.0, 1, models)["peak_to_mean"]
    raise ValueError(f"unknown case: {case!r}")


def drop_mg_l_h(species: str, weight_g: float, density_kg_m3: float, temp_c: float, case: str, models: dict) -> dict | None:
    """DO drop in one still tank. None when the species has no O2 table (carp)."""
    use = fish_stages.oxygen_use(species, weight_g, temp_c, models["stages"])
    if use["mg_per_kg_h"] is None:
        return None
    rate = use["mg_per_kg_h"] * case_factor(case, models)
    return {"fish_o2_mg_per_kg_h": round(rate, 1), "drop_mg_l_h": round(rate * density_kg_m3 / 1000.0, 3),
            "in_measured_range": use["in_measured_range"], "fact_ids": use["fact_ids"]}


def minutes_to_flags(do_start: float, drop: float, flag_values: dict[str, float]) -> dict[str, float | None]:
    """Minutes from do_start to each flag at a constant drop. 0 when DO is already at or below the flag."""
    if drop <= 0:
        return {k: None for k in flag_values}
    return {k: round(max(0.0, do_start - v) / drop * 60.0, 1) for k, v in flag_values.items()}


def start_do(choice: str | float, temp_c: float, pressure_atm: float, models: dict, current: float | None = None) -> float:
    sat = oa.do_saturation_mg_l(temp_c, pressure_atm, models["oxygen"])
    if isinstance(choice, (int, float)):
        value = float(choice)
    elif choice == "saturation":
        value = sat
    elif choice == "do_band_low":
        rule = next(r for r in models["motor"]["motor_on_off_rules"]["rules"] if r.get("mode") == "do_band")
        value = float(rule["default_on_below_mg_L"]["value"])
    elif choice == "current":
        if current is None:
            raise ValueError("start 'current' needs the current DO")
        value = float(current)
    else:
        raise ValueError(f"unknown start DO: {choice!r}")
    return min(value, sat)


def tank_check(species: str, weight_g: float, density_kg_m3: float, temp_c: float, do_start: float,
               models: dict | None = None) -> dict | None:
    models = models or motor_control.load_models()
    fl = flags(models)
    out = {"weight_g": weight_g, "density_kg_m3": round(density_kg_m3, 2), "temp_c": temp_c,
           "do_start_mg_L": round(do_start, 2), "cases": {}}
    for case in CASES:
        d = drop_mg_l_h(species, weight_g, density_kg_m3, temp_c, case, models)
        if d is None:
            return None
        out["cases"][case] = {**d, "minutes_to": minutes_to_flags(do_start, d["drop_mg_l_h"], fl)}
    return out


def lowest_do(do_start: float, drop: float, hours: float) -> float:
    return round(max(0.0, do_start - drop * hours), 3)


def grid(species: str = "tilapia", weights=(50, 150, 300, 500), densities=(10, 20, 40, 60),
         temps=(20, 25, 28, 30), starts=("saturation", "do_band_low"), elevation_m: float = 0.0,
         models: dict | None = None) -> list[dict]:
    models = models or motor_control.load_models()
    p_atm = oa.pressure_atm_from_elevation(elevation_m, models["oxygen"])
    rows = []
    for t in temps:
        for s in starts:
            do0 = start_do(s, t, p_atm, models)
            for w in weights:
                for d in densities:
                    row = tank_check(species, w, d, t, do0, models)
                    if row:
                        rows.append({"start": s, **row})
    return rows


def unit_check(scenario: dict, start: str | float = "current", models: dict | None = None) -> dict | None:
    """Every fish tank of the scenario (fish_batch.cohorts, else the whole fish tank), worst tank first."""
    models = models or motor_control.load_models()
    batch, system = scenario["fish_batch"], scenario["system"]
    species = batch["species_id"].removeprefix("fish_")
    cohorts = batch.get("cohorts") or [{**batch, "tank": 1, "tank_volume_l": system["fish_tank_volume_l"]}]
    t_c = float(scenario["water_state"]["water_temperature_c"])
    cfg = scenario.get("motor_control") or {}
    p_atm = oa.pressure_atm_from_elevation(float(cfg.get("elevation_m") or 0.0), models["oxygen"])
    do0 = start_do(start, t_c, p_atm, models, scenario["water_state"].get("dissolved_oxygen_mg_L"))
    tanks = []
    for c in cohorts:
        vol = float(c.get("tank_volume_l") or system["fish_tank_volume_l"] / len(cohorts))
        row = tank_check(species, float(c["average_weight_g"]), float(c["total_biomass_kg"]) / vol * 1000.0, t_c, do0, models)
        if row is None:
            return None
        tanks.append({"tank": c.get("tank"), **row})
    tanks.sort(key=lambda r: -r["cases"]["rest"]["drop_mg_l_h"])
    return {"species": species, "water_temp_c": t_c, "pressure_atm": round(p_atm, 4), "tanks": tanks,
            "worst_tank": tanks[0]["tank"], "label": LABEL}


def min_air_w(fish_o2_kg_h: float, temp_c: float, pressure_atm: float, hold_do: float, models: dict,
              case: str = "low_efficiency") -> float | None:
    """Rated aerator W whose transfer at hold_do equals fish_o2_kg_h (same transfer case as the aerator sizing)."""
    per_kw = motor_control._transfer_kg_h_per_kw(temp_c, hold_do, pressure_atm, case, models)
    return round(fish_o2_kg_h / per_kw * 1000.0, 1) if per_kw > 0 else None


def _price(part: dict) -> dict:
    if "capex_per_unit" in part:
        c = part["capex_per_unit"]
        return {"low": c["low"], "high": c["high"], "basis": c.get("price_basis")}
    return {"low": part.get("capex_low"), "high": part.get("capex_high"), "basis": part.get("price_basis")}


def backup_options(load_w: float, region: str, hours=(1, 2, 4, 8), model: dict | None = None,
                   parts: dict | None = None) -> list[dict]:
    """Each catalog backup for the region: can it carry the load, hours per battery set, and price."""
    model, parts = model or load_model(), parts or load_parts()
    out = []
    for opt in model["backup_air_supply"]["inputs"]["options"]:
        if opt["region"] != region:
            continue
        row = {"option_id": opt["option_id"], "kind": opt["kind"], "currency_code": opt["currency_code"], "load_w": round(load_w, 1)}
        if opt["kind"] == "battery_inverter":
            eff = opt.get("inverter_efficiency")
            draw = load_w + (opt.get("inverter_no_load_w") or 0.0)
            usable = opt["battery_wh"] * (eff or 1.0)
            fits = load_w <= opt["inverter_continuous_w"]
            ids = opt.get("battery_component_ids") or opt.get("combo_component_ids")
            prices = [_price(parts[i]) for i in ids]
            batt = {"low": min(p["low"] for p in prices), "high": max(p["high"] for p in prices)}
            inv = _price(parts[opt["inverter_component_id"]]) if opt.get("inverter_component_id") else {"low": 0.0, "high": 0.0}
            per_set = round(usable / draw, 2) if fits else 0.0
            row.update({"inverter_fits_load": fits, "inverter_continuous_w": opt["inverter_continuous_w"],
                        "hours_per_battery": per_set, "upper_bound": eff is None,
                        "by_hours": [{"hours": h, "batteries": math.ceil(h / per_set) if per_set else None,
                                      "price": ({"low": round(math.ceil(h / per_set) * batt["low"] + inv["low"], 2),
                                                 "high": round(math.ceil(h / per_set) * batt["high"] + inv["high"], 2)}
                                                if per_set else None)} for h in hours],
                        "component_ids": ids + ([opt["inverter_component_id"]] if opt.get("inverter_component_id") else []),
                        "note": opt["usable_fraction_note"]})
        elif opt["kind"] == "ups":
            row.update({"inverter_fits_load": load_w <= opt["continuous_w"], "price": _price(parts[opt["component_id"]]),
                        "component_ids": [opt["component_id"]], "note": opt["runtime_note"]})
        else:
            prices = [_price(parts[i]) for i in opt["component_ids"]]
            cw = opt.get("continuous_w")
            row.update({"inverter_fits_load": None if cw is None else load_w <= cw, "hours": "any (with fuel)",
                        "price": {"low": min(p["low"] for p in prices), "high": max(p["high"] for p in prices)},
                        "component_ids": opt["component_ids"], "note": opt["note"]})
        out.append(row)
    return out


def backup_plan(scenario: dict, sizing: dict, models: dict | None = None, model: dict | None = None,
                parts: dict | None = None) -> dict | None:
    """Backup for the harvest load (the aerator design point): the fewest aerator units that hold the hold DO
    against fish O2 use at rest, and each catalog backup for that load. None when the species has no O2 table."""
    models, model = models or motor_control.load_models(), model or load_model()
    design, part = sizing.get("design_point"), sizing["aerator"]["part"]
    species = scenario["fish_batch"]["species_id"]
    if not design:
        return None
    t_c = float(sizing.get("design_water_temp_c") or scenario["water_state"]["water_temperature_c"])
    fish = motor_control.fish_o2_kg_day(species, [{"average_weight_g": design["weight_g"], "total_biomass_kg": design["biomass_kg"]}],
                                        t_c, models)
    if not fish:
        return None
    cfg = scenario.get("motor_control") or {}
    p_atm = oa.pressure_atm_from_elevation(float(cfg.get("elevation_m") or 0.0), models["oxygen"])
    hold = float(model["backup_air_supply"]["inputs"]["hold_do_mg_L"]["value"])
    need_w = min_air_w(fish["kg_day"] / 24.0, t_c, p_atm, hold, models)
    unit_w = float(part["rated_w_per_unit"])
    units = max(1, math.ceil(need_w / unit_w)) if need_w else part["units"]
    load = units * unit_w
    region = cfg.get("region") or part.get("region")
    options = backup_options(load, region, model=model, parts=parts)
    small = None
    if need_w and not any(o["kind"] == "battery_inverter" and o["inverter_fits_load"] for o in options):
        # No catalog air pump in this region is small enough for a battery inverter: show the battery at the
        # minimum air load, for a smaller air pump that the catalog does not have yet.
        small = {"load_w": need_w, "note": "No catalog air pump of this size in the region (a gap).",
                 "options": [o for o in backup_options(need_w, region, model=model, parts=parts) if o["kind"] == "battery_inverter"]}
    return {"design_point": design, "fish_o2_kg_h_rest": round(fish["kg_day"] / 24.0, 5), "hold_do_mg_L": hold,
            "min_air_rated_w": need_w, "aerator_part": part["name"], "aerator_unit_w": unit_w,
            "backup_units": units, "backup_load_w": load, "full_aerator_w": part["rated_w_total"],
            "region": region, "options": options, "at_min_air": small, "label": LABEL}


def backup_hours(kind: str, load_w: float, region: str, model: dict | None = None, parts: dict | None = None) -> float:
    """Hours of air one backup set gives (game use): battery = one battery set; generator = all; none = 0."""
    if kind == "none":
        return 0.0
    if kind == "generator":
        return math.inf
    opt = next((o for o in backup_options(load_w, region, (1,), model, parts) if o["kind"] == "battery_inverter"), None)
    return float(opt["hours_per_battery"]) if opt else 0.0


def run_spec(spec: dict) -> dict:
    """Run file block "power_cut" (runs/power_cut.json): the grid, and the starter-unit backup by site."""
    cfg = spec["power_cut"]
    models = motor_control.load_models()
    rows = grid(cfg.get("species", "tilapia"), cfg["weights_g"], cfg["densities_kg_m3"], cfg["water_temps_c"],
                cfg.get("starts", ["saturation", "do_band_low"]), float(cfg.get("elevation_m") or 0.0), models)
    backups = {}
    if cfg.get("starter_unit_sites"):
        import game_step  # only for the starter unit
        config = game_step.load_config()
        for site in cfg["starter_unit_sites"]:
            scenario = game_step.start(config["starts"][0]["start_id"], config, site)
            day = game_step.play_day(scenario, None, config)
            backups[site] = backup_plan(scenario, day["motors"]["sizing"], models)
    return {"estimate_status": "scenario_estimate", "label": LABEL, "model": "power_cut_models.json (candidate, Batch 050)",
            "flags_mg_L": flags(models), "grid": rows, "starter_unit_backup": backups}


def summary_lines(result: dict) -> list[str]:
    lines = ["POWER CUT: minutes to 3.5 / 0.8 mg/L (rest | after a meal), pump and aerator off"]
    for r in result["grid"]:
        c = r["cases"]
        lines.append(f"  {r['temp_c']:>4} C start {r['start']:<11} {r['weight_g']:>5} g {r['density_kg_m3']:>5} kg/m3: "
                     f"{c['rest']['minutes_to']['fish_chronic_growth_limit']:>6} / {c['rest']['minutes_to']['fish_short_survival']:>6}"
                     f"  | {c['after_meal']['minutes_to']['fish_chronic_growth_limit']:>6} / {c['after_meal']['minutes_to']['fish_short_survival']:>6}")
    for site, b in result["starter_unit_backup"].items():
        if not b:
            continue
        lines.append(f"  Backup {site}: {b['backup_units']} x {b['aerator_part']} ({b['backup_load_w']:.0f} W); minimum air {b['min_air_rated_w']} W")
        for o in b["options"]:
            if o["kind"] == "battery_inverter":
                lines.append(f"    {o['option_id']}: " + ("inverter too small for the load" if not o["inverter_fits_load"] else
                             f"{o['hours_per_battery']} h per battery; " + ", ".join(
                                 f"{r['hours']} h: {r['price']['low']}-{r['price']['high']} {o['currency_code']}" for r in o["by_hours"])))
            else:
                lines.append(f"    {o['option_id']}: {o.get('price')} {o['currency_code']} ({o['note']})")
        for o in (b.get("at_min_air") or {}).get("options", []):
            lines.append(f"    {o['option_id']} at the minimum air ({o['load_w']} W, no such part in the catalog): up to "
                         f"{o['hours_per_battery']} h per battery{' (upper bound)' if o['upper_bound'] else ''}")
    lines.append(f"  {result['label']}")
    return lines


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run", default="runs/power_cut.json")
    args = ap.parse_args()
    result = run_spec(json.loads((PROJECT_ROOT / args.run).read_text(encoding="utf-8")))
    print("\n".join(summary_lines(result)))


if __name__ == "__main__":
    main()
