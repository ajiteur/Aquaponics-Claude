"""Fish life stages: stage by weight, density limit, move-and-grade day, and oxygen use by size.

Candidate model, pending review (Approval Batch 036). Data: data/knowledge/models/fish_stage_models.json.
Every number comes from that file, which points to the truths behind it.

    stage_for_weight(species, g)             stage name from the weight bands
    density_limit(species, context)          tank density limit (kg/m3) for a system context
    oxygen_use(species, g, temp_c)           fish respiration, mg O2 per kg fish per hour
    stage_plan(...)                          grow one cohort day by day (tilapia growth model) and
                                             report when each phase ends, when the tank reaches its
                                             density limit (move or split day), and oxygen use then

The stage plan holds the fish count fixed; deaths are in src/fish_mortality.py (Batch 043).
Oxygen use is fish respiration only (no biofilter or plant roots). Scenario estimate, not validated. Not fish safety, aeration adequacy or
total oxygen demand.

Usage (from the aquaponics-project folder):
    python src/fish_stages.py [--start-g 50] [--target-g 500] [--fish 100] [--tank-l 2000] [--temp 28]
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "fish_stage_models.json"
LABEL = "Scenario estimate, not validated."


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def species_entry(species: str, model: dict) -> dict:
    """Accept the catalog key ('tilapia') or the simulation id ('fish_tilapia')."""
    key = species[len("fish_"):] if species.startswith("fish_") else species
    if key not in model["species"]:
        raise KeyError(f"no life-stage data for {species}")
    return model["species"][key]


def stage_for_weight(species: str, weight_g: float, model: dict | None = None) -> str:
    model = model or load_model()
    for band in species_entry(species, model)["stages_by_weight_g"]["stages"]:
        if weight_g >= band["min_g"] and (band["max_g"] is None or weight_g < band["max_g"]):
            return band["stage"]
    raise ValueError(f"no stage for {weight_g} g")


def density_context(scenario: dict | None, model: dict) -> str:
    chosen = ((scenario or {}).get("system") or {}).get("fish_density_context")
    return chosen or model["density_context_choice"]["default_context"]


def density_limit(species: str, context: str, model: dict | None = None) -> dict:
    """{low, high, kind, fact_ids} for the context; the move trigger is 'high'."""
    model = model or load_model()
    limits = species_entry(species, model)["density_limit_kg_m3_by_context"]
    if context not in limits:
        raise KeyError(f"no density limit for {species} in context {context}")
    return limits[context]


def _interp(x: float, xs: list[float], ys: list[float]) -> float:
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for x0, x1, y0, y1 in zip(xs, xs[1:], ys, ys[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return ys[-1]


def oxygen_use(species: str, weight_g: float, temp_c: float, model: dict | None = None) -> dict:
    """Fish respiration in mg O2/kg/h from the size-by-temperature table; None where the data is a gap."""
    model = model or load_model()
    spec = species_entry(species, model)["oxygen_consumption_mg_per_kg_h"]
    if spec["status"] != "table":
        return {"mg_per_kg_h": None, "in_measured_range": False, "basis": spec["gap"], "fact_ids": spec["fact_ids"]}
    weights, temps = spec["weights_g"], spec["temperatures_c"]
    logw = [math.log(w) for w in weights]
    by_temp = [_interp(math.log(max(weight_g, 1e-9)), logw, row) for row in spec["values"]]
    value = _interp(temp_c, temps, by_temp)
    inside = weights[0] <= weight_g <= weights[-1] and temps[0] <= temp_c <= temps[-1]
    return {"mg_per_kg_h": round(value, 1), "in_measured_range": inside,
            "basis": spec["method"] if inside else "outside the measured range: nearest table edge held",
            "fact_ids": spec["fact_ids"]}


def oxygen_kg_per_day(species: str, weight_g: float, temp_c: float, biomass_kg: float,
                      model: dict | None = None) -> float | None:
    rate = oxygen_use(species, weight_g, temp_c, model)["mg_per_kg_h"]
    return None if rate is None else round(rate * biomass_kg * 24.0 / 1e6, 4)


def stage_plan(species: str, start_g: float, target_g: float, fish_count: int, tank_volume_l: float,
               temp_c: float, context: str | None = None, max_days: int = 730, model: dict | None = None,
               growth_model: dict | None = None) -> dict:
    """Grow one cohort at a fixed temperature with the tilapia growth model (size-table feed, mid).

    Reports the day each stage starts, the move-or-split day (biomass reaches the density limit of the
    tank), the harvest day (target weight), and oxygen use on those days."""
    import fish_growth  # same folder

    model = model or load_model()
    if species_entry(species, model) is not species_entry("tilapia", model):
        raise ValueError("daily growth is modelled for tilapia only; carp has stage data but no growth model")
    growth_model = growth_model or fish_growth.load_model()
    context = context or model["density_context_choice"]["default_context"]
    limit = density_limit(species, context, model)
    volume_m3 = tank_volume_l / 1000.0

    def point(day: int, w: float) -> dict:
        biomass = w * fish_count / 1000.0
        return {"day": day, "weight_g": round(w, 1), "biomass_kg": round(biomass, 2),
                "density_kg_m3": round(biomass / volume_m3, 2),
                "fish_o2_kg_per_day": oxygen_kg_per_day(species, w, temp_c, biomass, model)}

    w, stage = start_g, stage_for_weight(species, start_g, model)
    stage_starts = [{"stage": stage, **point(0, w)}]
    move_day = harvest = None
    for day in range(1, max_days + 1):
        feed_g = w * fish_growth.feeding_rate_pct(w, growth_model, "mid") / 100.0
        w += fish_growth.fish_day(feed_g, w, temp_c, growth_model)["gain_g"]
        s = stage_for_weight(species, w, model)
        if s != stage:
            stage = s
            stage_starts.append({"stage": s, **point(day, w)})
        if move_day is None and w * fish_count / 1000.0 / volume_m3 >= limit["high"]:
            move_day = point(day, w)
        if w >= target_g:
            harvest = point(day, w)
            break
    return {
        "species": species, "start_g": start_g, "target_g": target_g, "fish_count": fish_count,
        "tank_volume_l": tank_volume_l, "water_temp_c": temp_c, "density_context": context,
        "density_limit_kg_m3": limit["high"], "density_limit_kind": limit["kind"], "density_fact_ids": limit["fact_ids"],
        "stage_starts": stage_starts,
        "move_or_split": move_day,
        "move_rule": model["move_rule"]["text"],
        "harvest": harvest,
        "tank_volume_needed_at_harvest_l": (round(harvest["biomass_kg"] / limit["high"] * 1000.0) if harvest else None),
        "mortality": "not applied in the stage plan: fish count held (deaths: src/fish_mortality.py)",
        "estimate_status": "scenario_estimate",
        "label": LABEL,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--species", default="tilapia")
    parser.add_argument("--start-g", type=float, default=50.0)
    parser.add_argument("--target-g", type=float, default=500.0)
    parser.add_argument("--fish", type=int, default=100)
    parser.add_argument("--tank-l", type=float, default=2000.0)
    parser.add_argument("--temp", type=float, default=28.0)
    parser.add_argument("--context", default=None)
    args = parser.parse_args()
    print(json.dumps(stage_plan(args.species, args.start_g, args.target_g, args.fish, args.tank_l, args.temp,
                                args.context), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
