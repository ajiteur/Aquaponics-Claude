"""Fish feeding schedule: how much feed per day, how many meals, at what clock times, and when to cut or stop.

Candidate model, pending review (Approval Batch 039). Data: data/knowledge/models/feeding_schedule_models.json.

    daily_plan(species_id, weight_g, count, water_temp_c, do_mg_l, nh3_n_mg_l)

Tilapia: ration = SRAC 282 size-table midpoint, capped at the fish's intake capacity (the high band x f_T x f_DO
x f_NH3 of the tilapia growth model), and 0 below the DO stop level (NCRAC 114). The plan offers no more than
the fish can eat.
Common carp: production-optimal ration from the FAO experimental table by weight and temperature (corroborated by
Huisman's tank trials, candidate Batch 047), a feed-efficient low case where sourced, 0 below the stop temperature
or at low DO, and at most 1 % of body weight between the DO stop and cut levels. Meals are spread evenly over a
daytime window.

Scenario estimate, not validated. Not fish safety.

Usage (from the aquaponics-project folder):
    python src/feeding_schedule.py --species tilapia --weight 80 --count 100 --temp 28 [--do 5.5]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import fish_growth

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "feeding_schedule_models.json"
BASIS = "feeding_schedule_v0 (candidate, Batch 039)"


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def species_key(species_id: str) -> str:
    return species_id.removeprefix("fish_")


def _band(bands: list[dict], weight_g: float) -> dict | None:
    return next((b for b in bands if weight_g >= b["min_g"] and (b["max_g"] is None or weight_g < b["max_g"])), None)


def meals_per_day(species: str, weight_g: float, model: dict) -> dict:
    band = _band(model["species"][species]["meals_per_day"]["bands"], weight_g)
    return {"default": band["default"], "low": band["low"], "high": band["high"], "fact_ids": band["fact_ids"]}


def meal_times(n: int, window: tuple[float, float]) -> list[str]:
    """n meals spread evenly from the window start to its end, as HH:MM clock times."""
    start, end = window
    hours = [start] if n <= 1 else [start + i * (end - start) / (n - 1) for i in range(n)]
    return [f"{int(h):02d}:{round((h % 1) * 60):02d}" for h in hours]


def pellet(species: str, weight_g: float, model: dict) -> str | None:
    band = _band(model["species"][species]["pellet_by_weight"]["bands"], weight_g)
    return band["pellet"] if band else None


def carp_table_pct(weight_g: float, temp_c: float, ration: dict) -> float:
    """FAO experimental carp table: % body weight a day for this weight and temperature (last column above 1 kg)."""
    return fish_growth.table_pct(weight_g, temp_c, ration)


def carp_efficient_pct(weight_g: float, temp_c: float, ration: dict) -> float | None:
    """Feed-efficient carp ration (% body weight a day) where a source gives one, else None."""
    return next((p["pct"] for p in ration["efficient_points"]["points"]
                 if p["min_g"] <= weight_g < p["max_g"] and p["min_c"] <= temp_c < p["max_c"]), None)


def ration(species: str, weight_g: float, temp_c: float, do_mg_l: float | None, nh3_n_mg_l: float | None,
           model: dict, growth_model: dict | None = None) -> dict:
    """Today's ration (% body weight), the full ration at good conditions, and why they differ."""
    entry, reasons = model["species"][species], []
    if species == "tilapia":
        gm = growth_model or fish_growth.load_model()
        full = fish_growth.feeding_rate_pct(weight_g, gm)
        f_t = fish_growth.temperature_factor(temp_c, gm)
        f_do = fish_growth.oxygen_factor(do_mg_l, weight_g, gm)
        f_nh3 = fish_growth.ammonia_factor(nh3_n_mg_l, gm)
        rules = entry["stop_rules"]
        capacity = fish_growth.intake_capacity_g(weight_g, temp_c, gm, do_mg_l, nh3_n_mg_l) / weight_g * 100.0
        today = min(full, capacity)
        if today < full:
            reasons.append(f"appetite today {capacity:.2f} % of body weight is below the size-table ration (f_T x{f_t:.2f}, "
                           f"f_DO x{f_do:.2f}, f_NH3 x{f_nh3:.2f}; no feed at or below 17 C)")
        elif f_t < 1.0:
            reasons.append(f"water {temp_c:g} C: appetite x{f_t:.2f} (f_T) still covers the size-table ration")
        if do_mg_l is not None and do_mg_l < rules["do_stop_below_mg_L"]["value"]:
            today = 0.0
            reasons.append(f"DO {do_mg_l:g} mg/L is below {rules['do_stop_below_mg_L']['value']:g}: stop feeding (FEED_0002)")
        elif do_mg_l is not None and do_mg_l < rules["do_reduce_below_mg_L"]["value"]:
            reasons.append(f"DO {do_mg_l:g} mg/L is below {rules['do_reduce_below_mg_L']['value']:g}: NCRAC advises a smaller "
                           f"ration but gives no amount (FEED_0002); the intake response for this fish size gives x{f_do:.2f} (f_DO)")
        return {"full_pct": full, "today_pct": today, "reasons": reasons, "confidence": "medium",
                "basis": "SRAC 282 size-table midpoint, capped at the fish's intake capacity (high band x f_T x f_DO x f_NH3)"}
    table = entry["ration"]
    full = max(carp_table_pct(weight_g, t, table) for t in (30.0, 24.0, 21.0, 18.0, 10.0))
    today = carp_table_pct(weight_g, temp_c, table)
    rules = entry["stop_rules"]
    stop = rules["temperature_stop_below_c"]["value"]
    do_stop, do_cut = rules["do_stop_at_or_below_mg_L"]["value"], rules["do_reduce_below_mg_L"]
    if temp_c < stop:
        today = 0.0
        reasons.append(f"water {temp_c:g} C is below {stop:g} C: carp stop feeding (FEED_0009)")
    elif today < full:
        reasons.append(f"water {temp_c:g} C: the table ration is lower than in warm water (FEED_0008, FEED_0013)")
    gm = growth_model or (fish_growth.load_model(species=species)
                          if (fish_growth.SPECIES_DIR / f"{species}.json").exists() else None)
    if gm and today > 0:
        # Candidate (Batch 057): offer no more than the growth model's intake capacity, as for tilapia.
        capacity = fish_growth.intake_capacity_g(weight_g, temp_c, gm, do_mg_l, nh3_n_mg_l) / weight_g * 100.0
        if capacity < today:
            today = capacity
            reasons.append(f"ration capped at the intake capacity {capacity:.2f} % of body weight "
                           f"(table x {gm['ration_response']['intake_capacity'].get('table_fraction', 1.0):g}, Huisman 1974 fit)")
    if do_mg_l is not None and do_mg_l <= do_stop:
        today = 0.0
        reasons.append(f"DO {do_mg_l:g} mg/L is at or below {do_stop:g}: stop feeding carp (FEED_0018, low confidence)")
    elif do_mg_l is not None and do_mg_l < do_cut["value"] and today > do_cut["cap_pct_bw"]:
        today = do_cut["cap_pct_bw"]
        reasons.append(f"DO {do_mg_l:g} mg/L is below {do_cut['value']:g}: ration capped at {do_cut['cap_pct_bw']:g} % "
                       f"of body weight (FEED_0018, low confidence)")
    efficient = carp_efficient_pct(weight_g, temp_c, table)
    reasons.append("carp ration is production-optimal (UQ-025 context split); "
                   + (f"the feed-efficient ration here is {efficient:g} % (FEED_0014)" if efficient is not None
                      else "no sourced feed-efficient ration for this size and temperature"))
    return {"full_pct": full, "today_pct": today, "reasons": reasons, "confidence": table.get("confidence", "low"),
            "efficient_pct": efficient,
            "basis": "FAO experimental carp table, corroborated by Huisman 1974 tank trials (production-optimal; UQ-025)"}


