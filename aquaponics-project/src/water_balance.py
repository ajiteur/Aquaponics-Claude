"""Water balance: the water a unit buys each day, split by cause (candidate, Approval Batch 030).

Make-up water replaces what leaves the loops:

    transpiration_l  = grow area x crop evapotranspiration per m2 (from site climate, src/reference_et.py,
                       Batch 031); without a site climate, plant fresh mass grown per day x
                       evapotranspiration per kg fresh (per crop)
    evaporation_l    = fish-side water (tanks, clarifier, biofilter) x evaporation fraction per day
    sludge_l         = feed per day x sludge water per kg feed
    flush_l          = transpiration_l x hydroponic flush fraction (no-fish unit and decoupled plant loop)
    exchange_l       = system water x deliberate exchange fraction per day (a design choice, default 0)
    cooling_l        = fan-pad pad water, only when the structure has fan-pad cooling (src/evaporative_cooling.py,
                       Batch 032); 0 otherwise
    total_l          = the sum of the six terms

Inputs are per unit, so the same function serves every crop, fish and market. A missing input
returns None for its term and for the total; the caller reports it as a gap. Values come from the
catalog (data/catalog/**) with their sources; nothing is set here.

Per kg: the same water grows plants and fish, so the result gives water per kg of plant, per kg of
fish and per kg of both together. Never add the first two (Approval Batch 029 B2).
"""

from __future__ import annotations

TERMS = ("transpiration_l", "evaporation_l", "sludge_l", "flush_l", "exchange_l", "cooling_l")


def _per_kg(total_l_day: float | None, kg_yr: float | None) -> float | None:
    if total_l_day is None or not kg_yr:
        return None
    return total_l_day * 365.0 / kg_yr


def daily_water_balance(
    *,
    plant_kg_yr: float | None,
    fish_kg_yr: float | None,
    feed_kg_day: float | None,
    system_water_m3: float | None,
    fish_side_water_m3: float | None,
    et_l_per_kg_fresh: float | None,
    evaporation_fraction_per_day: float | None,
    sludge_l_per_kg_feed: float | None,
    flush_fraction: float = 0.0,
    exchange_fraction_per_day: float = 0.0,
    grow_area_m2: float | None = None,
    crop_et_l_per_m2_day: float | None = None,
    cooling_l_per_day: float | None = 0.0,
) -> dict:
    """Litres a day by cause, the total, the share of system volume and litres per kg."""
    for name, value in (("plant_kg_yr", plant_kg_yr), ("fish_kg_yr", fish_kg_yr), ("feed_kg_day", feed_kg_day),
                        ("system_water_m3", system_water_m3), ("fish_side_water_m3", fish_side_water_m3),
                        ("et_l_per_kg_fresh", et_l_per_kg_fresh),
                        ("evaporation_fraction_per_day", evaporation_fraction_per_day),
                        ("sludge_l_per_kg_feed", sludge_l_per_kg_feed), ("flush_fraction", flush_fraction),
                        ("exchange_fraction_per_day", exchange_fraction_per_day), ("grow_area_m2", grow_area_m2),
                        ("crop_et_l_per_m2_day", crop_et_l_per_m2_day), ("cooling_l_per_day", cooling_l_per_day)):
        if value is not None and value < 0:
            raise ValueError(f"{name} must be >= 0")

    def times(a, b):
        return a * b if a is not None and b is not None else None

    fish_side = fish_side_water_m3 or 0.0
    feed = feed_kg_day or 0.0
    if crop_et_l_per_m2_day is not None and grow_area_m2 is not None:
        transpiration, transpiration_basis = grow_area_m2 * crop_et_l_per_m2_day, "site_climate"
    else:
        transpiration = times(plant_kg_yr / 365.0 if plant_kg_yr is not None else None, et_l_per_kg_fresh)
        transpiration_basis = "per_kg_fresh"
    terms = {
        "transpiration_l": transpiration,
        # No fish water, no fish-side evaporation or sludge: 0 needs no rate.
        "evaporation_l": 0.0 if fish_side == 0 else times(fish_side * 1000.0, evaporation_fraction_per_day),
        "sludge_l": 0.0 if feed == 0 else times(feed, sludge_l_per_kg_feed),
        "flush_l": 0.0 if not flush_fraction else times(transpiration, flush_fraction),
        "exchange_l": 0.0 if not exchange_fraction_per_day else times(
            system_water_m3 * 1000.0 if system_water_m3 is not None else None, exchange_fraction_per_day),
        "cooling_l": cooling_l_per_day,
    }
    missing = [k for k in TERMS if terms[k] is None]
    total = None if missing else sum(terms.values())
    both_kg = (plant_kg_yr or 0.0) + (fish_kg_yr or 0.0)
    return {
        "terms_l_per_day": {k: (round(v, 1) if v is not None else None) for k, v in terms.items()},
        "missing_terms": missing,
        "transpiration_basis": transpiration_basis,
        "total_l_per_day": round(total, 1) if total is not None else None,
        "total_m3_per_yr": round(total * 365.0 / 1000.0, 2) if total is not None else None,
        "fraction_of_system_volume_per_day": (round(total / (system_water_m3 * 1000.0), 5)
                                              if total is not None and system_water_m3 else None),
        "l_per_kg_plant": _r(_per_kg(total, plant_kg_yr)),
        "l_per_kg_fish": _r(_per_kg(total, fish_kg_yr)),
        "l_per_kg_plant_and_fish": _r(_per_kg(total, both_kg)),
        "allocation_note": "One volume of water grows both plants and fish: per kg plant and per kg fish "
                           "each give all the water to one product. Do not add them.",
    }


def _r(value: float | None) -> float | None:
    return round(value, 1) if value is not None else None
