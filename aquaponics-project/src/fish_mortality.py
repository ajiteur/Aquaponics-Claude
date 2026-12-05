"""Fish deaths: a daily background death rate per phase, plus event deaths past a lethal limit.

Candidate model, pending review (Approval Batch 043). Data: data/knowledge/models/fish_mortality_models.json.
Every number comes from that file, which points to the truths behind it.

    background_rate(species, g, case)     daily death share from cycle survival: 1 - S^(1/days)
    events(species, case, ...)             lethal-limit checks for free ammonia, low DO, cold and heat
    day_deaths(species, count, g, ...)     whole dead fish today, with the fractional carry to tomorrow

Cases: "low" (fewest deaths), "mid" and "high" (most deaths). Run all three as a range.
Scenario estimate, not validated. Not fish safety.

Usage (from the aquaponics-project folder):
    python src/fish_mortality.py [--species tilapia] [--g 100] [--fish 100] [--days 168]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "fish_mortality_models.json"
MODEL_ID = "fish_mortality_v0"
CASES = ("low", "mid", "high")
LABEL = "Scenario estimate, not validated. Not fish safety."


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def species_entry(species: str, model: dict) -> dict:
    """Accept the catalog key ('tilapia') or the simulation id ('fish_tilapia')."""
    key = species.removeprefix("fish_")
    if key not in model["species"]:
        raise KeyError(f"no mortality data for {species}")
    return model["species"][key]


def _pick(low_deaths: float, high_deaths: float, case: str) -> float:
    if case not in CASES:
        raise ValueError(f"unknown case {case!r}; use one of {CASES}")
    return {"low": low_deaths, "high": high_deaths, "mid": (low_deaths + high_deaths) / 2.0}[case]


def phase(species: str, weight_g: float, model: dict | None = None) -> str:
    model = model or load_model()
    return "nursery" if weight_g < species_entry(species, model)["phase_boundary_g"]["value"] else "growout"


def background_rate(species: str, weight_g: float, case: str = "mid", model: dict | None = None) -> float:
    model = model or load_model()
    if weight_g <= 0:
        raise ValueError("weight_g must be above 0")
    ph = species_entry(species, model)["background"][phase(species, weight_g, model)]
    return _pick(ph["low_deaths"]["daily_rate"], ph["high_deaths"]["daily_rate"], case)


def events(species: str, case: str = "mid", *, nh3_n_mg_l: float | None = None, do_min_mg_l: float | None = None,
           temp_c: float | None = None, model: dict | None = None) -> list[dict]:
    """Lethal-limit events today. A reading of None is not checked."""
    model = model or load_model()
    readings = {"nh3_n_mg_l": nh3_n_mg_l, "do_min_mg_l": do_min_mg_l, "temp_c": temp_c}
    hits = []
    for name, rule in species_entry(species, model)["events"].items():
        value = readings[rule["reading"]]
        if value is None:
            continue
        limit = _pick(rule["low_deaths"], rule["high_deaths"], case)
        past = value >= limit if rule["compare"] == "at_or_above" else (
            value < limit if rule["compare"] == "below" else value > limit)
        if past:
            share = 1.0 - 0.5 ** (24.0 / rule["test_hours"])
            hits.append({"event": name, "reading": round(value, 4), "limit": round(limit, 4), "unit": rule["unit"],
                         "death_share": round(share, 4), "fact_ids": rule["fact_ids"]})
    return hits


def day_deaths(species: str, count: int, weight_g: float, case: str = "mid", *, carry: float = 0.0,
               nh3_n_mg_l: float | None = None, do_min_mg_l: float | None = None, temp_c: float | None = None,
               model: dict | None = None) -> dict:
    """Dead fish today (whole fish). The fractional part goes to `carry` for tomorrow."""
    model = model or load_model()
    if count < 0:
        raise ValueError("count must be 0 or more")
    if count == 0:
        return {"deaths": 0, "carry": 0.0, "background_rate": 0.0, "events": [], "death_share": 0.0}
    bg = background_rate(species, weight_g, case, model)
    hits = events(species, case, nh3_n_mg_l=nh3_n_mg_l, do_min_mg_l=do_min_mg_l, temp_c=temp_c, model=model)
    survive = 1.0 - bg
    for h in hits:
        survive *= 1.0 - h["death_share"]
    expected = count * (1.0 - survive) + carry
    deaths = min(count, int(expected))
    return {"deaths": deaths, "carry": round(expected - deaths, 6), "background_rate": bg, "events": hits,
            "death_share": round(1.0 - survive, 6), "phase": phase(species, weight_g, model)}


def cycle_survival(species: str, weight_g: float, days: int, case: str = "mid", model: dict | None = None) -> float:
    """Survival over `days` at a constant weight's background rate (no events)."""
    return (1.0 - background_rate(species, weight_g, case, model)) ** days


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--species", default="tilapia")
    ap.add_argument("--g", type=float, default=100.0)
    ap.add_argument("--fish", type=int, default=100)
    ap.add_argument("--days", type=int, default=168)
    a = ap.parse_args()
    model = load_model()
    print(LABEL)
    for case in CASES:
        s = cycle_survival(a.species, a.g, a.days, case, model)
        print(f"{case:>4}: {phase(a.species, a.g, model)} rate {background_rate(a.species, a.g, case, model):.5f}/day,"
              f" survival {100 * s:.1f} % over {a.days} d, about {round(a.fish * (1 - s))} of {a.fish} fish die")


if __name__ == "__main__":
    main()
