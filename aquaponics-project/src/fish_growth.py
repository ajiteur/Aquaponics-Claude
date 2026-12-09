"""Fish growth from feed, FCR and water temperature, for any species with a growth_feed_model.

Tilapia is the reference species. Other species (common carp from Batch 057) load their own
profile with load_model(species="common_carp") and can use the generic options below:
    intake_capacity.method "weight_temperature_table": a % body weight table by weight and
        temperature band (temperature is in the table, so f_T is not applied again), 0 below the
        feeding-stop temperature and at or above Tmax.
    temperature_response.kind "fao_bioenergetic_tau": tau = exp(-4.6 x ((Topt - T)/(Topt - Tmin))^4)
        below Topt and exp(-4.6 x ((T - Topt)/(Tmax - Topt))^4) from Topt (FAO W5268E, A3.5).
    maintenance_feed.method "bioenergetic_fasting_catabolism": upkeep feed = kmin x exp(s x (T - Tmin))
        x W_g^n x marginal FCR (FAO W5268E, A3.6: fasting catabolism; zero gain when b(1 - a) x eaten
        equals it).

Candidate model, pending review. Canon is the "growth_feed_model" block of
data/knowledge/species/fish/tilapia.json. Two structures are kept:

    intake_limited_maintenance (default, candidate from 2026-12-01, UQ-017 and UQ-020):
        eaten  = min(feed offered, intake capacity)
        intake capacity = SRAC 282 high band (% body weight) x f_T(water temperature)
        upkeep = m x (W kg)^0.8 x exp(s x (T - 28))
        gain   = (eaten - upkeep) / marginal FCR
    fcr_over_temperature (legacy, Batch 003, kept for sensitivity):
        daily gain (kg) = feed offered (kg) x f_T(water temperature) / FCR

In the default, cool water lowers how much the fish can eat, not how well they convert
what they eat; a fixed upkeep makes small rations convert worse.

Low dissolved oxygen also lowers how much the fish can eat (candidate from 2026-12-02,
UQ-022): intake capacity is multiplied by f_DO(DO, fish weight), which is 1 above the
incipient DO (3 mg/L for fish up to 100 g, 5.5 mg/L from 200 g; Tran-Duy et al. 2012) and
falls below it through the Tsadik and Kutty 1987 point (0.6 of intake at 1.5 mg/L) to zero
where fish switch to surface breathing. No stocking-density (crowding) term: see the
growth_feed_model.oxygen_response.crowding_note.

Un-ionised ammonia also lowers how much the fish can eat (candidate from 2026-12-03,
UQ-023): intake capacity is multiplied by f_NH3(NH3-N), which is 1 up to the El-Shafai et
al. 2004 no-effect level (0.068 mg NH3-N/L) and falls in a straight line to the intake
measured by Lu et al. 2023 at 0.88 mg/L (0.48 of the control), held there above it.

f_T is piecewise linear through sourced points (feeding stops near 17 C, one third of
optimum growth at 22 C, full rate 27 to 32 C, zero at the bioenergetic-model Tmax).
Feed offered is the scenario's direct input (Mode A) unless the scenario asks for the
SRAC 282 size table. All outputs are scenario estimates, not validated.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SPECIES_DIR = PROJECT_ROOT / "data" / "simulation" / "species" / "fish"
RUNTIME_PROFILE = SPECIES_DIR / "tilapia.json"
MODEL_ID = "tilapia_feed_fcr_temperature"


def load_model(path: Path = RUNTIME_PROFILE, species: str | None = None) -> dict:
    """The growth_feed_model of a fish profile. species ("common_carp" or "fish_common_carp") picks its runtime profile."""
    if species:
        path = SPECIES_DIR / f"{species.removeprefix('fish_')}.json"
    model = json.loads(path.read_text(encoding="utf-8")).get("growth_feed_model")
    if not model:
        raise KeyError(f"growth_feed_model not found in {path}")
    return model


def temperature_factor(water_temp_c: float, model: dict) -> float:
    tr = model["temperature_response"]
    if tr.get("kind") == "fao_bioenergetic_tau":
        tmin, topt, tmax = tr["tmin_c"], tr["topt_c"], tr["tmax_c"]
        if water_temp_c <= tmin or water_temp_c >= tmax:
            return 0.0
        x = (topt - water_temp_c) / (topt - tmin) if water_temp_c < topt else (water_temp_c - topt) / (tmax - topt)
        return math.exp(-4.6 * x ** 4)
    points = tr["points_c_factor"]
    if water_temp_c <= points[0][0] or water_temp_c >= points[-1][0]:
        return 0.0
    for (t0, f0), (t1, f1) in zip(points, points[1:]):
        if t0 <= water_temp_c <= t1:
            return f0 + (f1 - f0) * (water_temp_c - t0) / (t1 - t0)
    return 0.0


def feeding_rate_pct(average_weight_g: float, model: dict, pick: str = "mid") -> float:
    """SRAC 282 suggested feeding rate (% body weight per day) for a fish size."""
    for band in model["feeding_rate_pct_body_weight_by_size"]["bands"]:
        upper = band["max_g"]
        if average_weight_g >= band["min_g"] and (upper is None or average_weight_g < upper):
            if pick == "low":
                return band["min_pct"]
            if pick == "high":
                return band["max_pct"]
            return (band["min_pct"] + band["max_pct"]) / 2.0
    raise ValueError(f"No feeding band for {average_weight_g} g")


def daily_gain_kg(feed_kg: float, water_temp_c: float, model: dict, fcr: float | None = None) -> float:
    """Legacy structure (fcr_over_temperature): gain = feed x f_T / FCR."""
    fcr = fcr or model["feed_conversion_ratio"]["simulation_default"]
    return feed_kg * temperature_factor(water_temp_c, model) / fcr


def structure(model: dict) -> str:
    return model.get("structure", {}).get("simulation_default", "fcr_over_temperature")


def marginal_fcr_at(water_temp_c: float, model: dict) -> float:
    """Marginal FCR; piecewise linear in water temperature when the model gives temperature_points_c_fcr
    (held flat beyond the first and last point), else the single default."""
    mf = model["ration_response"]["marginal_fcr"]
    pts = mf.get("temperature_points_c_fcr")
    if not pts:
        return mf["simulation_default"]
    if water_temp_c <= pts[0][0]:
        return pts[0][1]
    for (t0, f0), (t1, f1) in zip(pts, pts[1:]):
        if water_temp_c <= t1:
            return f0 + (f1 - f0) * (water_temp_c - t0) / (t1 - t0)
    return pts[-1][1]


def maintenance_feed_g(average_weight_g: float, water_temp_c: float, model: dict, m_ref: float | None = None) -> float:
    """Feed per fish per day that only covers upkeep (no gain)."""
    rr = model["ration_response"]
    mf = rr["maintenance_feed"]
    if mf.get("method") == "bioenergetic_fasting_catabolism":
        # m_ref, when given, replaces kmin (the sensitivity cases).
        kmin = mf["kmin"]["simulation_default"] if m_ref is None else m_ref
        catabolism = kmin * math.exp(mf["s_per_c"] * (water_temp_c - mf["tmin_c"])) * average_weight_g ** mf["n"]
        return catabolism * rr["marginal_fcr"]["simulation_default"]
    m = mf["simulation_default_g_per_kg08_day"] if m_ref is None else m_ref
    t = rr["maintenance_temperature_scaling"]
    return m * (average_weight_g / 1000.0) ** rr["maintenance_feed"]["body_weight_exponent"] * math.exp(
        t["s_per_c"] * (water_temp_c - t["reference_temp_c"]))


def incipient_do_mg_l(average_weight_g: float, model: dict) -> float:
    """DO above which intake no longer rises; straight line between the two sourced weight classes."""
    inc = model["oxygen_response"]["incipient_do_mg_L_by_weight"]
    (w0, d0), (w1, d1) = inc["points_g_mg_L"]
    if average_weight_g <= w0:
        return d0
    if average_weight_g >= w1:
        return d1
    return d0 + (d1 - d0) * (average_weight_g - w0) / (w1 - w0)


def oxygen_factor(do_mg_l: float | None, average_weight_g: float, model: dict) -> float:
    """Share of intake capacity left at this dissolved oxygen (1.0 when DO is not given or the model has no oxygen block)."""
    block = model.get("oxygen_response")
    if do_mg_l is None or not block or not block.get("apply", True):
        return 1.0
    d_inc = incipient_do_mg_l(average_weight_g, model)
    if do_mg_l >= d_inc:
        return 1.0
    d_mid, f_mid = block["low_do_point_mg_L_factor"]
    d_zero = block["zero_intake_do_mg_L"]
    if do_mg_l <= d_zero:
        return 0.0
    if do_mg_l >= d_mid:
        return f_mid + (1.0 - f_mid) * (do_mg_l - d_mid) / (d_inc - d_mid)
    return f_mid * (do_mg_l - d_zero) / (d_mid - d_zero)


def ammonia_factor(nh3_n_mg_l: float | None, model: dict, case: str | None = None) -> float:
    """Share of intake capacity left at this un-ionised ammonia (mg NH3-N/L).

    1.0 when NH3-N is not given, the model has no ammonia block, or the block is switched off.
    Piecewise linear through the block's points, held flat beyond the first and last point.
    `case` picks a named sensitivity case instead of the default points.
    """
    block = model.get("ammonia_response")
    if nh3_n_mg_l is None or not block:
        return 1.0
    pts = block["intake_factor_points_nh3_n_mg_L"]
    apply = block.get("apply", True)
    if case:
        sc = block["sensitivity_cases"][case]
        apply = sc.get("apply", True)
        pts = sc.get("intake_factor_points_nh3_n_mg_L", pts)
    if not apply:
        return 1.0
    if nh3_n_mg_l <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if nh3_n_mg_l <= x1:
            return y0 + (y1 - y0) * (nh3_n_mg_l - x0) / (x1 - x0)
    return pts[-1][1]


def load_intake_table(ic: dict) -> dict:
    """The weight-by-temperature ration table named by intake_capacity (file + dotted key path)."""
    node = json.loads((PROJECT_ROOT / ic["table_file"]).read_text(encoding="utf-8"))
    for key in ic["table_path"].split("."):
        node = node[key]
    return node


def table_pct(weight_g: float, temp_c: float, table: dict) -> float:
    """% body weight a day from a weight-band by temperature-band table (last weight column above its top)."""
    col = next((i for i, (lo, hi) in enumerate(table["weight_bands_g"]) if lo <= weight_g < hi),
               len(table["weight_bands_g"]) - 1)
    row = next(i for i, (lo, hi) in enumerate(table["temperature_bands_c"])
               if (lo is None or temp_c >= lo) and (hi is None or temp_c < hi))
    return float(table["pct_body_weight"][row][col])


def intake_capacity_g(average_weight_g: float, water_temp_c: float, model: dict, do_mg_l: float | None = None,
                      nh3_n_mg_l: float | None = None) -> float:
    """Most a fish eats per day: size table high band at optimum times f_T (or a weight-by-temperature table),
    times f_DO and f_NH3 when given."""
    ic = model["ration_response"]["intake_capacity"]
    if ic.get("method") == "weight_temperature_table":
        pct = table_pct(average_weight_g, water_temp_c, load_intake_table(ic)) * ic.get("table_fraction", 1.0)
        open_ = ic["feeding_stops_below_c"] <= water_temp_c < model["temperature_response"]["tmax_c"]
        return (average_weight_g * pct / 100.0 * (1.0 if open_ else 0.0)
                * oxygen_factor(do_mg_l, average_weight_g, model) * ammonia_factor(nh3_n_mg_l, model))
    pct = feeding_rate_pct(average_weight_g, model, ic["size_table_pick"])
    return (average_weight_g * pct / 100.0 * temperature_factor(water_temp_c, model)
            * oxygen_factor(do_mg_l, average_weight_g, model) * ammonia_factor(nh3_n_mg_l, model))


def fish_day(feed_offered_g: float, average_weight_g: float, water_temp_c: float, model: dict,
             m_ref: float | None = None, marginal_fcr: float | None = None, cap: bool = True,
             do_mg_l: float | None = None, nh3_n_mg_l: float | None = None) -> dict:
    """One fish, one day, intake-limited structure. Grams in, grams out."""
    rr = model["ration_response"]
    fcr_m = marginal_fcr or marginal_fcr_at(water_temp_c, model)
    capacity = intake_capacity_g(average_weight_g, water_temp_c, model, do_mg_l, nh3_n_mg_l)
    eaten = min(feed_offered_g, capacity) if cap else feed_offered_g
    upkeep = maintenance_feed_g(average_weight_g, water_temp_c, model, m_ref)
    return {
        "eaten_g": eaten,
        "uneaten_g": feed_offered_g - eaten,
        "intake_capacity_g": capacity,
        "oxygen_factor": oxygen_factor(do_mg_l, average_weight_g, model),
        "ammonia_factor": ammonia_factor(nh3_n_mg_l, model),
        "maintenance_feed_g": upkeep,
        "gain_g": (eaten - upkeep) / fcr_m,
    }


def batch_gain_kg(feed_kg: float, fish_count: int, average_weight_g: float, water_temp_c: float, model: dict,
                  **kwargs) -> dict:
    """Batch gain under the model's default structure; feed shared evenly across fish."""
    if structure(model) != "intake_limited_maintenance":
        return {"gain_kg": daily_gain_kg(feed_kg, water_temp_c, model), "eaten_kg": feed_kg, "uneaten_kg": 0.0,
                "structure": "fcr_over_temperature"}
    n = max(fish_count, 1)
    d = fish_day(feed_kg * 1000.0 / n, average_weight_g, water_temp_c, model, **kwargs)
    return {"gain_kg": d["gain_g"] * n / 1000.0, "eaten_kg": d["eaten_g"] * n / 1000.0,
            "uneaten_kg": d["uneaten_g"] * n / 1000.0, "maintenance_feed_kg": d["maintenance_feed_g"] * n / 1000.0,
            "oxygen_factor": d["oxygen_factor"], "ammonia_factor": d["ammonia_factor"], "structure": "intake_limited_maintenance"}


