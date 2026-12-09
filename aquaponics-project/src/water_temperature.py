"""Monthly water temperature from site climate, and how well each fish fits it.

Candidate (Approval Batch 057). Scenario estimate, not validated. Not fish safety.

Rule (data/knowledge/models/water_temperature_models.json):
    water_c[month] = mean air temperature of the month + structure offset
Unheated, uncooled water follows the air over periods longer than a few days (Boyd 2010; FAO
site selection 2.2). The month's mean air temperature is t_mean_c, or (t_min_c + t_max_c) / 2
where the normals give only the daily extremes. The structure offset is 0 until a sourced
value exists (gap). Location-agnostic: any site with monthly climate normals works.

Fit per fish (from its growth model and profile):
    months fed      water at or above the feeding-stop temperature and below Tmax
    months in band  water inside the profile's preferred_temp_c (best growth)
    heat to band    sum over months of (band low - water) where water is below it, in K x months
                    (a size of the heating need; not costed)

    python src/water_temperature.py --climate climate_normals_bengaluru_1991_2020
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import fish_growth
import heat_demand

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "water_temperature_models.json"
LABEL = "Scenario estimate, not validated. Not fish safety."
DAYS_IN_MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def monthly_air_mean_c(climate: dict) -> list[float]:
    m = climate["monthly"]
    if m.get("t_mean_c"):
        return [float(t) for t in m["t_mean_c"]]
    return [(lo + hi) / 2.0 for lo, hi in zip(m["t_min_c"], m["t_max_c"])]


def monthly_water_c(climate_id: str, structure_offset_c: float | None = None, model: dict | None = None) -> list[float]:
    model = model or load_model()
    climate = heat_demand.load_models()[climate_id]
    offset = model["rule"]["structure_offset_c"]["default"] if structure_offset_c is None else structure_offset_c
    return [round(t + offset, 2) for t in monthly_air_mean_c(climate)]


def month_of_day(day: int, start_day_of_year: int = 0) -> int:
    doy = (start_day_of_year + day) % 365
    for m, n in enumerate(DAYS_IN_MONTH):
        if doy < n:
            return m
        doy -= n
    return 11


def feeding_window_c(species: str) -> tuple[float, float]:
    """Lowest and highest water temperature at which the fish's growth model still feeds."""
    gm = fish_growth.load_model(species=species)
    tr = gm["temperature_response"]
    ic = gm["ration_response"]["intake_capacity"]
    if ic.get("method") == "weight_temperature_table":
        return ic["feeding_stops_below_c"], tr["tmax_c"]
    pts = tr["points_c_factor"]
    return pts[0][0], pts[-1][0]


def preferred_band_c(species: str) -> dict:
    profile = json.loads((fish_growth.SPECIES_DIR / f"{species.removeprefix('fish_')}.json").read_text(encoding="utf-8"))
    return profile["environment"]["preferred_temp_c"]


def fish_fit(species: str, water_c: list[float]) -> dict:
    low_feed, high_feed = feeding_window_c(species)
    band = preferred_band_c(species)
    fed = [low_feed <= t < high_feed for t in water_c]
    in_band = [band["min"] <= t <= band["max"] for t in water_c]
    return {
        "species": species,
        "feeding_window_c": [low_feed, high_feed],
        "preferred_band_c": [band["min"], band["max"]],
        "months_fed": sum(fed),
        "months_in_band": sum(in_band),
        "months_not_fed": [m + 1 for m, f in enumerate(fed) if not f],
        "heat_to_band_k_months": round(sum(max(0.0, band["min"] - t) for t in water_c), 1),
        "cool_to_band_k_months": round(sum(max(0.0, t - band["max"]) for t in water_c), 1),
    }


def site_report(climate_id: str, species_list: list[str], structure_offset_c: float | None = None) -> dict:
    water = monthly_water_c(climate_id, structure_offset_c)
    return {"estimate_status": "scenario_estimate", "label": LABEL, "climate": climate_id,
            "structure_offset_c": structure_offset_c if structure_offset_c is not None
            else load_model()["rule"]["structure_offset_c"]["default"],
            "water_c_by_month": water, "fish": [fish_fit(s, water) for s in species_list]}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--climate", required=True)
    ap.add_argument("--species", nargs="+", default=["tilapia", "common_carp"])
    ap.add_argument("--offset", type=float)
    a = ap.parse_args(argv)
    print(json.dumps(site_report(a.climate, a.species, a.offset), indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