def daily_plan(species_id: str, weight_g: float, count: int, water_temp_c: float, do_mg_l: float | None = None,
               nh3_n_mg_l: float | None = None, window: tuple[float, float] | None = None, model: dict | None = None,
               growth_model: dict | None = None) -> dict:
    """The day's feeding plan for one fish batch."""
    model = model or load_model()
    species = species_key(species_id)
    if species not in model["species"]:
        raise KeyError(f"no feeding schedule for {species_id}")
    r = ration(species, weight_g, water_temp_c, do_mg_l, nh3_n_mg_l, model, growth_model)
    biomass_kg = weight_g * count / 1000.0
    feed_kg = biomass_kg * r["today_pct"] / 100.0
    meals = meals_per_day(species, weight_g, model)
    n = meals["default"] if feed_kg > 0 else 0
    warn = model["species"][species]["meals_per_day"].get("few_meals_warning")
    if warn and 0 < n <= warn["max_meals"] and r["today_pct"] > warn["above_pct"]:
        r["reasons"].append(f"{n} meals of a {r['today_pct']:g} % ration: with {warn['max_meals']} meals or fewer, rations above "
                            f"{warn['above_pct']:g} % wasted feed in a carp trial (FEED_0010)")
    win = tuple(window) if window else (model["feeding_window_h"]["start"], model["feeding_window_h"]["end"])
    share = r["today_pct"] / r["full_pct"] if r["full_pct"] else None
    status = "stopped" if feed_kg <= 0 else ("reduced" if share is not None and share < 1.0 else "full")
    return {
        "species": species,
        "ration_pct_bw": round(r["today_pct"], 4),
        "full_ration_pct_bw": round(r["full_pct"], 4),
        "appetite_share": None if share is None else round(share, 4),
        "feed_kg_per_day": round(feed_kg, 4),
        "meals_per_day": n,
        "meals_range": [meals["low"], meals["high"]],
        "meal_times": meal_times(n, win) if n else [],
        "feed_g_per_meal": round(feed_kg * 1000.0 / n, 1) if n else 0.0,
        "meal_length_min": model["meal_length_min"]["value"],
        "pellet": pellet(species, weight_g, model),
        "status": status,
        "reasons": r["reasons"],
        "confidence": r["confidence"],
        "efficient_ration_pct_bw": r.get("efficient_pct"),
        "basis": f"{BASIS}: {r['basis']}; meals {', '.join(meals['fact_ids'])}",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--species", default="tilapia")
    ap.add_argument("--weight", type=float, required=True)
    ap.add_argument("--count", type=int, default=1)
    ap.add_argument("--temp", type=float, required=True)
    ap.add_argument("--do", type=float)
    a = ap.parse_args()
    print(json.dumps(daily_plan(a.species, a.weight, a.count, a.temp, a.do), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
