"""Daily (diel) CO2 and pH swing for one water loop (candidate, scenario estimate).

Builds on the carbonate alkalinity buffer (src/ph_buffer.py). The daily model holds one
CO2 level per day; this model spreads CO2 over the hours of that day:

    dC/dt = P_mean x f(t) / V - k x (C - C_air) - U(t) / V

    P_mean  CO2 production: feed x 1.375 x (fish + heterotroph O2 per kg feed) + 5.85 x TAN-N nitrified
    f(t)    feeding profile, rises across the feeding window to a peak, daily mean 1
    U(t)    optional daylight CO2 uptake by algae (default 0, no sourced rate)
    k       CO2 stripping rate (1/h); back-calculated from the daily-mean CO2 when not given
    C_air   CO2 in equilibrium with air (Henry's law)

pH each hour comes from ph_buffer.ph_from_alkalinity. Alkalinity moves from the start-of-day
to the end-of-day value in step with cumulative production (nitrification acid).

The function takes one loop, so a decoupled system calls it once for the fish loop and once
for the plant loop. A loop with no feed and no k has no swing. The model record is
"diel_co2_ph_swing" in data/knowledge/models/water_chemistry_models.json.

All outputs are scenario estimates, not validated. A pH or CO2 swing is context; it is not a
fish-safety or aeration-adequacy claim.
"""

from __future__ import annotations

import argparse
import json

import oxygen_aeration
import ph_buffer

MODEL_ID = "diel_co2_ph_swing"
CO2_MG_PER_MOL = 44010.0
STEP_H = 0.1
LABEL = "Scenario estimate, not validated."


def load_model(path=ph_buffer.RUNTIME_MODEL_PATH) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    for record in data["records"]:
        if record.get("model_id") == MODEL_ID:
            return record
    raise KeyError(f"{MODEL_ID} not found in {path}")


def air_equilibrium_co2_mg_l(model: dict, pco2_ppm: float | None = None, pressure_atm: float = 1.0) -> float:
    c = model["coefficients"]
    ppm = c["atmospheric_co2_ppm"]["value"] if pco2_ppm is None else pco2_ppm
    return 10 ** c["henry_constant_log_kh_25C"]["value"] * ppm * 1e-6 * pressure_atm * CO2_MG_PER_MOL


def _in_window(hour: float, start: float, end: float) -> bool:
    return start <= hour < end if start < end else hour >= start or hour < end


def _hours_since(hour: float, start: float) -> float:
    return (hour - start) % 24.0


def feeding_profile(hour: float, start: float, end: float, peak: float) -> float:
    """Relative production at an hour: 1 at the start of feeding, peak at its end, back to 1 a day later.

    The daily mean of this raw shape is (1 + peak) / 2, so callers divide by that.
    """
    window = (end - start) % 24.0 or 24.0
    t = _hours_since(hour, start)
    if t < window:
        return 1.0 + (peak - 1.0) * t / window
    rest = 24.0 - window
    return peak - (peak - 1.0) * (t - window) / rest if rest else peak


def _profile(hour: float, feeding: tuple[float, float], peak: float) -> float:
    return feeding_profile(hour, feeding[0], feeding[1], peak) / ((1.0 + peak) / 2.0)


def daily_production_g(feed_kg_day: float, tan_nitrified_g_day: float, o2_per_kg_feed: float, model: dict) -> float:
    c = model["coefficients"]
    respiration = feed_kg_day * 1000.0 * o2_per_kg_feed * c["co2_per_o2_g_per_g"]["value"]
    return respiration + tan_nitrified_g_day * c["nitrification_co2_g_per_g_n"]["value"]


