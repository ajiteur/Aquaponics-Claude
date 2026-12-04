"""Fan-pad (evaporative pad) cooling water from monthly climate (candidate, Approval Batch 032).

Water evaporated at the pads = air drawn through them x the humidity the pads add:

    T_wb      wet-bulb temperature of the outside air (psychrometric, at site pressure)
    T_out     air leaving the pads = T - efficiency x (T - T_wb)
    dW        humidity added, kg water per kg dry air = 1.006 x (T - T_out) / 2450
              (sensible heat given up = latent heat taken by the evaporated water)
    water     airflow (m3/s per m2 floor) x air density x dW x 3600 = L per m2 floor per hour

Inputs: monthly mean daily maximum air temperature and afternoon relative humidity (the hot
part of the day, when the pads run), site elevation, the extension airflow rule (8 cfm per ft2
of floor, UMass) and pad efficiency (up to 85 %, UF/IFAS AE069). Using the afternoon peak for
every running hour gives an upper value. Hours of running per day are an input. Pad bleed-off
water is not included (no sourced rate). Check: Tucson summer (38.5 C, 15 % RH) gives about
1 L/m2/h, inside the 0.5-1.4 L/m2/h measured by Sabeh et al. (2006).
"""

from __future__ import annotations

import math

DAYS_IN_MONTH = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def pressure_kpa(elevation_m: float) -> float:
    """Standard atmospheric pressure at an elevation (FAO-56 Eq. 7)."""
    return 101.3 * ((293.0 - 0.0065 * elevation_m) / 293.0) ** 5.26


def _es(t_c: float) -> float:
    return 0.6108 * math.exp(17.27 * t_c / (t_c + 237.3))


def _w(e_kpa: float, p_kpa: float) -> float:
    return 0.622 * e_kpa / (p_kpa - e_kpa)


def wet_bulb_c(t_c: float, rh_pct: float, p_kpa: float) -> float:
    """Psychrometric wet-bulb temperature by bisection on the humidity-ratio balance."""
    if not 0 < rh_pct <= 100:
        raise ValueError("rh_pct must be in (0, 100]")
    w = _w(_es(t_c) * rh_pct / 100.0, p_kpa)
    lo, hi = -20.0, t_c
    for _ in range(60):
        m = (lo + hi) / 2
        ws = _w(_es(m), p_kpa)
        w_m = ((2501 - 2.326 * m) * ws - 1.006 * (t_c - m)) / (2501 + 1.86 * t_c - 4.186 * m)
        if w_m > w:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


def pad_water_l_per_m2_h(t_c: float, rh_pct: float, elevation_m: float, airflow_m3_s_m2: float,
                         pad_efficiency: float) -> dict:
    """Pad water per m2 of floor per hour of running, and the air temperature leaving the pads."""
    if airflow_m3_s_m2 < 0 or not 0 <= pad_efficiency <= 1:
        raise ValueError("airflow must be >= 0 and pad_efficiency in [0, 1]")
    p = pressure_kpa(elevation_m)
    t_out = t_c - pad_efficiency * (t_c - wet_bulb_c(t_c, rh_pct, p))
    rho = p * 1000.0 / (287.05 * (t_c + 273.15))
    dw = 1.006 * (t_c - t_out) / 2450.0
    return {"l_per_m2_h": airflow_m3_s_m2 * rho * dw * 3600.0, "air_out_c": t_out}


def monthly_pad_water(t_max_c: list[float], rh_afternoon_pct: list[float], elevation_m: float,
                      airflow_m3_s_m2: float, pad_efficiency: float) -> dict:
    """Pad water per m2 per running hour for each month, and the day-weighted annual mean."""
    if len(t_max_c) != 12 or len(rh_afternoon_pct) != 12:
        raise ValueError("t_max_c and rh_afternoon_pct need 12 monthly values")
    rows = [pad_water_l_per_m2_h(t, rh, elevation_m, airflow_m3_s_m2, pad_efficiency)
            for t, rh in zip(t_max_c, rh_afternoon_pct)]
    rate = [r["l_per_m2_h"] for r in rows]
    return {"l_per_m2_h_monthly": rate, "air_out_c_monthly": [r["air_out_c"] for r in rows],
            "annual_mean_l_per_m2_h": sum(v * d for v, d in zip(rate, DAYS_IN_MONTH)) / 365.0}
