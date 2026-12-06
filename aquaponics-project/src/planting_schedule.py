"""Planting schedule matched to staggered fish tanks: grow-bed area, planting groups, sowing dates and a nitrogen check.

From the fish side (tanks, stagger, feeding rule, water temperature) it finds the mean daily feed with
src/nitrogen_balance.py, then for each crop:

    area (method A)  mean feed / feeding rate ratio band (catalog, g feed / m2 / day)
    groups           ceil(crop cycle / planting interval); one group harvested each interval
    nursery          sow day = transplant day - nursery days; seedlings at once and tray area
    N check (B)      year-long nitrogen balance at that area; the largest area that keeps the mean nitrate
                     score at the floor (basil and lettuce, which have a crop-cycle profile)

Crop values come from data/catalog/species_sizing_v0.json, so a new crop needs only its catalog entry. Rules are in
data/knowledge/models/planting_schedule_models.json. Scenario estimate, not validated. Location-agnostic: the
inputs are water temperature, fish layout and crop, not a place or a calendar month.
"""
from __future__ import annotations

import copy
import json
import math
from pathlib import Path
from typing import Any

import nitrogen_balance as nb

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "data" / "knowledge" / "models" / "planting_schedule_models.json"
SIZING_PATH = ROOT / "data" / "catalog" / "species_sizing_v0.json"
LABEL = "scenario estimate, not validated"


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def catalog(path: Path = SIZING_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def sizing(kind: str, key: str, data: dict | None = None) -> dict:
    data = data or catalog()
    entry = next((x for x in data[kind] if x["species_key"] == key), None)
    if entry is None:
        raise KeyError(f"{key}: not in the species sizing catalog ({kind})")
    return entry["sizing"]


def pick(entry: dict | None, case: str) -> float | None:
    """low, high or mid (mean of low and high) of a catalog range."""
    if not entry or entry.get("low") is None:
        return None
    lo, hi = float(entry["low"]), float(entry["high"])
    return {"low": lo, "high": hi, "mid": (lo + hi) / 2.0}[case]


def unit_scenario(scenario: dict, fish_tank_volume_l: float | None) -> dict:
    """The scenario with the fish tank resized; added tank volume is added to the system water (Batch 041 C4)."""
    s = copy.deepcopy(scenario)
    if fish_tank_volume_l:
        old = s["system"]["fish_tank_volume_l"]
        s["system"]["fish_tank_volume_l"] = fish_tank_volume_l
        s["system"]["water_volume_l"] += fish_tank_volume_l - old
    return s


def fish_side(scenario: dict, feeding: dict, tanks: int, water_temp: Any = None) -> dict:
    """Mean, low and high daily feed over whole fish cycles, and the fish harvest rhythm (tilapia, daily engine)."""
    res = nb.run(copy.deepcopy(scenario), feeding, tanks=tanks, beds=1, water_temp=water_temp)
    feeds = [d["feed_g"] for d in res["daily"]]
    cyc = res["fish"]["cycle_days_stock_to_market"]
    return {
        "species": "tilapia", "basis": "src/nitrogen_balance.py year run",
        "tanks": tanks, "fish_per_tank": res["inputs"]["fish_per_tank"],
        "cycle_days_stock_to_market": cyc,
        "harvest_interval_days": round(cyc / tanks, 1) if cyc else None,
        "harvest_days": [h["day"] for h in res["fish"]["harvests"]],
        "harvest_kg_per_year": res["fish"]["harvest_kg_per_year"],
        "feed_g_day": {"mean": round(sum(feeds) / len(feeds), 1), "min": min(feeds), "max": max(feeds)},
    }


def carp_side(tank_volume_l: float, data: dict | None = None) -> dict:
    """Carp mean feed from catalog annual production x FCR (no daily carp model yet)."""
    s = sizing("fish", "common_carp", data)
    m3 = tank_volume_l / 1000.0
    lo = s["annual_production_kg_per_m3_tank"]["low"] * s["fcr"]["low"] * m3 * 1000.0 / 365.0
    hi = s["annual_production_kg_per_m3_tank"]["high"] * s["fcr"]["high"] * m3 * 1000.0 / 365.0
    return {"species": "common_carp", "basis": "catalog annual production x FCR x tank m3 / 365 (method A only)",
            "feed_g_day": {"mean": round((lo + hi) / 2.0, 1), "min": round(lo, 1), "max": round(hi, 1)},
            "harvest_interval_days": None}


def area_by_ratio(mean_feed_g: float, crop: str, data: dict | None = None) -> dict:
    """Method A: grow-bed m2 = mean feed / ratio. The high ratio gives the small area."""
    band = sizing("plants", crop, data)["feeding_rate_ratio_g_per_m2_day"]
    return {"ratio_band_g_m2_day": [band["low"], band["high"]],
            "small_m2": round(mean_feed_g / band["high"], 2),
            "mid_m2": round(mean_feed_g / pick(band, "mid"), 2),
            "large_m2": round(mean_feed_g / band["low"], 2)}


def schedule(crop: str, area_m2: float, interval_days: int, *, cycle_case: str = "mid", sow_case: str = "mid",
             model: dict | None = None, data: dict | None = None) -> dict:
    """Planting groups, plants, sowing rhythm, nursery lead time and tray area for one crop on area_m2."""
    model = model or load_model()
    s = sizing("plants", crop, data)
    cycle = pick(s["cycle_days"], cycle_case)
    cuts = int(pick(s.get("harvests_per_planting"), "mid") or 1)
    density = pick(s["planting_density_plants_per_m2"], "mid")
    sow_days = pick(s["sow_to_transplant_days"], sow_case)
    groups = math.ceil(cycle / interval_days)
    slot = groups * interval_days
    plants_per_group = round(area_m2 / groups * density)
    sow_every = interval_days * cuts
    sowings_at_once = math.ceil(sow_days / sow_every)
    nrule = model["nursery_rule"]
    spare = nrule["spare_seedlings"].get(crop)
    sow_factor = spare["sow_factor"] if spare else None
    seedlings = plants_per_group if sow_factor is None else math.ceil(plants_per_group * sow_factor)
    at_once = seedlings * sowings_at_once
    cells = s.get("nursery_cell_density_per_m2") or {}
    gaps = []
    if sow_factor is None:
        gaps.append(f"{crop}: no sourced germination or uniformity share; seedlings are the net transplant count")
    return {
        "crop": crop, "area_m2": round(area_m2, 2), "plants_per_m2": density,
        "cycle_days": cycle, "cycle_case": cycle_case, "cuts_per_planting": cuts,
        "planting_interval_days": interval_days, "groups": groups,
        "group_area_m2": round(area_m2 / groups, 2), "plants_per_group": plants_per_group,
        "plants_in_beds": plants_per_group * groups,
        "bed_slot_days": slot, "idle_or_late_harvest_days": round(slot - cycle, 1),
        "harvest_every_days": interval_days, "harvests_per_year": round(365.0 / interval_days, 1),
        "sow_every_days": sow_every, "sowings_per_year": round(365.0 / sow_every, 1),
        "nursery": {
            "lead_time_days": sow_days, "sow_case": sow_case,
            "sow_before_transplant_days": sow_days,
            "seed_to_first_harvest_days": sow_days + cycle,
            "sow_factor": sow_factor,
            "seedlings_per_sowing": seedlings,
            "sowings_in_nursery_at_once": sowings_at_once,
            "seedlings_in_nursery_at_once": at_once,
            "tray_area_m2": {"small": round(at_once / cells["high"], 2), "large": round(at_once / cells["low"], 2)}
            if cells.get("low") else None,
            "share_of_bed_plants": round(at_once / (plants_per_group * groups), 2) if plants_per_group else None,
            "anr_check_share": nrule["nursery_share_check"]["value"],
        },
        "gaps": gaps,
    }


def calendar(sched: dict, fish: dict, days: int) -> list[dict]:
    """Events from an empty grow bed (day 1 = first transplant): sow, transplant, cut, harvest, fish harvests."""
    ev = []
    step, slot, cuts = sched["planting_interval_days"], sched["bed_slot_days"], sched["cuts_per_planting"]
    lead = round(sched["nursery"]["lead_time_days"])
    for g in range(sched["groups"]):
        k, day = 0, 1 + g * step
        while day <= days:
            if k % cuts == 0:
                if k:
                    ev.append({"day": day, "event": "harvest", "group": g + 1})
                ev.append({"day": day - lead, "event": "sow", "group": g + 1})
                ev.append({"day": day, "event": "transplant", "group": g + 1})
            else:
                ev.append({"day": day, "event": "cut", "group": g + 1})
            k, day = k + 1, day + slot
    for d in fish.get("harvest_days", []):
        if d <= days:
            ev.append({"day": d, "event": "fish harvest and restock"})
    order = {"harvest": 0, "cut": 0, "transplant": 1, "sow": 2, "fish harvest and restock": 3}
    return sorted(ev, key=lambda x: (x["day"], order[x["event"]], x.get("group", 0)))


def uvi_exchange_l_per_m2_day() -> float:
    """UVI water exchange per m2 of grow bed: 1.5 % a day of the UVI anchor's water volume per m2 (nitrate sinks model)."""
    smod = nb.nitrate_sinks.load_model()
    return (smod["water_exchange"]["fraction_of_system_volume_per_day"]
            * smod["residual_loss"]["calibration"]["anchors"]["water_volume_l_per_m2_grow_area"])


def n_check(scenario: dict, feeding: dict, tanks: int, crop_scenario_density: float, area_m2: float, groups: int,
            water_temp: Any = None, exchange_l_per_m2_day: float | None = None) -> dict:
    """Method B reading at one area: nitrate score, TAN, NH3 and plant share of TAN over whole fish cycles.
    exchange_l_per_m2_day sets the daily water exchange per m2 of grow bed instead of the scenario's % of volume."""
    s = copy.deepcopy(scenario)
    if exchange_l_per_m2_day is not None:
        s["system"].setdefault("nitrate_sinks", {})["water_exchange_fraction_per_day"] = (
            exchange_l_per_m2_day * area_m2 / s["system"]["water_volume_l"])
    s["system"]["nitrification_surfaces"]["raft_grow_area_m2"] = round(area_m2, 3)
    s["plant_crop"]["plant_count"] = max(1, round(area_m2 * crop_scenario_density))
    res = nb.run(s, feeding, tanks=tanks, beds=groups, water_temp=water_temp)
    return {"area_m2": round(area_m2, 2), "plants": s["plant_crop"]["plant_count"],
            "mean_nitrate_score": res["plants"]["mean_nitrate_score"],
            "feed_g_m2_day": res["feed_ratio"]["mean_g_m2_day"],
            "max_tan_mg_L": res["water"]["max_tan_mg_L"], "max_nh3_mg_L": res["water"]["max_nh3_mg_L"],
            "plant_uptake_share_of_tan": res["plant_uptake_share_of_tan"],
            "plant_harvest_kg_per_m2_year": res["plants"]["harvest_kg_per_m2_year"]}


def nh3_warning(scenario: dict) -> float | None:
    """Free-ammonia warning level (mg/L NH3) from the scenario fish's own profile."""
    category, filename = nb.simulate_day.species_id_to_filename(scenario["fish_batch"]["species_id"])
    chem = nb.simulate_day.load_json(nb.simulate_day.SPECIES_DIR / category / filename).get("chemistry_response", {})
    return chem.get("unionized_nh3_warning_mg_L")


def n_window(scenario: dict, feeding: dict, tanks: int, density: float, groups: int, floor: float,
             lo: float, hi: float, water_temp: Any = None, steps: int = 12,
             exchange_l_per_m2_day: float | None = None) -> dict:
    """Method B: the grow-bed area window the nitrogen balance allows.

    The raft is also the biofilter surface, so a small area lets TAN build up, and a large area draws nitrate down.
    bottom = smallest area in [lo, hi] at which free NH3 stays at or below the fish warning level all year;
    top = largest area at or above the bottom at which the mean nitrate score stays at or above the floor."""
    check = lambda a: n_check(scenario, feeding, tanks, density, a, groups, water_temp, exchange_l_per_m2_day)
    warn = nh3_warning(scenario)

    def search(ok, a, b, want_low):
        for _ in range(steps):
            m = (a + b) / 2.0
            if ok(m) == want_low:
                b = m
            else:
                a = m
        return b if want_low else a

    nh3_ok = lambda a: check(a)["max_nh3_mg_L"] <= warn
    if not nh3_ok(hi):
        return {"bottom_m2": None, "top_m2": None, "nh3_warning_mg_L": warn,
                "note": f"free NH3 above the warning level even at {hi} m2"}
    bottom = lo if nh3_ok(lo) else search(nh3_ok, lo, hi, True)
    n_ok = lambda a: check(a)["mean_nitrate_score"] >= floor
    if not n_ok(bottom):
        top, note = None, (f"no area keeps both: at the NH3-safe minimum {round(bottom, 2)} m2 the mean nitrate score is "
                           f"{check(bottom)['mean_nitrate_score']} (< {floor}); nitrate is held down by the loss terms")
    elif n_ok(hi):
        top, note = hi, f"nitrate score holds up to the search limit {hi} m2"
    else:
        top, note = search(n_ok, bottom, hi, False), None
    return {"bottom_m2": round(bottom, 2), "top_m2": round(top, 2) if top else None, "nh3_warning_mg_L": warn,
            "note": note, "reading_at_bottom": check(bottom), "reading_at_top": check(top) if top else None}


def plan_crop(crop: str, fish: dict, interval_days: int, *, scenario: dict | None = None, feeding: dict | None = None,
              tanks: int = 1, water_temp: Any = None, model: dict | None = None, data: dict | None = None) -> dict:
    """Method A area and schedule (low and high cycle cases), plus method B when a crop scenario is given."""
    model = model or load_model()
    data = data or catalog()
    area = area_by_ratio(fish["feed_g_day"]["mean"], crop, data)
    out = {"crop": crop, "method_a": area,
           "schedule": {case: schedule(crop, area["mid_m2"], interval_days, cycle_case=case, sow_case=case,
                                       model=model, data=data) for case in ("low", "high")}}
    band = area["ratio_band_g_m2_day"]
    fmin, fmax = fish["feed_g_day"]["min"], fish["feed_g_day"]["max"]
    out["feed_swing_at_mid_area_g_m2_day"] = {"min": round(fmin / area["mid_m2"], 1), "max": round(fmax / area["mid_m2"], 1),
                                             "inside_band": band[0] <= fmin / area["mid_m2"] and fmax / area["mid_m2"] <= band[1]}
    if scenario is not None:
        floor = model["area_rule"]["nitrate_score_floor"]["value"]
        density = scenario["plant_crop"]["plant_count"] / scenario["system"]["nitrification_surfaces"]["raft_grow_area_m2"]
        groups = out["schedule"]["low"]["groups"]
        out["method_b"] = {}
        for basis, ex in (("scenario_pct_of_volume", None), ("uvi_litres_per_m2", uvi_exchange_l_per_m2_day())):
            w = n_window(scenario, feeding, tanks, density, groups, floor, lo=area["small_m2"] / 4.0,
                         hi=area["large_m2"] * 2.0, water_temp=water_temp, exchange_l_per_m2_day=ex)
            at_a = n_check(scenario, feeding, tanks, density, area["mid_m2"], groups, water_temp, ex)
            inside = w["bottom_m2"] is not None and w["top_m2"] is not None and w["bottom_m2"] <= area["mid_m2"] <= w["top_m2"]
            near = [x for x in (w["bottom_m2"], w["top_m2"]) if x]
            gap = min(abs(x / area["mid_m2"] - 1.0) for x in near) if near else None
            out["method_b"][basis] = {**w, "exchange_l_per_m2_day": round(ex, 2) if ex else None,
                                      "nitrate_score_floor": floor, "reading_at_method_a_mid": at_a,
                                      "method_a_mid_inside_window": inside,
                                      "agree_within_20pct": bool(inside or (gap is not None and gap <= 0.2))}
        out["method_b"]["water_l_per_m2_at_method_a_mid"] = round(scenario["system"]["water_volume_l"] / area["mid_m2"], 1)
    else:
        out["method_b"] = {"area_m2": None, "note": f"{crop}: no crop-cycle profile; method A only"}
    return out


def mix(total_m2: float, shares: dict[str, float], interval_days: int, model: dict | None = None,
        data: dict | None = None) -> dict:
    """Split one grow area between crops by the user's shares (mid cycle case)."""
    total = sum(shares.values())
    return {crop: schedule(crop, total_m2 * share / total, interval_days, model=model, data=data)
            for crop, share in shares.items()}