def swing_day(
    *,
    loop: dict,
    model: dict,
    buffer_model: dict,
    peak_over_baseline: float,
    o2_per_kg_feed: float,
) -> dict:
    """Hourly CO2, alkalinity and pH for one repeating day in one loop.

    loop keys: volume_m3, temp_c, co2_mean_mg_L, alkalinity_start_mg_L_as_CaCO3,
    alkalinity_end_mg_L_as_CaCO3 (optional), feed_kg_day, tan_nitrified_g_day,
    feeding_hours [start, end] (needed when feed_kg_day > 0), light_hours [start, end]
    (needed when algal uptake > 0), co2_stripping_rate_per_h (optional),
    algal_co2_uptake_g_per_m3_per_day (optional), pco2_ppm (optional), pressure_atm (optional).
    """
    c = model["coefficients"]
    volume = float(loop["volume_m3"])
    temp = float(loop["temp_c"])
    alk0 = float(loop["alkalinity_start_mg_L_as_CaCO3"])
    alk1 = float(loop.get("alkalinity_end_mg_L_as_CaCO3", alk0))
    c_air = air_equilibrium_co2_mg_l(model, loop.get("pco2_ppm"), loop.get("pressure_atm", 1.0))
    feed = float(loop.get("feed_kg_day", 0.0))
    if feed > 0 and not loop.get("feeding_hours"):
        raise ValueError("diel_co2_ph_swing needs feeding_hours [start, end] when feed_kg_day > 0")
    feeding = tuple(loop["feeding_hours"]) if feed > 0 else (0.0, 24.0)
    uptake_m3 = loop.get("algal_co2_uptake_g_per_m3_per_day")
    if uptake_m3 is None:
        uptake_m3 = c["daylight_algal_co2_uptake_g_per_m3_per_day"]["simulation_default"]
    if uptake_m3 > 0 and not loop.get("light_hours"):
        raise ValueError("diel_co2_ph_swing needs light_hours [start, end] when algal uptake > 0")
    light = tuple(loop["light_hours"]) if uptake_m3 > 0 else (0.0, 0.0)
    light_len = (light[1] - light[0]) % 24.0

    p_mean = daily_production_g(feed, float(loop.get("tan_nitrified_g_day", 0.0)), o2_per_kg_feed, model) / 24.0  # g/h
    u_rate = uptake_m3 * volume / light_len if uptake_m3 > 0 else 0.0  # g/h in light hours
    u_mean = uptake_m3 * volume / 24.0

    k = loop.get("co2_stripping_rate_per_h")
    co2_mean = loop.get("co2_mean_mg_L")
    if k is None:
        if co2_mean is None:
            raise ValueError("diel_co2_ph_swing needs co2_mean_mg_L or co2_stripping_rate_per_h")
        excess = float(co2_mean) - c_air
        net = p_mean - u_mean
        if net <= 0 or excess <= 0:
            k = None  # no production to strip: CO2 stays at the daily mean
        else:
            k = net / (volume * excess)  # g/h / (m3 x mg/L = g) = 1/h
    k_basis = "given" if loop.get("co2_stripping_rate_per_h") is not None else "back_calculated_from_daily_mean_co2"

    steps = int(round(24.0 / STEP_H))
    if k is None:
        co2_series = [float(co2_mean)] * steps
    else:
        conc = float(co2_mean) if co2_mean is not None else c_air + max(p_mean - u_mean, 0.0) / (k * volume)
        co2_series = []
        for day in range(6):  # run until the day repeats
            for i in range(steps):
                hour = i * STEP_H
                prod = p_mean * _profile(hour + STEP_H / 2, feeding, peak_over_baseline)
                take = u_rate if uptake_m3 > 0 and _in_window(hour + STEP_H / 2, *light) else 0.0
                conc += STEP_H * ((prod - take) / volume - k * (conc - c_air))
                conc = max(conc, 0.0)
                if day == 5:
                    co2_series.append(conc)

    # Alkalinity follows cumulative production (nitrification acid has the same profile).
    weights = [_profile(i * STEP_H + STEP_H / 2, feeding, peak_over_baseline) for i in range(steps)]
    total = sum(weights)
    cum, alk_series = 0.0, []
    for w in weights:
        cum += w
        alk_series.append(alk0 + (alk1 - alk0) * cum / total)

    hourly = []
    per_hour = int(round(1.0 / STEP_H))
    for h in range(24):
        idx = (h + 1) * per_hour - 1  # value at the end of each hour
        co2 = co2_series[idx]
        alk = alk_series[idx]
        hourly.append({
            "hour": h + 1,
            "co2_mg_L": round(co2, 3),
            "alkalinity_mg_L_as_CaCO3": round(alk, 3),
            "pH": round(ph_buffer.ph_from_alkalinity(alk, co2, temp, buffer_model), 3),
        })
    phs = [r["pH"] for r in hourly]
    co2s = [r["co2_mg_L"] for r in hourly]
    i_min, i_max = phs.index(min(phs)), phs.index(max(phs))
    return {
        "peak_over_baseline": peak_over_baseline,
        "o2_per_kg_feed": o2_per_kg_feed,
        "co2_stripping_rate_per_h": None if k is None else round(k, 4),
        "co2_stripping_rate_basis": k_basis if k is not None else "no_production",
        "air_equilibrium_co2_mg_L": round(c_air, 3),
        "co2_production_g_per_day": round(p_mean * 24.0, 1),
        "pH_min": min(phs),
        "pH_max": max(phs),
        "pH_swing": round(max(phs) - min(phs), 3),
        "pH_min_hour": hourly[i_min]["hour"],
        "pH_max_hour": hourly[i_max]["hour"],
        "co2_min_mg_L": min(co2s),
        "co2_max_mg_L": max(co2s),
        "co2_mean_mg_L": round(sum(co2_series) / len(co2_series), 3),
        "hourly": hourly,
    }