def gain_g(feed_offered_g: float, average_weight_g: float, water_temp_c: float, model: dict,
           legacy: bool = False, **kwargs) -> float:
    if legacy or structure(model) != "intake_limited_maintenance":
        return daily_gain_kg(feed_offered_g, water_temp_c, model, kwargs.get("fcr"))
    kwargs.pop("fcr", None)
    return fish_day(feed_offered_g, average_weight_g, water_temp_c, model, **kwargs)["gain_g"]


def seasonal_temp_c(day: int, winter_c: float, summer_c: float, start_day_of_year: int = 0) -> float:
    """Cosine between winter (day 15) and summer (half a year later); a stated assumption."""
    doy = (start_day_of_year + day) % 365
    mid = (winter_c + summer_c) / 2.0
    amp = (summer_c - winter_c) / 2.0
    return mid - amp * math.cos(2 * math.pi * (doy - 15) / 365.0)


def grow_out(start_g: float, days: int, model: dict, temp_for_day, pick: str = "mid", fcr: float | None = None,
             legacy: bool = False, feed_totals: dict | None = None, do_mg_l: float | None = None,
             nh3_n_mg_l: float | None = None) -> float:
    """Single-fish grow-out with feed offered from the size table. Returns final weight in g.

    Pass a dict as feed_totals to get offered and eaten feed (g) back.
    """
    w = start_g
    offered = eaten = 0.0
    for day in range(days):
        feed_g = w * feeding_rate_pct(w, model, pick) / 100.0
        t = temp_for_day(day)
        offered += feed_g
        if legacy or structure(model) != "intake_limited_maintenance":
            eaten += feed_g
            w += daily_gain_kg(feed_g, t, model, fcr)
        else:
            d = fish_day(feed_g, w, t, model, do_mg_l=do_mg_l, nh3_n_mg_l=nh3_n_mg_l)
            eaten += d["eaten_g"]
            w += d["gain_g"]
    if feed_totals is not None:
        feed_totals.update({"offered_g": offered, "eaten_g": eaten})
    return w


