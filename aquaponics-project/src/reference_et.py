"""Reference evapotranspiration (ET0) from monthly air temperature and latitude (candidate, Approval Batch 031).

FAO-56 (Allen et al. 1998), WAT_0017 and WAT_0018:

    Ra    extraterrestrial radiation, MJ m-2 day-1 (Eq. 21 to 25):
          Ra = (24 x 60 / pi) Gsc dr [ws sin(phi) sin(d) + cos(phi) cos(d) sin(ws)]
          dr = 1 + 0.033 cos(2 pi J / 365), d = 0.409 sin(2 pi J / 365 - 1.39),
          ws = arccos(-tan(phi) tan(d)), Gsc = 0.0820 MJ m-2 min-1
    ET0   Hargreaves (Eq. 52), mm/day: 0.0023 (Tmean + 17.8) (Tmax - Tmin)^0.5 x 0.408 Ra

Only latitude and monthly mean daily minimum and maximum air temperature are needed, so any site
with a climate table can use it. FAO-56 says to check Hargreaves against Penman-Monteith in each new
region: it underpredicts in strong wind and overpredicts in humid air.
"""

from __future__ import annotations

import math

GSC = 0.0820  # MJ m-2 min-1
MM_PER_MJ = 0.408  # mm/day of evaporation per MJ m-2 day-1 (Eq. 20)
MID_MONTH_DOY = (15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349)
DAYS_IN_MONTH = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def extraterrestrial_radiation(latitude_deg: float, day_of_year: int) -> float:
    """Ra in MJ m-2 day-1 (FAO-56 Eq. 21). Polar night gives 0."""
    if not -90.0 <= latitude_deg <= 90.0:
        raise ValueError("latitude_deg must be between -90 and 90")
    if not 1 <= day_of_year <= 366:
        raise ValueError("day_of_year must be between 1 and 366")
    phi = math.radians(latitude_deg)
    dr = 1 + 0.033 * math.cos(2 * math.pi * day_of_year / 365)
    decl = 0.409 * math.sin(2 * math.pi * day_of_year / 365 - 1.39)
    x = -math.tan(phi) * math.tan(decl)
    ws = math.acos(max(-1.0, min(1.0, x)))
    ra = (24 * 60 / math.pi) * GSC * dr * (
        ws * math.sin(phi) * math.sin(decl) + math.cos(phi) * math.cos(decl) * math.sin(ws))
    return max(0.0, ra)


def hargreaves_et0(t_min_c: float, t_max_c: float, ra_mj_m2_day: float) -> float:
    """ET0 in mm/day (FAO-56 Eq. 52), Tmean taken as the mean of Tmax and Tmin."""
    if t_max_c < t_min_c:
        raise ValueError("t_max_c must be >= t_min_c")
    if ra_mj_m2_day < 0:
        raise ValueError("ra_mj_m2_day must be >= 0")
    t_mean = (t_max_c + t_min_c) / 2
    return max(0.0, 0.0023 * (t_mean + 17.8) * math.sqrt(t_max_c - t_min_c) * MM_PER_MJ * ra_mj_m2_day)


def monthly_et0(latitude_deg: float, t_min_c: list[float], t_max_c: list[float]) -> list[float]:
    """Outdoor ET0, mm/day, for a mean day of each month (Ra on the middle day)."""
    if len(t_min_c) != 12 or len(t_max_c) != 12:
        raise ValueError("t_min_c and t_max_c need 12 monthly values")
    return [hargreaves_et0(lo, hi, extraterrestrial_radiation(latitude_deg, doy))
            for lo, hi, doy in zip(t_min_c, t_max_c, MID_MONTH_DOY)]


def annual_mean(monthly_mm_day: list[float]) -> float:
    """Day-weighted mean over the year, mm/day."""
    return sum(v * d for v, d in zip(monthly_mm_day, DAYS_IN_MONTH)) / 365.0


def crop_et_monthly(et0_outdoor_mm_day: list[float], greenhouse_fraction: float, kc: float) -> list[float]:
    """Crop evapotranspiration under cover, L per m2 grow area per day (1 mm = 1 L/m2): Kc x fraction x ET0."""
    if greenhouse_fraction < 0 or kc < 0:
        raise ValueError("greenhouse_fraction and kc must be >= 0")
    return [kc * greenhouse_fraction * v for v in et0_outdoor_mm_day]