def swing_cases(loop: dict, model: dict | None = None, buffer_model: dict | None = None) -> dict:
    """Run every sensitivity case (feeding peak x O2 per kg feed low/high) for one loop."""
    model = model or load_model()
    buffer_model = buffer_model or ph_buffer.load_model()
    split = oxygen_aeration.oxygen_demand_kg_per_kg_feed()["split"]
    o2_cases = {
        "low": split["fish"]["low"] + split["heterotrophs"]["low"],
        "high": split["fish"]["high"] + split["heterotrophs"]["high"],
    }
    peaks = loop.get("feeding_peak_cases") or model["coefficients"]["feeding_peak_over_baseline"]["sensitivity_cases"]
    cases = []
    for peak in peaks:
        for name, o2 in o2_cases.items():
            r = swing_day(loop=loop, model=model, buffer_model=buffer_model, peak_over_baseline=peak, o2_per_kg_feed=o2)
            r["o2_case"] = name
            cases.append(r)
    return {
        "model_basis": "diel_co2_ph_swing_candidate",
        "estimate_status": "scenario_estimate",
        "label": LABEL,
        "pH_min_range": [min(r["pH_min"] for r in cases), max(r["pH_min"] for r in cases)],
        "pH_max_range": [min(r["pH_max"] for r in cases), max(r["pH_max"] for r in cases)],
        "pH_swing_range": [min(r["pH_swing"] for r in cases), max(r["pH_swing"] for r in cases)],
        "co2_max_mg_L_range": [min(r["co2_max_mg_L"] for r in cases), max(r["co2_max_mg_L"] for r in cases)],
        "cases": cases,
    }


LOOP_KEYS = ("feeding_hours", "light_hours", "co2_stripping_rate_per_h", "algal_co2_uptake_g_per_m3_per_day",
             "pco2_ppm", "pressure_atm", "feeding_peak_cases")


def daily_loops(*, scenario: dict, alk_start: float, alk_end: float, co2_mean: float, temp_c: float,
                feed_kg_day: float, tan_nitrified_g_day: float, buffer_model: dict) -> dict[str, dict]:
    """The loops of one simulated day, keyed by loop id, from water_chemistry.ph_swing.

    Coupled (any loop_type but "decoupled"): one loop, "coupled", with all the water, feed and nitrification.
    Decoupled: the daily water state is the fish loop ("fish"), with the feed and the biofilter. The plant
    loop ("plant") takes its volume_l, pH and alkalinity_mg_L_as_CaCO3 (and optional temp_c, light_hours,
    algal uptake, stripping rate) from water_chemistry.ph_swing.plant_loop, else from the scenario's
    plant_loop block (the daily plant-loop state, src/decoupled_loop.py).
    """
    cfg = (scenario.get("water_chemistry") or {}).get("ph_swing") or {}
    system = scenario["system"]
    shared = {k: cfg[k] for k in LOOP_KEYS if cfg.get(k) is not None}
    main_loop = {
        "volume_m3": system["water_volume_l"] / 1000.0, "temp_c": temp_c, "co2_mean_mg_L": co2_mean,
        "alkalinity_start_mg_L_as_CaCO3": alk_start, "alkalinity_end_mg_L_as_CaCO3": alk_end,
        "feed_kg_day": feed_kg_day, "tan_nitrified_g_day": tan_nitrified_g_day, **shared,
    }
    if system.get("loop_type") != "decoupled":
        return {"coupled": main_loop}
    # The daily model's plant loop (top-level plant_loop, src/decoupled_loop.py) gives the defaults.
    plant = {**(scenario.get("plant_loop") or {}), **(cfg.get("plant_loop") or {})}
    missing = [k for k in ("volume_l", "pH", "alkalinity_mg_L_as_CaCO3") if plant.get(k) is None]
    if missing:
        raise ValueError("diel_co2_ph_swing: a decoupled scenario needs water_chemistry.ph_swing.plant_loop " + ", ".join(missing))
    plant_temp = float(temp_c if plant.get("temp_c") is None else plant["temp_c"])
    alk = float(plant["alkalinity_mg_L_as_CaCO3"])
    plant_loop = {
        "volume_m3": plant["volume_l"] / 1000.0, "temp_c": plant_temp,
        "co2_mean_mg_L": ph_buffer.co2_from_ph(float(plant["pH"]), alk, plant_temp, buffer_model),
        "alkalinity_start_mg_L_as_CaCO3": alk, "feed_kg_day": 0.0, "tan_nitrified_g_day": 0.0,
        **{k: plant[k] for k in LOOP_KEYS if plant.get(k) is not None},
    }
    return {"fish": main_loop, "plant": plant_loop}


