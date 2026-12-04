"""Seedling nursery stage: days from sowing to transplant, nursery size, and transplant-readiness checks.

The crop models start on transplant day. This module adds the days before it. Inputs come from the
crop's entry in data/catalog/species_sizing_v0.json (sow_to_transplant_days,
nursery_cell_density_per_m2, transplant_readiness), so a new crop brings its own values.

Overlap rule: a separate nursery grows the next batch while the bed is still in production, so the
bed is replanted on harvest day and bed cycles per year stay 365 / cycle_days. Without a nursery
(seed sown in the bed), each planting holds the bed for the nursery days as well. The nursery
changes the calendar from sowing to harvest, not the bed yield per year.

Scenario estimate, not validated. Nursery area counts tray area only (no aisles or benches).
"""

from __future__ import annotations


def plan(sow_to_transplant_days: float | None, cycle_days: float | None, cuts_per_planting: float | None,
         plants_started_per_yr: float | None, plants_per_batch: float | None,
         cell_density_per_m2: float | None) -> dict:
    """Nursery timing and size for one crop. Any missing input gives None for what needs it."""
    sow, cycle, cuts = sow_to_transplant_days, cycle_days, cuts_per_planting or 1.0
    gaps = []
    if sow is None:
        gaps.append("nursery: sow_to_transplant_days missing for this crop")
    if cell_density_per_m2 is None:
        gaps.append("nursery: nursery_cell_density_per_m2 missing for this crop")
    with_nursery = 365.0 / cycle if cycle else None
    direct = 365.0 / (cycle + sow / cuts) if cycle and sow is not None else None
    steady = plants_started_per_yr * sow / 365.0 if plants_started_per_yr is not None and sow is not None else None
    area = lambda n: n / cell_density_per_m2 if n is not None and cell_density_per_m2 else None
    return {
        "sow_to_transplant_days": sow,
        "seed_to_first_harvest_days": sow + cycle if sow is not None and cycle else None,
        "bed_cycles_per_yr_with_nursery": with_nursery,
        "bed_cycles_per_yr_seeded_in_bed": direct,
        "nursery_overlap_gain_fraction": with_nursery / direct - 1.0 if with_nursery and direct else None,
        "seedlings_in_nursery_staggered": steady,
        "seedlings_per_batch": plants_per_batch,
        "nursery_tray_area_m2_staggered": area(steady),
        "nursery_tray_area_m2_one_batch": area(plants_per_batch),
        "gaps": gaps,
        "basis": "Bed cycles per year are unchanged by a nursery (replant on harvest day). Staggered: plants "
                 "started per year x nursery days / 365. One batch: the whole bed replanted at once. Tray area "
                 "only. Scenario estimate, not validated.",
    }


def readiness(readiness_entry: dict | None, sow_range: dict | None, plug_age_days: float,
              true_leaves: float | None = None, roots_visible: bool | None = None) -> list[dict]:
    """Each sourced check with its target and a result: 'ready', 'not_yet', 'over', 'not_measured' or 'gap'."""
    out = []
    for c in (readiness_entry or {}).get("checks", []):
        row = {"check": c["check"], "target": c.get("target"), "truths": c.get("truths", [])}
        if c.get("gap"):
            row.update(result="gap", gap=c["gap"])
        elif c["check"] == "plug_age_days":
            lo, hi = (sow_range or {}).get("low"), (sow_range or {}).get("high")
            row.update(value=plug_age_days, low=lo, high=hi,
                       result="not_measured" if lo is None else
                       "not_yet" if plug_age_days < lo else "over" if plug_age_days > hi else "ready")
        elif c["check"] == "true_leaves":
            row.update(value=true_leaves, low=c.get("low"), high=c.get("high"),
                       result="not_measured" if true_leaves is None else
                       "not_yet" if true_leaves < c["low"] else "over" if true_leaves > c["high"] else "ready")
        elif c["check"] == "roots_visible":
            row.update(value=roots_visible,
                       result="not_measured" if roots_visible is None else "ready" if roots_visible else "not_yet")
        else:
            row["result"] = "not_measured"
        out.append(row)
    return out