def uvi_check(model: dict | None = None) -> dict:
    """Compare a size-table grow-out with UVI's measured 79 to 814 g in 24 weeks."""
    model = model or load_model()
    v = model["validation"]["uvi_growout"]
    temps = v["water_temp_c"]
    out = {"published_end_g": v["end_g"], "start_g": v["start_g"], "days": v["days"], "cases": {}}
    for pick in ("low", "mid", "high"):
        for label, temp_fn in (
            ("optimum_temperature", lambda d: 28.0),
            ("uvi_seasonal_24_to_29c_mean_over_year", None),
        ):
            if temp_fn is None:
                # Average over all start dates: UVI staggers tanks through the year.
                finals = [
                    grow_out(v["start_g"], v["days"], model,
                             lambda d, s=s: seasonal_temp_c(d, temps["winter"], temps["summer"], s), pick, v["fcr"])
                    for s in range(0, 365, 30)
                ]
                end = sum(finals) / len(finals)
            else:
                end = grow_out(v["start_g"], v["days"], model, temp_fn, pick, v["fcr"])
            out["cases"][f"{pick}_feed_{label}"] = {
                "model_end_g": round(end, 1),
                "error_fraction": round(end / v["end_g"] - 1.0, 3),
            }
    return out


if __name__ == "__main__":
    print(json.dumps(uvi_check(), indent=2))