def loop_summary(cases: dict) -> dict:
    """Daily pH min-max and the hourly pH band (lowest and highest case each hour) of one loop."""
    rows = cases["cases"]
    no_swing = all(r["co2_stripping_rate_basis"] == "no_production" for r in rows)
    return {
        "swing_basis": "no_co2_production_in_loop_pH_held" if no_swing else "diel_co2_ph_swing_candidate",
        "pH_min": cases["pH_min_range"][0],
        "pH_max": cases["pH_max_range"][1],
        "pH_swing_low": cases["pH_swing_range"][0],
        "pH_swing_high": cases["pH_swing_range"][1],
        "co2_max_mg_L": cases["co2_max_mg_L_range"][1],
        "case_count": len(rows),
        "hourly_pH_band": [
            {"hour": h + 1, "pH_low": min(r["hourly"][h]["pH"] for r in rows),
             "pH_high": max(r["hourly"][h]["pH"] for r in rows)}
            for h in range(24)
        ],
    }


def day_summary(scenario: dict, buffer_model: dict | None = None, model: dict | None = None, **day) -> dict:
    """Run every sensitivity case for each loop of the day. day: the keyword inputs of daily_loops."""
    buffer_model = buffer_model or ph_buffer.load_model()
    model = model or load_model()
    loops = daily_loops(scenario=scenario, buffer_model=buffer_model, **day)
    return {
        "model_basis": "diel_co2_ph_swing_candidate",
        "estimate_status": "scenario_estimate",
        "label": LABEL,
        "loop_type": "decoupled" if "fish" in loops else "coupled",
        "loops": {name: loop_summary(swing_cases(loop, model, buffer_model)) for name, loop in loops.items()},
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Daily CO2 and pH swing for one loop. " + LABEL)
    p.add_argument("--volume-m3", type=float, required=True)
    p.add_argument("--temp-c", type=float, required=True)
    p.add_argument("--alkalinity", type=float, required=True, help="mg/L as CaCO3, start of day")
    p.add_argument("--alkalinity-end", type=float, help="mg/L as CaCO3, end of day (default: same)")
    p.add_argument("--mean-ph", type=float, help="daily-mean pH; sets the daily-mean CO2")
    p.add_argument("--co2-mean", type=float, help="daily-mean dissolved CO2, mg/L")
    p.add_argument("--stripping-rate", type=float, help="CO2 stripping rate, 1/h (optional)")
    p.add_argument("--feed-kg-day", type=float, default=0.0)
    p.add_argument("--tan-nitrified-g-day", type=float, default=0.0)
    p.add_argument("--feeding-hours", type=float, nargs=2, metavar=("START", "END"))
    p.add_argument("--light-hours", type=float, nargs=2, metavar=("START", "END"))
    p.add_argument("--algal-uptake", type=float, help="g CO2/m3/day in light hours (default 0)")
    p.add_argument("--hourly", action="store_true", help="print the hourly table of every case")
    a = p.parse_args()
    buffer_model = ph_buffer.load_model()
    co2_mean = a.co2_mean
    if co2_mean is None and a.mean_ph is not None:
        co2_mean = ph_buffer.co2_from_ph(a.mean_ph, a.alkalinity, a.temp_c, buffer_model)
    loop = {
        "volume_m3": a.volume_m3, "temp_c": a.temp_c, "co2_mean_mg_L": co2_mean,
        "alkalinity_start_mg_L_as_CaCO3": a.alkalinity, "feed_kg_day": a.feed_kg_day,
        "tan_nitrified_g_day": a.tan_nitrified_g_day,
    }
    if a.alkalinity_end is not None:
        loop["alkalinity_end_mg_L_as_CaCO3"] = a.alkalinity_end
    for key, val in (("co2_stripping_rate_per_h", a.stripping_rate), ("feeding_hours", a.feeding_hours),
                     ("light_hours", a.light_hours), ("algal_co2_uptake_g_per_m3_per_day", a.algal_uptake)):
        if val is not None:
            loop[key] = val
    out = swing_cases(loop, buffer_model=buffer_model)
    if not a.hourly:
        for r in out["cases"]:
            r.pop("hourly")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
