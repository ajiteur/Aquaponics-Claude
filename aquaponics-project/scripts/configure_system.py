#!/usr/bin/env python3
"""Assemble an aquaponics system from catalog parts and report cost of production per kg.

You pick a region, a fish, a plant, a grow architecture, one part per category
and a target (grow area or plant output). The configurator sizes the system
with the sizing rules in the component catalog, prices each part, spreads build
cost over its lifetime, adds running costs, and reports:

    cost per kg of plant output, split by component (with each line's share)
    plant and fish output, feed, water, energy, and minimum area
    cheaper (or dearer) alternatives in each category, with their trade-offs
    every input that is missing, so gaps stay visible

Optionally it runs the crop-cycle simulator on the sized system as a cross-check.

A build can also be costed as a no-fish hydroponic baseline (build["system_type"] =
"hydroponic_no_fish"): the same grow unit, structure and site, with no fish, feed, fish tank,
solids filter or biofilter, raft air only, a hydroponic yield ratio on the plant yield and the
crop's nitrogen bought as fertiliser salts. scripts/fish_loop_check.py sets the two side by side.

A build can also be costed as decoupled aquaponics (build["system_type"] = "decoupled"): the fish
loop is a RAS with its own biofilter and pH, and it sends water one way to a separate plant loop
with its own pump. The plant loop runs at the hydroponic yield (GM_0001 ratio) on fish water plus
top-up salts: the hydroponic recipe less the share fish water replaces (Monsees et al. 2019).
scripts/decoupled_loop_check.py sets coupled, decoupled and no-fish units side by side.

All output is a scenario estimate, not validated. It is a cost-of-production
estimate from candidate inputs: not profit, viability or a quote. Missing
inputs are left out of the totals and listed; they are never filled in.

Usage (from the aquaponics-project folder):
    python scripts/configure_system.py <build.json> [--out result.json]
    python run.py <run name>          (a run file with a "configurator" block)
Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import math
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENTS = PROJECT_ROOT / "data" / "catalog" / "components_v0.json"
DEFAULT_SPECIES = PROJECT_ROOT / "data" / "catalog" / "species_sizing_v0.json"
DEFAULT_LOCATIONS = PROJECT_ROOT / "data" / "scenarios" / "unit_configuration_candidates_v0.json"
CROP_CYCLE_SCRIPT = PROJECT_ROOT / "src" / "simulate_crop_cycle.py"
HEAT_DEMAND_SCRIPT = PROJECT_ROOT / "src" / "heat_demand.py"
OXYGEN_SCRIPT = PROJECT_ROOT / "src" / "oxygen_aeration.py"
WATER_BALANCE_SCRIPT = PROJECT_ROOT / "src" / "water_balance.py"
NURSERY_SCRIPT = PROJECT_ROOT / "src" / "nursery.py"
REFERENCE_ET_SCRIPT = PROJECT_ROOT / "src" / "reference_et.py"
EVAPORATIVE_COOLING_SCRIPT = PROJECT_ROOT / "src" / "evaporative_cooling.py"
LABOUR_HOURS_SCRIPT = PROJECT_ROOT / "src" / "labour_hours.py"
SPECIES_LEGAL_SCRIPT = PROJECT_ROOT / "src" / "species_legal.py"
DAYS_IN_MONTH = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
BASE_SIM_SCENARIO = PROJECT_ROOT / "data" / "simulation" / "scenarios" / "basil_raft_crop_cycle.json"

CASES = ("low_cost", "mid", "high_cost")
SYSTEM_TYPES = ("aquaponic", "hydroponic_no_fish", "decoupled")
NUTRIENT_SALT_LABELS = {
    "calcium_nitrate": "calcium nitrate",
    "potassium_nitrate": "potassium nitrate",
    "monopotassium_phosphate": "monopotassium phosphate (MKP)",
    "magnesium_sulphate": "magnesium sulphate",
    "ammonium_nitrate": "ammonium nitrate",
}
LABEL = "Scenario estimate, not validated."
SCOPE_NOTE = (
    "Cost of production from candidate inputs. Build cost is spread straight-line over each part's "
    "life with no interest. Logistics, packaging, marketing, land, permits, insurance and financing "
    "are not included. Not profit, viability or a quote."
)


class ConfigError(Exception):
    """A problem in a build file or catalog that the user can fix."""


# --- helpers ----------------------------------------------------------------

def project_path(p: str | Path) -> Path:
    path = Path(p)
    return path if path.is_absolute() else PROJECT_ROOT / path


def rel(path: Path) -> str:
    try:
        return path.resolve().relative_to(PROJECT_ROOT).as_posix()
    except ValueError:
        return str(path)


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ConfigError(f"File not found: {rel(path)}")
    except json.JSONDecodeError as exc:
        raise ConfigError(f"{rel(path)} is not valid JSON (line {exc.lineno}): {exc.msg}")


def as_range(value: Any) -> dict | None:
    """Accept a number, a {low, high} dict or None. Returns {low, high, ...} or None."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return {"low": float(value), "high": float(value)}
    if isinstance(value, dict):
        if "value" in value and "low" not in value:
            return as_range(value["value"]) if value["value"] is not None else None
        if value.get("low") is None or value.get("high") is None:
            return None
        return value
    raise ConfigError(f"Expected a number or {{low, high}}, got {value!r}")


def pick(rng: dict | None, case: str, favourable: str | None) -> float | None:
    """Value for a case. favourable='low' means a lower value lowers cost per kg."""
    if rng is None:
        return None
    lo, hi = float(rng["low"]), float(rng["high"])
    if case == "mid" and rng.get("mid") is not None:
        # A range may carry its own central value (a meta-analysis point inside its CI, say).
        return float(rng["mid"])
    if case == "mid" or favourable is None:
        return (lo + hi) / 2
    good = lo if favourable == "low" else hi
    bad = hi if favourable == "low" else lo
    return good if case == "low_cost" else bad


TAX_VIEWS = ("as_listed", "incl_vat", "excl_vat")
TAX_VIEW_NOTES = {
    "as_listed": "every price as its source lists it (some with VAT/GST, some without)",
    "incl_vat": "every price with VAT/GST, as a buyer who cannot reclaim it pays",
    "excl_vat": "every price without VAT/GST, as a VAT/GST-registered business that reclaims it pays",
}


def apply_tax(rng: dict | None, tax: dict | None, build: dict | None, label: str, gaps: set | None) -> dict | None:
    """Put a price on the build's tax view (build['tax_view']; 'as_listed' by default, which changes nothing).

    A price carries a tax tag: {vat_included: true | false | null, vat_rate: fraction | null, ...}.
    VAT here means any value-added or goods-and-services tax (BTW, GST). Only VAT is moved; other
    taxes stay as listed (see the tag's other_taxes_included). A price whose tag does not say
    whether VAT is in it, or at what rate, is used as listed and reported as a tax gap.
    """
    view = (build or {}).get("tax_view", "as_listed")
    if rng is None or view == "as_listed":
        return rng
    tax = tax or {}
    if tax.get("vat_applicable") is False:
        return rng
    inc = tax.get("vat_included")
    if inc is None:
        if gaps is not None:
            gaps.add(f"tax: VAT basis not recorded for {label}, used as listed")
        return rng
    if (view == "excl_vat") != bool(inc):
        return rng
    rate = tax.get("vat_rate")
    if rate is None:
        if gaps is not None:
            gaps.add(f"tax: VAT rate not recorded for {label}, used as listed")
        return rng
    f = 1.0 / (1.0 + float(rate)) if inc else 1.0 + float(rate)
    out = {**rng, "low": float(rng["low"]) * f, "high": float(rng["high"]) * f}
    if rng.get("mid") is not None:
        out["mid"] = float(rng["mid"]) * f
    return out


def r(x: float | None, nd: int = 2) -> float | None:
    return None if x is None else round(x, nd)


# --- catalog access ---------------------------------------------------------

class Catalog:
    def __init__(self, components: dict, species: dict, locations: dict):
        self.components_doc = components
        self.species_doc = species
        self.locations = locations.get("locations", {})
        self.location_sources = locations.get("sources", {})
        self.by_id = {}
        for c in components.get("components", []):
            if c["component_id"] in self.by_id:
                raise ConfigError(f"Duplicate component_id in catalog: {c['component_id']}")
            self.by_id[c["component_id"]] = c
        self.rules = components.get("design_rules", {})
        self.running = {}
        for item in components.get("running_inputs", []):
            key = (item["input_id"], item["region"])
            # A price can hold several sales channels (bulk, live direct ...). The one marked
            # scenario_case "base" is the default here; scripts/break_even_view.py picks by channel.
            if key in self.running and item.get("scenario_case") != "base":
                continue
            self.running[key] = item
        self.labour_regimes = {x["regime_id"]: x for x in components.get("labour_regimes", [])}
        self.fish = {f["species_key"]: f for f in species.get("fish", [])}
        self.plants = {p["species_key"]: p for p in species.get("plants", [])}

    def component(self, cid: str) -> dict:
        if cid not in self.by_id:
            raise ConfigError(f"Unknown component '{cid}'. See data/catalog/components_v0.json for ids.")
        return self.by_id[cid]

    def alternatives(self, comp: dict, region: str, architecture: str) -> list[dict]:
        out = []
        for c in self.by_id.values():
            if c["component_id"] == comp["component_id"] or c["category"] != comp["category"]:
                continue
            if c.get("role", c["category"]) != comp.get("role", comp["category"]):
                continue
            if c["region"] not in (region, "any"):
                continue
            arch = c.get("architectures")
            if arch and architecture not in arch:
                continue
            out.append(c)
        return out


# --- site models ------------------------------------------------------------
# Opt-in through the build's "site_models" block, so older builds are unchanged. Each model
# turns a site (climate, structure, source water) into a range the costing uses:
#   heat_demand          greenhouse heat from src/heat_demand.py (replaces the transferred
#                        greenhouse_heat_demand_m3_gas_per_m2_yr running input)
#   cooling              how fan-pad would run at the site; counted only when the structure has
#                        fan-pad (cooling_method): electricity per m2 (heat model's Karnataka record)
#                        and pad water per m2 from monthly Tmax and afternoon RH (Batch 032)
#   light_limited_yield  plant yield x the crop's light factor, from monthly DLI inside the cover
#   ph_base_dosing       base bought per kg of feed (UQ-019: mid credits no returns) at the base price
#   oxygen_balance       oxygen demand from feed and aeration kWh from src/oxygen_aeration.py;
#                        reported beside the aeration parts, or used for their electricity
#                        when apply_to_aeration_energy is true

def water_line(s: dict, fmt) -> str:
    w = s.get("water_balance") or {}
    t = w.get("terms_l_per_day") or {}
    return (f"    water {fmt(w.get('total_l_per_day'), 0)} L/day ({fmt((w.get('fraction_of_system_volume_per_day') or 0) * 100, 2)}%"
            f" of system water): transpiration {fmt(t.get('transpiration_l'), 0)}, evaporation {fmt(t.get('evaporation_l'), 0)},"
            f" sludge {fmt(t.get('sludge_l'), 0)}, flush {fmt(t.get('flush_l'), 0)}, exchange {fmt(t.get('exchange_l'), 0)},"
            f" fan-pad cooling {fmt(t.get('cooling_l'), 0)}"
            f" [transpiration basis: {w.get('transpiration_basis', 'n/a')}]"
            f" | L/kg plant {fmt(w.get('l_per_kg_plant'), 0)}, fish {fmt(w.get('l_per_kg_fish'), 0)},"
            f" both {fmt(w.get('l_per_kg_plant_and_fish'), 0)} (shared water: do not add)")


def labour_task_hours(build: dict, drivers: dict, case: str, labour: dict, gaps: set) -> float | None:
    """Owner hours per year from the task model (src/labour_hours.py, candidate, Batch 052). Hours only."""
    import sys
    if str(PROJECT_ROOT / "src") not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT / "src"))
    lh = load_module(LABOUR_HOURS_SCRIPT, "labour_hours")
    unit = lh.unit_inputs(build["plant"], drivers["grow_area_m2"], fish_batches_per_yr=build.get("fish_batches_per_yr"))
    unit["plant_kg_per_yr"] = drivers["plant_kg_yr"]
    res = lh.unit_hours(unit)
    if build.get("fish_batches_per_yr") is None:
        gaps.add("labour task model: fish_batches_per_yr not given, so fish stocking hours are not counted")
    labour["task_model"] = {"hours_per_week": res["hours_per_week"], "minutes_per_day": res["minutes_per_day"],
                            "top_tasks": [t["label"] for t in res["tasks"][:3]],
                            "gaps": [g["task_id"] for g in res["gaps"]]}
    return res["hours_per_year"][{"low_cost": "low", "high_cost": "high"}.get(case, "mid")]


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def interp_points(points: list, x: float, above_last: float) -> float:
    if x >= points[-1][0]:
        return float(above_last)
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0) if x1 > x0 else y1
    return float(points[0][1])


def light_response_for(plant: dict) -> dict | None:
    ref = plant.get("canon_ref")
    if not ref:
        return None
    path = project_path(ref)
    if not path.exists():
        return None
    canon = json.loads(path.read_text(encoding="utf-8"))
    return (canon.get("yield_response_model") or {}).get("light_response")


MOL_PER_UMOL_S_HOUR = 0.0036  # 1 umol/m2/s for 1 h = 0.0036 mol/m2


def supplemental_lighting(catalog: Catalog, build: dict, spec: dict, site: dict, light: dict | None) -> dict | None:
    """Grow lights as a component with a switch-on rule and a supplement level.

    Rule, month by month: lamps run only in months whose natural DLI inside the cover is below
    switch_on_below_dli (and, if given, only in the listed months). In a lit month they add
    fill_fraction x (target DLI - natural DLI), capped by what the installed intensity can give in
    max_lamp_hours_per_day. Installed intensity (umol/m2/s at the canopy) is the build's value or,
    if not set, the intensity that meets the darkest lit month's need (dim end of the light range)
    in the maximum hours. Only a fraction of fixture photons lands on the growing area (walls,
    aisles, edges): photon_utilisation_fraction, from the build or the catalog design rule
    lamp_photon_utilisation_fraction. Fixtures and electricity are sized on fixture photons =
    canopy photons / utilisation; electricity = fixture photons / fixture efficacy (PPF / watts).
    Lamp photons are assumed to count like sunlight on the crop's DLI curve (not sourced; see the
    caveat in the result). Ranges: 'low' = dim end of the light model, 'high' = bright end.
    """
    if site.get("light") is None:
        site["gaps"].append("supplemental lighting not applied: it needs site_models.light_limited_yield (natural DLI)")
        return None
    if not spec.get("fixture"):
        raise ConfigError("site_models.supplemental_lighting needs 'fixture' (a lighting component id).")
    fixture = catalog.component(spec["fixture"])
    if fixture["category"] != "lighting":
        raise ConfigError(f"site_models.supplemental_lighting.fixture '{fixture['component_id']}' is not a lighting part.")
    if fixture["region"] not in (build["region"], "any"):
        raise ConfigError(f"Lighting part '{fixture['component_id']}' is priced for {fixture['region']}, not {build['region']}.")
    ppf = as_range(fixture.get("photon_output_umol_s"))
    watts = as_range((fixture.get("energy") or {}).get("power_w_per_unit"))
    if ppf is None or watts is None:
        site["gaps"].append(f"supplemental lighting not applied: {fixture['component_id']} has no photon output or power rating")
        return None
    if spec.get("photon_utilisation_fraction") is not None:
        util = dict(as_range(spec["photon_utilisation_fraction"]), basis="set in the build")
    else:
        rule = catalog.rules.get("lamp_photon_utilisation_fraction")
        util = dict(as_range(rule), basis="catalog design rule lamp_photon_utilisation_fraction "
                    f"({rule.get('status', 'status not recorded')})") if rule else None
    if util is None:
        util = {"low": 1.0, "high": 1.0, "basis": "not set: every fixture photon assumed to reach the canopy"}
        site["gaps"].append("grow lights: no photon utilisation fraction (design rule lamp_photon_utilisation_fraction), "
                            "so lamp energy assumes every fixture photon reaches the canopy")
    if not 0.0 < float(util["low"]) <= float(util["high"]) <= 1.0:
        raise ConfigError("photon_utilisation_fraction must be a fraction above 0 and at most 1 (low <= high).")
    util["favourable"] = "high"
    points = light["points_dli_factor"]
    plateau = next((x for x, y in points if y >= light["above_last_point"]), points[-1][0])
    target = float(spec.get("target_dli_mol_m2_day", plateau))
    fill = float(spec.get("fill_fraction", 1.0))
    if not 0.0 <= fill <= 1.0:
        raise ConfigError("supplemental_lighting.fill_fraction must be between 0 and 1.")
    switch = float(spec.get("switch_on_below_dli", target))
    months_on = spec.get("months")
    max_h = spec.get("max_lamp_hours_per_day")
    if max_h is None:
        raise ConfigError("supplemental_lighting needs max_lamp_hours_per_day (a design choice: longest lamp day allowed).")
    max_h = float(max_h)
    if not 0 < max_h <= 24:
        raise ConfigError("supplemental_lighting.max_lamp_hours_per_day must be above 0 and at most 24.")
    monthly_in = site["light"]["monthly_inside_dli_mol_m2_day"]

    def wanted(nat: float, m: int) -> float:
        lit = nat < switch and (months_on is None or (m + 1) in months_on)
        return fill * max(0.0, target - nat) if lit else 0.0

    need = max(wanted(monthly_in[m]["dli_low"], m) for m in range(12))
    sized = spec.get("installed_ppfd_umol_m2_s") is None
    ppfd = need / (max_h * MOL_PER_UMOL_S_HOUR) if sized else float(spec["installed_ppfd_umol_m2_s"])
    cap = ppfd * max_h * MOL_PER_UMOL_S_HOUR

    ends, months = {}, []
    for end in ("low", "high"):
        factor = mol = 0.0
        on_months = []
        for m in range(12):
            nat = monthly_in[m][f"dli_{end}"]
            s = min(wanted(nat, m), cap)
            f = interp_points(points, nat + s, light["above_last_point"])
            factor += f * DAYS_IN_MONTH[m]
            mol += s * DAYS_IN_MONTH[m]
            if s > 0:
                on_months.append(m + 1)
            row = months[m] if end == "high" else {"month": m + 1}
            row.update({f"natural_dli_{end}": nat, f"lamp_dli_{end}": round(s, 2),
                        f"lamp_hours_per_day_{end}": round(s / (ppfd * MOL_PER_UMOL_S_HOUR), 2) if ppfd > 0 else 0.0,
                        f"factor_{end}": round(f, 3)})
            if end == "low":
                months.append(row)
        ends[end] = {"factor": factor / 365.0, "mol": mol, "on_months": on_months}
    natural_mol = {e: sum(monthly_in[m][f"dli_{e}"] * DAYS_IN_MONTH[m] for m in range(12)) for e in ("low", "high")}
    return {
        "fixture": fixture["component_id"],
        "fixture_ppf_umol_s": ppf,
        "fixture_power_w": watts,
        "fixture_efficacy_umol_per_j": {"low": round(ppf["low"] / watts["high"], 3), "high": round(ppf["high"] / watts["low"], 3)},
        "rule": {"target_dli_mol_m2_day": target, "fill_fraction": fill, "switch_on_below_dli": switch,
                 "months": months_on, "max_lamp_hours_per_day": max_h},
        "installed_ppfd_umol_m2_s": round(ppfd, 1),
        "installed_ppfd_basis": "sized to the darkest lit month (dim end) at the maximum lamp hours" if sized else "set in the build",
        "photon_utilisation_fraction": util,
        "fixture_ppfd_umol_m2_s": {"low": round(ppfd / float(util["high"]), 1), "high": round(ppfd / float(util["low"]), 1),
                                   "basis": "installed canopy intensity / photon utilisation fraction"},
        "annual_light_factor": {"low": round(ends["low"]["factor"], 4), "high": round(ends["high"]["factor"], 4), "favourable": "high"},
        "annual_light_factor_unlit": site["light"]["annual_light_factor"],
        "lamp_mol_m2_yr": {"low": round(min(ends["low"]["mol"], ends["high"]["mol"]), 1),
                           "high": round(max(ends["low"]["mol"], ends["high"]["mol"]), 1), "favourable": "low"},
        "lamp_share_of_crop_light": {e: round(ends[e]["mol"] / (ends[e]["mol"] + natural_mol[e]), 3) if ends[e]["mol"] else 0.0
                                     for e in ("low", "high")},
        "lit_months": {"low": ends["low"]["on_months"], "high": ends["high"]["on_months"]},
        "lamp_heat_credit": spec.get("lamp_heat_credit", "none"),
        "monthly": months,
        "caveat": f"Lamp photons reaching the canopy are counted like sunlight on the crop's DLI curve; "
                  f"{float(util['low']):.0%}-{float(util['high']):.0%} of fixture photons are assumed to reach the "
                  f"growing area ({util['basis']}). Lamp ageing and dirt are not counted. Hammock et al. 2023 (greenhouse basil, 100 umol/m2/s, 3 to 24 h) found some "
                  "supplemental-light treatments yielded less than the unlit control, so real gains may be smaller.",
    }


def lamp_month_shares(lighting: dict, case: str) -> list[float]:
    """Each month's share of the year's lamp photons for a case (dim end for high_cost, bright for low_cost)."""
    rows = lighting["monthly"]
    if case == "low_cost":
        vals = [r["lamp_dli_high"] * DAYS_IN_MONTH[i] for i, r in enumerate(rows)]
    elif case == "high_cost":
        vals = [r["lamp_dli_low"] * DAYS_IN_MONTH[i] for i, r in enumerate(rows)]
    else:
        vals = [(r["lamp_dli_low"] + r["lamp_dli_high"]) / 2 * DAYS_IN_MONTH[i] for i, r in enumerate(rows)]
    tot = sum(vals)
    return [v / tot for v in vals] if tot else [0.0] * 12


def site_models(catalog: Catalog, build: dict, components: list[dict]) -> dict:
    """Ranges from the site models a build turns on. Missing inputs become gaps, never numbers."""
    spec = build.get("site_models") or {}
    skipped = []
    if is_hydroponic(build):
        # No fish: no feed-driven base dosing and no fish/nitrifier oxygen demand.
        skipped = [k for k in ("ph_base_dosing", "oxygen_balance") if spec.get(k)]
        spec = {k: v for k, v in spec.items() if k not in skipped}
    site: dict = {"enabled": sorted(k for k in spec if not k.startswith("_") and spec[k]), "gaps": [], "notes": []}
    if skipped:
        site["notes"].append("Hydroponic baseline: " + ", ".join(skipped) + " not run (they follow the fish feed).")
    if is_decoupled(build) and spec.get("ph_base_dosing"):
        site["notes"].append("Decoupled: pH base is for the fish loop only. The plant loop's nitrate uptake no longer "
                             "gives alkalinity back to the fish loop, which moves its base need toward the "
                             "nitrification-only (high) end of the range.")
    if not site["enabled"]:
        return site
    hd = load_module(HEAT_DEMAND_SCRIPT, "heat_demand")
    models = hd.load_models()
    climate_id = spec.get("climate")
    climate = models.get(climate_id) if climate_id else None
    if climate_id and climate is None:
        raise ConfigError(f"Unknown site_models.climate '{climate_id}'. See data/knowledge/models/greenhouse_heat_models.json.")
    site["climate"] = climate_id
    site["climate_record"] = climate

    heat_spec = spec.get("heat_demand")
    if heat_spec:
        cases = heat_spec.get("setpoint_cases") or []
        if not cases:
            raise ConfigError("site_models.heat_demand needs setpoint_cases (see greenhouse_heat_models.json setpoint_cases).")
        results = hd.build_results(models=models)
        pools = {
            results["netherlands_glasshouse"]["climate"]: results["netherlands_glasshouse"]["cases"],
            results["karnataka_polyhouse"]["climate"]: results["karnataka_polyhouse"]["heating"]["cases"],
        }
        pool = {c["case_id"]: c for c in pools.get(climate_id, [])}
        if not pool:
            raise ConfigError(f"The heat model has no cases for climate '{climate_id}'.")
        chosen = []
        for cid in cases:
            if cid not in pool:
                raise ConfigError(f"Unknown heat setpoint case '{cid}' for {climate_id}. Known: {', '.join(pool)}")
            chosen.append(pool[cid])
        heat = {"setpoint_cases": cases, "model_id": results["model_id"], "approval_batch": results["approval_batch"]}
        heat["heat_kwh_th_m2_yr"] = {"low": min(c["heat_demand_kwh_th_m2_yr"]["low"] for c in chosen),
                                     "high": max(c["heat_demand_kwh_th_m2_yr"]["high"] for c in chosen)}
        if all("gas_m3_m2_yr" in c for c in chosen):
            heat["gas_m3_m2_yr"] = {"low": min(c["gas_m3_m2_yr"]["low"] for c in chosen),
                                    "high": max(c["gas_m3_m2_yr"]["high"] for c in chosen)}
        else:
            heat["gas_m3_m2_yr"] = None
            site["gaps"].append(f"heat model: no boiler gas figure for {climate_id} (heat in kWh only)")
        # Monthly share of the year's heat (average of the chosen cases' high-end profiles), so
        # lamp heat can be set against the months that need heating.
        shares = []
        for c in chosen:
            prof = c.get("monthly_heat_demand_mj_m2_high") or []
            tot = sum(prof)
            if len(prof) == 12 and tot > 0:
                shares.append([v / tot for v in prof])
        heat["monthly_share"] = [sum(s[m] for s in shares) / len(shares) for m in range(12)] if shares else None
        if any(c.get("extrapolated_beyond_calibration") for c in chosen):
            site["notes"].append("Heat demand: the chosen setpoints extrapolate the heat model beyond its 8-15 C calibration range.")
        site["heat"] = heat

    cool_spec = spec.get("cooling")
    structure = next((c for c in components if c["category"] == "structure"), None)
    fan_structure = (structure or {}).get("cooling_method") == "fan_pad"
    if fan_structure and not cool_spec:
        site["gaps"].append(f"{structure['component_id']}: fan-pad structure without site_models.cooling, so its "
                            "electricity and pad water are not counted")
    if cool_spec:
        method = cool_spec.get("method") if isinstance(cool_spec, dict) else None
        if method != "fan_pad":
            raise ConfigError("site_models.cooling needs {\"method\": \"fan_pad\"} (the only cooling model so far).")
    if cool_spec and not fan_structure:
        site["notes"].append(f"Cooling: the structure ({(structure or {}).get('component_id', 'none')}) has no fan-pad, "
                             "so no fan-pad electricity or pad water is counted (Batch 032 C1).")
    elif cool_spec:
        fan = models["greenhouse_heat_demand_degree_hour"]["karnataka_polyhouse"]["fan_pad_electricity"]
        days = as_range(cool_spec.get("days_per_year", 365))
        site["cooling"] = {
            "method": "fan_pad",
            "kwh_m2_yr": {"low": fan["kwh_per_day"]["min"] / fan["house_floor_m2"] * float(days["low"]),
                          "high": fan["kwh_per_day"]["max"] / fan["house_floor_m2"] * float(days["high"])},
            "days_per_year": days,
            "basis": fan["basis"],
            "confidence": fan["review_metadata"]["confidence"],
        }
        if "days_per_year" not in cool_spec:
            site["notes"].append("Cooling: fan-pad assumed to run every day (upper bound; days of use per year are not sourced).")
        site["cooling"]["pad_water"] = fan_pad_water(catalog, build, cool_spec, climate, days, site["gaps"])

    if spec.get("light_limited_yield"):
        plant = catalog.plants[build["plant"]]
        light = light_response_for(plant)
        conv = as_range(catalog.rules.get("global_radiation_to_par_mol_per_mj"))
        structure = next((c for c in components if c["category"] == "structure"), None)
        trans = as_range((structure or {}).get("light_transmission_fraction"))
        rad = (climate or {}).get("monthly", {}).get("global_radiation_mj_m2_month")
        missing = []
        if light is None:
            missing.append(f"light response for {build['plant']} (canon yield_response_model.light_response)")
        if climate is None:
            missing.append("site_models.climate")
        elif not rad:
            missing.append(f"monthly global radiation for {climate_id}")
        if conv is None:
            missing.append("design rule global_radiation_to_par_mol_per_mj")
        if trans is None:
            missing.append(f"light_transmission_fraction of the structure ({(structure or {}).get('component_id', 'none chosen')})")
        if missing:
            site["gaps"].append("light-limited yield not applied (yield left at the anchor): missing " + "; ".join(missing))
        else:
            monthly, factor = [], {}
            for end in ("low", "high"):
                total = 0.0
                for m in range(12):
                    dli = rad[m] / DAYS_IN_MONTH[m] * float(conv[end]) * float(trans[end])
                    f = interp_points(light["points_dli_factor"], dli, light["above_last_point"])
                    total += f * DAYS_IN_MONTH[m]
                    if end == "low":
                        monthly.append({"month": m + 1, "dli_low": round(dli, 2)})
                    else:
                        monthly[m]["dli_high"] = round(dli, 2)
                        monthly[m]["factor_high"] = round(f, 3)
                factor[end] = total / 365.0
            for m in range(12):
                d = monthly[m]["dli_low"]
                monthly[m]["factor_low"] = round(interp_points(light["points_dli_factor"], d, light["above_last_point"]), 3)
            site["light"] = {
                "annual_light_factor": {"low": round(factor["low"], 4), "high": round(factor["high"], 4), "favourable": "high"},
                "monthly_inside_dli_mol_m2_day": monthly,
                "structure": structure["component_id"],
                "basis": "DLI inside = global radiation x PAR photons per MJ x cover transmission; factor from the "
                         "crop's DLI points, averaged over the days of the year. Light only: no supplementary "
                         "lighting, temperature effect or cut-timing change is modelled.",
            }
            site["notes"].append("Yield: anchor yield x annual light factor (no supplementary lighting).")

    lit_spec = spec.get("supplemental_lighting")
    if lit_spec:
        lighting = supplemental_lighting(catalog, build, lit_spec, site, light_response_for(catalog.plants[build["plant"]]))
        if lighting is not None:
            site["lighting"] = lighting
            site["notes"] = [n for n in site["notes"] if not n.startswith("Yield: anchor yield x annual light factor (no")]
            site["notes"].append(
                f"Yield: anchor yield x annual light factor with grow lights ({lighting['rule']['fill_fraction']:.0%} of the "
                f"shortfall to DLI {lighting['rule']['target_dli_mol_m2_day']} filled in months below DLI "
                f"{lighting['rule']['switch_on_below_dli']}). Lamp photons are treated like sunlight photons.")

    if spec.get("ph_base_dosing"):
        rule = catalog.rules.get("ph_base_g_per_kg_feed")
        if rule is None:
            site["gaps"].append("pH base dosing: design rule ph_base_g_per_kg_feed missing")
        else:
            site["ph"] = {"rule": "ph_base_g_per_kg_feed", "open_question": rule.get("open_question")}
            site["notes"].append("pH base: mid credits no alkalinity returns (nitrification only, UQ-019 decision); "
                                 "the low-cost case credits all returns, down to UVI's recorded use.")

    oxy_spec = spec.get("oxygen_balance")
    if oxy_spec:
        oxy = oxygen_balance_spec(oxy_spec, site)
        if oxy is not None:
            site["oxygen"] = oxy
            site["notes"].append(
                "Oxygen balance (approved for scenario use, Batch 013): demand = feed x (fish + nitrifier + heterotroph kg O2 per kg feed); aeration kWh = demand / "
                "(SAE x field factor at the water temperature, elevation and DO target). "
                + ("Used for the aeration parts' electricity." if oxy["apply_to_aeration_energy"]
                   else "Reported only; aeration parts keep their rated power x 24 h."))
    return site


def fan_pad_water(catalog: Catalog, build: dict, cool_spec: dict, climate: dict | None, days: dict,
                  gaps: list) -> dict | None:
    """Pad water per m2 of covered floor per day (src/evaporative_cooling.py, Batch 032); None with a gap if inputs are missing."""
    m = (climate or {}).get("monthly") or {}
    t_max, rh = m.get("t_max_c"), m.get("rh_afternoon_pct")
    hours = as_range(cool_spec.get("hours_per_day")) or as_range(catalog.rules.get("fan_pad_run_hours_per_day"))
    hours = {"low": hours["low"], "high": hours["high"]} if hours else None
    flow = as_range(catalog.rules.get("fan_pad_airflow_m3_per_s_per_m2_floor"))
    eff = as_range(catalog.rules.get("fan_pad_pad_efficiency"))
    missing = [n for n, v in (("site_models.climate monthly t_max_c", t_max), ("climate monthly rh_afternoon_pct", rh),
                              ("fan_pad_run_hours_per_day", hours), ("fan_pad_airflow_m3_per_s_per_m2_floor", flow),
                              ("fan_pad_pad_efficiency", eff)) if v is None]
    if missing:
        gaps.append("fan-pad pad water: missing " + ", ".join(missing) + " (water balance falls back to the 1.5 % rule)")
        return None
    elevation = climate.get("elevation_m")
    if elevation is None:
        gaps.append("fan-pad pad water: site elevation missing, sea-level air pressure used")
    ec = load_module(EVAPORATIVE_COOLING_SCRIPT, "evaporative_cooling")
    res = ec.monthly_pad_water(t_max, rh, elevation or 0.0, flow["high"], eff["high"])
    rate = res["annual_mean_l_per_m2_h"]
    return {"method": "airflow x humidity added at monthly Tmax and afternoon RH (upper value per running hour)",
            "l_per_m2_h_monthly": [round(v, 3) for v in res["l_per_m2_h_monthly"]],
            "air_out_c_monthly": [round(v, 1) for v in res["air_out_c_monthly"]],
            "annual_mean_l_per_m2_h": round(rate, 3), "hours_per_day": hours, "days_per_year": days,
            "l_per_m2_day": {"low": rate * float(hours["low"]) * float(days["low"]) / 365.0,
                             "high": rate * float(hours["high"]) * float(days["high"]) / 365.0}}


def oxygen_balance_spec(spec: dict, site: dict) -> dict | None:
    """Read site_models.oxygen_balance. Water temperature is required; elevation or pressure should be set."""
    if not isinstance(spec, dict):
        spec = {}
    temps = as_range(spec.get("water_temp_c"))
    if temps is None:
        site["gaps"].append("oxygen balance not run: set site_models.oxygen_balance.water_temp_c ({low, high})")
        return None
    elevation, pressure = spec.get("elevation_m"), spec.get("pressure_atm")
    if elevation is None and pressure is None:
        site["gaps"].append("oxygen balance: site elevation not set, so saturation is at sea level "
                            "(overstates DO headroom at altitude); set site_models.oxygen_balance.elevation_m")
        elevation = 0.0
    return {
        "water_temp_c": {"low": float(temps["low"]), "high": float(temps["high"])},
        "elevation_m": None if elevation is None else float(elevation),
        "pressure_atm": None if pressure is None else float(pressure),
        "do_target_mg_l": float(spec.get("do_target_mg_l", 5.0)),
        "protein_fraction": spec.get("feed_protein_fraction"),
        "apply_to_aeration_energy": bool(spec.get("apply_to_aeration_energy", False)),
        "origin": spec.get("_origin", "build file"),
    }


# --- sizing -----------------------------------------------------------------

def rule_value(catalog: Catalog, build: dict, key: str, case: str) -> float | None:
    """A design rule: build overrides win; otherwise the catalog's sourced range."""
    overrides = build.get("design_overrides", {})
    if key in overrides:
        return pick(as_range(overrides[key]), case, None)
    rule = catalog.rules.get(key)
    if rule is None:
        return None
    return pick(as_range(rule), case, rule.get("favourable"))


def species_value(entry: dict, key: str, case: str, build: dict, kind: str) -> float | None:
    overrides = build.get("species_overrides", {}).get(kind, {})
    if key in overrides:
        return pick(as_range(overrides[key]), case, None)
    spec = entry.get("sizing", {}).get(key)
    if spec is None:
        return None
    return pick(as_range(spec), case, spec.get("favourable"))


def is_hydroponic(build: dict) -> bool:
    return build.get("system_type", "aquaponic") == "hydroponic_no_fish"


def is_decoupled(build: dict) -> bool:
    return build.get("system_type", "aquaponic") == "decoupled"


def water_balance(catalog: Catalog, build: dict, plant: dict, case: str, gaps: set, plant_kg_yr, fish_kg_yr,
                  feed_kg_day, system_water_m3, fish_side_parts: list, area: float | None = None,
                  site: dict | None = None) -> dict:
    """Make-up water by cause (src/water_balance.py). Flush water only where plants get a hydroponic solution.

    With a site climate (site_models.climate), transpiration follows the climate: Kc x greenhouse fraction x
    Hargreaves ET0 (src/reference_et.py, Batch 031). Without one, it uses the crop's L per kg fresh."""
    wb = load_module(WATER_BALANCE_SCRIPT, "water_balance")
    et = species_value(plant, "evapotranspiration_l_per_kg_fresh", case, build, "plant")
    climate_et = climate_crop_et(catalog, build, plant, case, gaps, (site or {}).get("climate_record"))
    if et is None and climate_et is None:
        gaps.add(f"water balance: evapotranspiration per kg fresh for {build['plant']} (species sizing)")
    flush = rule_value(catalog, build, "hydroponic_flush_fraction_of_transpiration", case) \
        if is_hydroponic(build) or is_decoupled(build) else 0.0
    cooling_l = 0.0
    cool = (site or {}).get("cooling")
    if cool is not None:
        # Fan-pad pad water over the covered floor (same area basis as the structure line).
        pad = cool.get("pad_water")
        ratio = rule_value(catalog, build, "land_to_grow_area_ratio_uvi", case)
        s_area = area * ratio if ratio and area and build.get(
            "structure_area_basis", "planning_area_m2_uvi_ratio") == "planning_area_m2_uvi_ratio" else area
        cooling_l = s_area * pick(pad["l_per_m2_day"], case, "low") if pad and s_area else None
    return wb.daily_water_balance(
        plant_kg_yr=plant_kg_yr, fish_kg_yr=fish_kg_yr, feed_kg_day=feed_kg_day, system_water_m3=system_water_m3,
        fish_side_water_m3=sum(p for p in fish_side_parts if p),
        et_l_per_kg_fresh=et,
        evaporation_fraction_per_day=rule_value(catalog, build, "fish_side_evaporation_fraction_per_day", case),
        sludge_l_per_kg_feed=rule_value(catalog, build, "sludge_water_l_per_kg_feed", case),
        flush_fraction=flush or 0.0,
        exchange_fraction_per_day=rule_value(catalog, build, "deliberate_exchange_fraction_per_day", case) or 0.0,
        grow_area_m2=area if climate_et else None,
        crop_et_l_per_m2_day=climate_et["annual_mean_l_per_m2_day"] if climate_et else None,
        cooling_l_per_day=cooling_l) | (
        {"crop_et_climate": climate_et, "per_kg_cross_check_l_per_kg_fresh": et} if climate_et else {})


def climate_crop_et(catalog: Catalog, build: dict, plant: dict, case: str, gaps: set, climate: dict | None) -> dict | None:
    """Crop evapotranspiration under cover from monthly Tmin, Tmax and latitude, L per m2 per day."""
    if not climate:
        return None
    m = climate.get("monthly") or {}
    lat, t_min, t_max = climate.get("latitude_deg"), m.get("t_min_c"), m.get("t_max_c")
    kc = species_value(plant, "crop_coefficient_kc", case, build, "plant")
    frac = rule_value(catalog, build, "greenhouse_et0_fraction_of_outdoor", case)
    missing = [n for n, v in (("latitude_deg", lat), ("t_min_c", t_min), ("t_max_c", t_max),
                              (f"crop_coefficient_kc for {build['plant']}", kc),
                              ("greenhouse_et0_fraction_of_outdoor", frac)) if v is None]
    if missing:
        gaps.add("water balance, climate transpiration: missing " + ", ".join(missing) + " (per-kg rate used)")
        return None
    ret = load_module(REFERENCE_ET_SCRIPT, "reference_et")
    et0 = ret.monthly_et0(lat, t_min, t_max)
    crop = ret.crop_et_monthly(et0, frac, kc)
    return {"method": "FAO-56 Hargreaves ET0 x greenhouse fraction x Kc (Batch 031)", "climate": climate.get("model_id"),
            "kc": kc, "greenhouse_fraction": frac,
            "et0_outdoor_mm_day_monthly": [round(v, 2) for v in et0],
            "crop_et_l_per_m2_day_monthly": [round(v, 2) for v in crop],
            "annual_mean_l_per_m2_day": round(ret.annual_mean(crop), 3)}


def size_system(catalog: Catalog, build: dict, case: str, gaps: set, site: dict | None = None) -> dict:
    arch = build["grow_architecture"]
    plant = catalog.plants[build["plant"]]
    fish = catalog.fish[build["fish"]]
    target = build.get("target", {})

    yld = species_value(plant, "yield_kg_per_m2_yr", case, build, "plant")
    applies = plant["sizing"].get("yield_kg_per_m2_yr", {}).get("applies_to_architectures")
    yield_basis = "sourced for this architecture"
    if applies and arch not in applies and "yield_kg_per_m2_yr" not in build.get("species_overrides", {}).get("plant", {}):
        # No direct yield for this architecture: use a sourced yield ratio against the reference
        # architecture, if the catalog has one. Missing ratio means missing yield.
        rel_spec = plant["sizing"].get("yield_relative_to_reference_architecture", {})
        ratio = rel_spec.get("values", {}).get(arch)
        if yld is not None and ratio is not None and ratio.get("low") is not None:
            yld = yld * pick(as_range(ratio), case, ratio.get("favourable", "high"))
            yield_basis = f"{rel_spec.get('reference_architecture', applies[0])} yield x sourced ratio for {arch}"
        else:
            yld = None
    if yld is None:
        gaps.add(f"plant yield for {build['plant']} in {arch} (no sourced value; set species_overrides.plant.yield_kg_per_m2_yr)")
    light = (site or {}).get("light")
    lighting = (site or {}).get("lighting")
    if yld is not None and lighting is not None:
        yld = yld * pick(lighting["annual_light_factor"], case, "high")
        yield_basis += " x annual light factor with grow lights (site light model + supplemental lighting)"
    elif yld is not None and light is not None:
        yld = yld * pick(light["annual_light_factor"], case, "high")
        yield_basis += " x annual light factor (site light model)"

    if target.get("grow_area_m2"):
        area = float(target["grow_area_m2"])
    elif target.get("plant_output_kg_per_year"):
        if not yld:
            raise ConfigError("Target is plant output, but there is no yield for this plant and architecture.")
        area = float(target["plant_output_kg_per_year"]) / yld
    else:
        raise ConfigError("Set target.grow_area_m2 or target.plant_output_kg_per_year in the build.")

    frr = species_value(plant, "feeding_rate_ratio_g_per_m2_day", case, build, "plant")
    arch_factor = (catalog.rules.get("feeding_rate_architecture_factor", {}).get("values", {}).get(arch))
    if build.get("design_overrides", {}).get("feeding_rate_architecture_factor") is not None:
        arch_factor = float(build["design_overrides"]["feeding_rate_architecture_factor"])
    if frr is None or arch_factor is None:
        gaps.add("feeding rate ratio for this plant/architecture")
        feed_kg_day = None
    else:
        feed_kg_day = area * frr * arch_factor / 1000.0

    fcr = species_value(fish, "fcr", case, build, "fish")
    prod_density = species_value(fish, "annual_production_kg_per_m3_tank", case, build, "fish")
    harvest_kg = species_value(fish, "harvest_weight_kg", case, build, "fish")
    survival = species_value(fish, "survival_fraction", case, build, "fish")

    feed_kg_yr = feed_kg_day * 365 if feed_kg_day is not None else None
    fish_kg_yr = feed_kg_yr / fcr if feed_kg_yr is not None and fcr else None
    tank_m3 = fish_kg_yr / prod_density if fish_kg_yr is not None and prod_density else None
    fingerlings_yr = (fish_kg_yr / harvest_kg / survival) if fish_kg_yr and harvest_kg and survival else None

    retention_h = rule_value(catalog, build, "fish_tank_retention_h", case)
    flow_lph = tank_m3 * 1000 / retention_h if tank_m3 is not None and retention_h else None
    hrt_min = rule_value(catalog, build, "clarifier_hrt_min", case)
    clarifier_m3 = flow_lph * hrt_min / 60 / 1000 if flow_lph is not None and hrt_min else None

    air_per_feed = rule_value(catalog, build, "air_lpm_per_kg_feed_day", case)
    fish_air = feed_kg_day * air_per_feed if feed_kg_day is not None and air_per_feed else None
    raft_share = rule_value(catalog, build, "raft_air_share_of_fish_air", case) if arch == "dwc_raft" else 0.0
    air_lpm = fish_air * (1 + raft_share) if fish_air is not None and raft_share is not None else fish_air

    hydro_m3 = liner_m2 = media_m3 = channel_m = wall_face_m2 = None
    if arch == "dwc_raft":
        depth = rule_value(catalog, build, "raft_water_depth_m", case)
        width = rule_value(catalog, build, "raft_trough_width_m", case)
        hydro_m3 = area * depth if depth else None
        liner_m2 = area * (1 + 2 * depth / width) if depth and width else None
        # Wall face of the troughs (both long sides, water depth high), the same geometry as the
        # liner's side area. Ends and freeboard are not counted, so this undercounts slightly.
        wall_face_m2 = area * 2 * depth / width if depth and width else None
    elif arch == "media_bed":
        bed_depth = rule_value(catalog, build, "media_bed_depth_m", case)
        media_m3 = area * bed_depth if bed_depth else None
    elif arch == "nft":
        per_m2 = rule_value(catalog, build, "nft_channel_m_per_m2", case)
        channel_m = area * per_m2 if per_m2 else None
        if per_m2 is None:
            gaps.add("NFT channel metres per m2 of grow area (no sourced layout; set design_overrides.nft_channel_m_per_m2)")

    # A decoupled fish loop has no plant unit to nitrify in it, so it always needs its own biofilter.
    needs_biofilter = is_decoupled(build) or arch in catalog.rules.get("separate_biofilter_needed_for", {}).get("values", [])
    loading = rule_value(catalog, build, "mbbr_loading_kg_feed_per_m3_day", case)
    biofilter_m3 = feed_kg_day / loading if needs_biofilter and feed_kg_day is not None and loading else 0.0

    parts = [tank_m3, clarifier_m3, hydro_m3, biofilter_m3]
    system_water_m3 = sum(p for p in parts if p) if tank_m3 is not None else None
    if arch != "dwc_raft":
        gaps.add(f"water held in the {arch} grow unit (not sourced; system water counts tanks and filters only)")
    makeup = rule_value(catalog, build, "makeup_water_fraction_per_day", case)
    makeup_m3_yr = system_water_m3 * makeup * 365 if system_water_m3 is not None and makeup is not None else None

    hydro = None
    if is_hydroponic(build) or is_decoupled(build):
        # No-fish hydroponic baseline: the same grow unit with the fish loop taken out.
        # Decoupled: the plant loop runs like that baseline (own pH, topped-up nutrients) beside a fish RAS.
        ratio = rule_value(catalog, build, "hydroponic_to_aquaponic_yield_ratio", case)
        if yld is not None and ratio is not None:
            yld = yld * ratio
            yield_basis += " x hydroponic/aquaponic yield ratio (GM_0001)"
            if is_decoupled(build):
                yield_basis += " for the decoupled plant loop (Monsees 2019: same yield as hydroponics)"
        elif yld is not None:
            gaps.add("hydroponic yield ratio (design rule hydroponic_to_aquaponic_yield_ratio) missing: aquaponic yield used")
        raft_air = (fish_air * raft_share) if fish_air is not None and raft_share else 0.0
        n_rule = (catalog.rules.get("hydroponic_n_need_g_per_kg_fresh") or {}).get("values", {}).get(build["plant"])
        n_over = build.get("design_overrides", {}).get("hydroponic_n_need_g_per_kg_fresh")
        n_need = pick(as_range(n_over), case, None) if n_over is not None else (
            pick(as_range(n_rule), case, n_rule.get("favourable")) if n_rule else None)
        nue = rule_value(catalog, build, "hydroponic_n_use_efficiency", case)
        plant_kg = area * yld if yld else None
        n_kg = plant_kg * n_need / 1000.0 / nue if plant_kg and n_need is not None and nue else None
        if n_need is None:
            gaps.add(f"hydroponic nutrients: N in harvested {build['plant']} (design rule hydroponic_n_need_g_per_kg_fresh)")
        if not nue:
            gaps.add("hydroponic nutrients: N use efficiency (design rule hydroponic_n_use_efficiency)")
        hydro = {"raft_air": raft_air, "n_kg": n_kg, "n_need": n_need, "nue": nue, "yield_ratio": ratio, "saving": None}
    if is_decoupled(build):
        # Fish water replaces part of the bought salts; the fish side stays as sized above.
        saving = rule_value(catalog, build, "decoupled_fertiliser_saving_fraction", case)
        if saving is None:
            gaps.add("decoupled: fish-water fertiliser saving (design rule decoupled_fertiliser_saving_fraction) missing: full hydroponic salts bought")
            saving = 0.0
        hydro["saving"] = saving
        hydro["n_kg"] = hydro["n_kg"] * (1 - saving) if hydro["n_kg"] is not None else None
        share = rule_value(catalog, build, "decoupled_plant_loop_flow_share", case)
        fish_flow = flow_lph
        if flow_lph is not None and share is not None:
            flow_lph = flow_lph * (1 + share)
        gaps.add("decoupled: plant-loop pump flow set equal to the fish-loop flow (design choice, no sourced hydroponic flow rate; likely an upper bound)")
        gaps.add("decoupled: plant-loop sump, one-way valve and nutrient/acid dosing kit not priced")
        gaps.add("decoupled: fertiliser saving is from one lettuce trial at its own fish-to-plant ratio, not scaled to this unit's feed per m2")
        hydro["fish_flow"] = fish_flow
    if is_hydroponic(build):
        feed_kg_day = feed_kg_yr = fish_kg_yr = tank_m3 = fingerlings_yr = clarifier_m3 = 0.0
        biofilter_m3 = 0.0
        air_lpm = raft_air if arch == "dwc_raft" else 0.0
        # Recirculation flow is left as sized for the fish loop: no sourced hydroponic flow rule.
        gaps.add("hydroponic baseline: pump flow kept as sized for the aquaponic unit (no sourced hydroponic flow rate; likely an upper bound)")
        parts = [hydro_m3]
        system_water_m3 = sum(p for p in parts if p) if hydro_m3 else None
        makeup_m3_yr = system_water_m3 * makeup * 365 if system_water_m3 is not None and makeup is not None else None

    makeup_rule_m3_yr = makeup_m3_yr
    water = water_balance(catalog, build, plant, case, gaps, area * yld if yld else None, fish_kg_yr, feed_kg_day,
                          system_water_m3, [tank_m3, clarifier_m3, biofilter_m3], area, site)
    if water["total_m3_per_yr"] is not None:
        makeup_m3_yr = water["total_m3_per_yr"]
    else:
        gaps.add("water balance: missing " + ", ".join(water["missing_terms"])
                 + " (make-up water falls back to the makeup_water_fraction_per_day rule)")

    plants_m2 = species_value(plant, "planting_density_plants_per_m2", case, build, "plant")
    heads = species_value(plant, "heads_per_m2_yr", case, build, "plant")
    if heads is not None:
        plants_yr = area * heads
    elif plants_m2 is not None:
        cycle = species_value(plant, "cycle_days", case, build, "plant")
        cuts = species_value(plant, "harvests_per_planting", case, build, "plant")
        plants_yr = area * plants_m2 * 365 / (cycle * cuts) if cycle and cuts else None
    else:
        plants_yr = None
    # Seedling nursery (src/nursery.py): days before transplant and tray area; bed cycles are unchanged.
    cuts = species_value(plant, "harvests_per_planting", case, build, "plant")
    nursery = load_module(NURSERY_SCRIPT, "nursery").plan(
        species_value(plant, "sow_to_transplant_days", case, build, "plant"),
        species_value(plant, "cycle_days", case, build, "plant"), cuts, plants_yr,
        area * plants_m2 if plants_m2 is not None else None,
        species_value(plant, "nursery_cell_density_per_m2", case, build, "plant"))
    gaps.update(nursery.pop("gaps"))

    return {
        "grow_area_m2": area,
        "raft_area_m2": area if arch == "dwc_raft" else 0.0,
        "liner_area_m2": liner_m2,
        "trough_wall_face_m2": wall_face_m2,
        "system_count": 1.0,
        "media_volume_m3": media_m3,
        "nft_channel_length_m": channel_m,
        "hydro_volume_m3": hydro_m3,
        "feed_kg_day": feed_kg_day,
        "feed_kg_yr": feed_kg_yr,
        "fish_kg_yr": fish_kg_yr,
        "fish_tank_volume_m3": tank_m3,
        "fingerlings_per_yr": fingerlings_yr,
        "recirculation_flow_lph": flow_lph,
        "clarifier_volume_m3": clarifier_m3,
        "biofilter_media_m3": biofilter_m3,
        "air_flow_lpm": air_lpm,
        "system_water_m3": system_water_m3,
        "makeup_water_m3_yr": makeup_m3_yr,
        "makeup_water_rule_m3_yr": makeup_rule_m3_yr,
        "water_balance": water,
        "plant_kg_yr": area * yld if yld else None,
        "plant_yield_basis": yield_basis if yld else None,
        "plants_started_per_yr": plants_yr,
        "nursery": nursery,
        "system_type": build.get("system_type", "aquaponic"),
        "hydroponic_yield_ratio": hydro["yield_ratio"] if hydro else None,
        "hydroponic_n_need_g_per_kg_fresh": hydro["n_need"] if hydro else None,
        "hydroponic_n_use_efficiency": hydro["nue"] if hydro else None,
        "nutrient_n_kg_yr": hydro["n_kg"] if hydro else None,
        "decoupled_fertiliser_saving_fraction": hydro["saving"] if hydro else None,
        "fish_loop_flow_lph": hydro.get("fish_flow") if hydro else None,
    }


# --- costing ----------------------------------------------------------------

def component_override(build: dict | None, comp: dict, key: str):
    """A per-part value the user set in the build (component_overrides.<id>.<key>), or None."""
    return ((build or {}).get("component_overrides", {}).get(comp["component_id"], {}) or {}).get(key)


def quantity(comp: dict, drivers: dict, build: dict | None = None) -> float | None:
    fixed = component_override(build, comp, "quantity")
    if fixed is not None:
        return float(fixed)
    s = comp["sizing"]
    d = drivers.get(s["driver"])
    if d is None:
        return None
    if s.get("mode", "discrete") == "continuous":
        return d * float(s.get("per_driver_unit", 1.0))
    cap = float(s["capacity_per_unit"])
    n = math.ceil(d / cap - 1e-9) if d > 0 else 0
    return max(n, int(s.get("min_units", 0)))


def duty_hours(comp: dict, build: dict | None) -> float | None:
    """Hours per day a part runs. A part with no energy block runs 24 h by default; a part whose
    catalog entry sets duty_hours_per_day to null (lights) needs the user to set it in the build."""
    override = component_override(build, comp, "duty_hours_per_day")
    if override is not None:
        return float(override)
    energy = comp.get("energy") or {}
    if "duty_hours_per_day" in energy:
        return None if energy["duty_hours_per_day"] is None else float(energy["duty_hours_per_day"])
    return 24.0


def cost_component(comp: dict, drivers: dict, case: str, power_price: float | None, gaps: set,
                   build: dict | None = None) -> dict:
    qty = quantity(comp, drivers, build)
    capex = comp.get("capex_per_unit")
    capex_unit = pick(apply_tax(as_range(capex), (capex or {}).get("tax") if isinstance(capex, dict) else None,
                                build, f"{comp['component_id']} price", gaps), case, "low")
    life = pick(as_range(comp.get("lifetime_years")), case, "high")
    hours = duty_hours(comp, build)
    if life is None and comp.get("lifetime_hours") and hours:
        # Rated burning hours (lights, UV lamps) turn into years only once the hours per day are known.
        rated = pick(as_range(comp["lifetime_hours"]), case, "high")
        life = rated / (hours * 365) if rated else None
    line = {
        "component_id": comp["component_id"],
        "category": comp["category"],
        "name": comp["name"],
        "quantity": r(qty, 3),
        "quantity_unit": comp["sizing"].get("unit_label", "units"),
        "capex_total": None,
        "capex_per_year": None,
        "electricity_kwh_yr": None,
        "electricity_cost_per_year": None,
        "missing": [],
    }
    if qty is None:
        line["missing"].append(f"sizing driver {comp['sizing']['driver']}")
    if capex_unit is None:
        line["missing"].append("price")
    if life is None:
        line["missing"].append("lifetime")
    if qty is not None and capex_unit is not None:
        line["capex_total"] = r(qty * capex_unit)
        if life:
            line["capex_per_year"] = r(qty * capex_unit / life)
    energy = comp.get("energy")
    if energy:
        w = pick(as_range(energy.get("power_w_per_unit")), case, "low")
        if hours is None:
            line["missing"].append("duty hours per day (set component_overrides.<id>.duty_hours_per_day)")
        elif w is not None and qty is not None:
            kwh = qty * w * hours * 365 / 1000
            line["electricity_kwh_yr"] = r(kwh, 1)
            if power_price is not None:
                line["electricity_cost_per_year"] = r(kwh * power_price)
        else:
            line["missing"].append("power rating")
    for m in line["missing"]:
        gaps.add(f"{comp['component_id']}: {m}")
    return line


def apply_oxygen_balance(oxy: dict, drivers: dict, lines: list[dict], case: str, power_price: float | None,
                         gaps: set) -> None:
    """Oxygen demand and aeration kWh for this case; optionally replaces the aeration parts' electricity."""
    if drivers.get("feed_kg_day") is None:
        gaps.add("oxygen balance: needs feed per day")
        return
    om = load_module(OXYGEN_SCRIPT, "oxygen_aeration")
    res = om.aeration_energy(drivers["feed_kg_day"], oxy["water_temp_c"], oxy["do_target_mg_l"],
                             elevation_m=oxy["elevation_m"], pressure_atm=oxy["pressure_atm"],
                             protein_fraction=oxy["protein_fraction"])
    c = res["cases"][case]
    drivers["oxygen_demand_kg_day"] = c["o2_demand_kg_day"]
    drivers["do_saturation_mg_l"] = c["do_saturation_mg_l"]
    drivers["aeration_field_factor"] = c["field_factor"]
    kwh_yr = c["kwh_day"] * 365 if c["kwh_day"] is not None else None
    drivers["aeration_kwh_yr_oxygen_balance"] = kwh_yr
    if kwh_yr is None:
        gaps.add("oxygen balance: DO target at or above saturation, so no aerator can hold it (kWh not defined)")
        return
    if not oxy["apply_to_aeration_energy"]:
        return
    air = [l for l in lines if l["category"] == "aeration"]
    if not air:
        gaps.add("oxygen balance: apply_to_aeration_energy is on, but no aeration part is chosen")
        return
    # Spread the oxygen-balance kWh over the aeration parts in proportion to their rated kWh
    # (equal shares when ratings are missing). Raft root-zone air is not in the oxygen budget.
    rated = [l["electricity_kwh_yr"] or 0.0 for l in air]
    total_rated = sum(rated)
    for l, rk in zip(air, rated):
        share = rk / total_rated if total_rated else 1.0 / len(air)
        l["electricity_kwh_yr_rated"] = l["electricity_kwh_yr"]
        l["electricity_kwh_yr"] = r(kwh_yr * share, 1)
        l["electricity_cost_per_year"] = r(kwh_yr * share * power_price) if power_price is not None else None
        l["electricity_basis"] = "oxygen balance (site_models.oxygen_balance), Batch 013"
    gaps.add("oxygen balance: raft root-zone aeration is not in the oxygen budget (no sourced plant-root O2 demand)")


def location_running(catalog: Catalog, build: dict) -> dict:
    """Running inputs priced for the build's location (state or city), keyed by input_id."""
    return (catalog.locations.get(build.get("location")) or {}).get("running_inputs") or {}


def fingerling_input(catalog: Catalog, build: dict, region: str) -> str:
    """The fingerling price input for the build's fish. '<fish>_fingerling_price_each' wins where it exists.
    The generic 'fingerling_price_each' is used only where its entry names no fish or names this one
    ('species'), so a new fish never takes another fish's fingerling price; with neither it is a gap."""
    own = f"{build['fish']}_fingerling_price_each"
    if own in build.get("running_overrides", {}) or own in location_running(catalog, build) \
            or (own, region) in catalog.running:
        return own
    generic = location_running(catalog, build).get("fingerling_price_each") \
        or catalog.running.get(("fingerling_price_each", region))
    if "fingerling_price_each" in build.get("running_overrides", {}) or (
            generic is not None and generic.get("species") in (None, build["fish"])):
        return "fingerling_price_each"
    return own


def running_value(catalog: Catalog, input_id: str, region: str, case: str, build: dict,
                  gaps: set | None = None) -> tuple[float | None, dict | None]:
    overrides = build.get("running_overrides", {})
    # A location can hold its own value for a running input (a city water tariff, say), which wins
    # over the region's catalog value: locations[<id>].running_inputs[<input_id>].
    item = location_running(catalog, build).get(input_id) or catalog.running.get((input_id, region))
    # Only prices carry VAT: a catalog input with a currency, or an override for one.
    is_price = (item is not None and item.get("currency_code") is not None) or "price" in input_id
    # A running multiplier scales an input (a cost-cutting lever such as part of the feed replaced
    # by duckweed): build["running_multipliers"][input_id] = {low, high}. The cheap end goes with
    # the low-cost case. The input itself is unchanged, so its evidence stays with it.
    mult_spec = (build.get("running_multipliers") or {}).get(input_id)
    mult = pick(as_range(mult_spec), case, "low") if mult_spec is not None else 1.0
    if input_id in overrides:
        ov = overrides[input_id]
        rng = as_range(ov)
        if is_price:
            rng = apply_tax(rng, ov.get("tax") if isinstance(ov, dict) else None, build,
                            f"{input_id} (build override)", gaps)
        v = pick(rng, case, None)
        return (None if v is None else v * mult), {"origin": "user_supplied_in_build_file"}
    if item is None:
        return None, None
    favourable = item.get("favourable", "low")
    rng = as_range(item.get("value"))
    if is_price:
        rng = apply_tax(rng, item.get("tax"), build, f"{input_id} ({region})", gaps)
    v = pick(rng, case, favourable)
    return (None if v is None else v * mult), item


def location_value(catalog: Catalog, build: dict, key: str, case: str, gaps: set | None = None) -> float | None:
    overrides = build.get("running_overrides", {})
    # Wages carry no VAT; tariffs and other location prices may.
    taxable = key != "wage_per_hour"
    if key in overrides:
        ov = overrides[key]
        rng = as_range(ov)
        if taxable:
            rng = apply_tax(rng, ov.get("tax") if isinstance(ov, dict) else None, build, f"{key} (build override)", gaps)
        return pick(rng, case, None)
    loc = catalog.locations.get(build["location"])
    if loc is None:
        raise ConfigError(f"Unknown location '{build['location']}'. Known: {', '.join(catalog.locations)}")
    raw = loc.get(key)
    rng = as_range(raw)
    if taxable:
        rng = apply_tax(rng, raw.get("tax") if isinstance(raw, dict) else None, build,
                        f"location {build['location']}.{key}", gaps)
    return pick(rng, case, "low")


def evaluate_case(catalog: Catalog, build: dict, case: str, components: list[dict], site: dict | None = None) -> dict:
    gaps: set = set()
    if site is None:
        site = site_models(catalog, build, components)
    gaps.update(site.get("gaps", []))
    drivers = size_system(catalog, build, case, gaps, site)
    region = build["region"]
    power_price = location_value(catalog, build, "electricity_per_kwh", case, gaps)
    wage = location_value(catalog, build, "wage_per_hour", case, gaps)

    # Structure covers the whole minimum footprint, so work that out first.
    equip_footprint = 0.0
    for comp in components:
        if not comp.get("occupies_floor"):
            continue
        q = quantity(comp, drivers, build)
        fp = comp.get("footprint_m2_per_unit")
        if q and fp:
            equip_footprint += q * float(fp)
        elif q:
            gaps.add(f"{comp['component_id']}: footprint not recorded (minimum area undercounts it)")
    min_area = drivers["grow_area_m2"] + equip_footprint
    ratio = rule_value(catalog, build, "land_to_grow_area_ratio_uvi", case)
    drivers["equipment_footprint_m2"] = equip_footprint
    drivers["minimum_area_m2"] = min_area
    drivers["planning_area_m2_uvi_ratio"] = drivers["grow_area_m2"] * ratio if ratio else None
    structure_basis = build.get("structure_area_basis", "planning_area_m2_uvi_ratio")
    drivers["structure_area_m2"] = drivers.get(structure_basis) or min_area

    # Backup power is sized on the load that must keep running in an outage: pumps and aeration.
    critical_w = 0.0
    for comp in components:
        if comp["category"] not in ("water_pump", "aeration"):
            continue
        q = quantity(comp, drivers, build)
        w = pick(as_range((comp.get("energy") or {}).get("power_w_per_unit")), case, "low")
        if q and w:
            critical_w += q * w
    drivers["critical_load_w"] = critical_w

    lines = [cost_component(c, drivers, case, power_price, gaps, build) for c in components]
    oxy = site.get("oxygen")
    if oxy is not None:
        apply_oxygen_balance(oxy, drivers, lines, case, power_price, gaps)
    lamp_kwh_by_month = None
    lit = site.get("lighting")
    if lit is not None:
        # Grow lights: fixtures from installed intensity, burning hours from the lamp photons the
        # switch-on rule asks for. The generic cost_component then prices build, wear and power.
        if any(c["category"] == "lighting" for c in components):
            raise ConfigError("Choose grow lights through site_models.supplemental_lighting.fixture, not components.lighting.")
        fixture = catalog.component(lit["fixture"])
        # Photons that reach the growing area per fixture: rated PPF x utilisation fraction.
        util = pick(lit["photon_utilisation_fraction"], case, "high")
        drivers["lamp_photon_utilisation_fraction"] = util
        ppf = pick(lit["fixture_ppf_umol_s"], case, "high") * util
        mol_m2 = pick(lit["lamp_mol_m2_yr"], case, "low")
        qty = math.ceil(drivers["grow_area_m2"] * lit["installed_ppfd_umol_m2_s"] / ppf - 1e-9) if lit["installed_ppfd_umol_m2_s"] > 0 else 0
        drivers["lamp_fixtures"] = qty
        drivers["lamp_mol_m2_yr"] = mol_m2
        if qty > 0 and mol_m2 > 0:
            hours_yr = mol_m2 * drivers["grow_area_m2"] * 1e6 / (qty * ppf * 3600.0)
            drivers["lamp_hours_per_yr"] = hours_yr
            lamp_build = copy.deepcopy(build)
            lamp_build.setdefault("component_overrides", {})[fixture["component_id"]] = {
                "quantity": qty, "duty_hours_per_day": hours_yr / 365.0}
            line = cost_component(fixture, drivers, case, power_price, gaps, lamp_build)
            line["quantity_unit"] = "fixtures (supplemental lighting)"
            lines.append(line)
            if line["electricity_kwh_yr"] is not None:
                lamp_kwh_by_month = [line["electricity_kwh_yr"] * s for s in lamp_month_shares(lit, case)]
    if is_hydroponic(build):
        gaps.add("labour: same regime as the aquaponic unit (fish feeding and husbandry hours are not split out)")
    if is_decoupled(build):
        gaps.add("labour: same regime as the coupled unit; decoupled systems need more management and skill (GM_0005), not counted")
    if (drivers.get("biofilter_media_m3") or 0) > 0 and not any(c["category"] == "biofilter" for c in components):
        gaps.add(f"biofilter: {build['grow_architecture']} needs a separate biofilter, but none is chosen, so its cost is left out")
    if not any(c["category"] == "grow_unit" for c in components):
        gaps.add(f"grow unit: no part chosen (none priced for {build['grow_architecture']} in {region}), so its build cost is left out")

    running = []

    def add_running(line_id: str, label: str, qty: float | None, unit: str, input_id: str):
        price, item = running_value(catalog, input_id, region, case, build, gaps)
        row = {"line_id": line_id, "label": label, "quantity": r(qty, 2), "quantity_unit": unit,
               "unit_price": r(price, 4), "cost_per_year": None, "input_id": input_id}
        if qty is None:
            gaps.add(f"{label}: quantity")
        elif price is None:
            gaps.add(f"{label}: price ({input_id} for {region})")
        else:
            row["cost_per_year"] = r(qty * price)
        running.append(row)

    hydroponic = is_hydroponic(build)
    if hydroponic or is_decoupled(build):
        # Bought nutrients: N the crop needs (harvest x N per kg / N use efficiency), as the
        # catalog recipe's salts (decoupled: less the share fish water replaces). Micronutrients
        # and pH acid are not priced.
        recipe = (catalog.rules.get("hydroponic_nutrient_recipe_kg_salt_per_kg_n") or {}).get("values") or {}
        n_kg = drivers.get("nutrient_n_kg_yr")
        if not recipe:
            gaps.add("hydroponic nutrients: no recipe (design rule hydroponic_nutrient_recipe_kg_salt_per_kg_n)")
        for salt, kg_per_kg_n in recipe.items():
            add_running(f"nutrient_{salt}", f"Nutrient salt: {NUTRIENT_SALT_LABELS.get(salt, salt)}",
                        n_kg * float(kg_per_kg_n) if n_kg is not None else None, "kg/yr", f"{salt}_price_per_kg")
        gaps.add("hydroponic nutrients: micronutrients (iron chelate, trace elements) not priced")
        gaps.add("hydroponic pH: acid to hold solution pH not priced (nitrate uptake raises pH)")
    if not hydroponic:
        add_running("feed", "Fish feed", drivers["feed_kg_yr"], "kg/yr", "fish_feed_price_per_kg")
        add_running("fingerlings", "Fingerlings", drivers["fingerlings_per_yr"], "fish/yr",
                    fingerling_input(catalog, build, region))
    if not hydroponic:
        # Candidate (Batch 057): coupled and decoupled fish loops dose chelated iron to hold about 2 mg/L Fe
        # (SRAC 454, FAO 589). Lower bound: make-up water refilled to the target; plant uptake and chelate
        # breakdown are not counted (no sourced rate). K and Ca come with the pH base (KOH, Ca(OH)2).
        fe_target = rule_value(catalog, build, "iron_target_fe_mg_per_l", case)
        fe_frac = rule_value(catalog, build, "iron_chelate_fe_mass_fraction", case)
        fe_kg = (drivers["makeup_water_m3_yr"] * fe_target / 1000.0 / fe_frac
                 if None not in (fe_target, fe_frac, drivers.get("makeup_water_m3_yr")) and fe_frac else None)
        add_running("iron_chelate", "Iron chelate (Fe-DTPA), lower bound", fe_kg, "kg/yr", "iron_chelate_fe_dtpa_price_per_kg")
        gaps.add("iron chelate: dose is a lower bound (make-up water refilled to 2 mg/L Fe); plant Fe uptake and chelate loss not sourced")
    add_running("seeds", "Seeds / plant starts", drivers["plants_started_per_yr"], "plants/yr", f"{build['plant']}_seed_price_each")
    add_running("water", "Make-up water", drivers["makeup_water_m3_yr"], "m3/yr", "water_price_per_m3")
    if build.get("propagation", {}).get("enabled"):
        # Plugs or tray cells used once per plant start (opt-in, so older builds are unchanged).
        add_running("propagation", "Propagation plugs or tray cells", drivers["plants_started_per_yr"],
                    "plants/yr", "propagation_cell_price_each")

    heating = build.get("heating", {})
    heat_pump_kwh = 0.0
    heating_source = heating.get("source", "gas_boiler")
    if heating.get("enabled"):
        # Heat demand is recorded as m3 of gas a boiler-heated greenhouse burns per m2 per year.
        site_heat = site.get("heat")
        if site_heat is not None:
            # Site heat model: boiler gas per m2 from src/heat_demand.py for the chosen setpoints.
            demand = pick(site_heat["gas_m3_m2_yr"], case, "low") if site_heat["gas_m3_m2_yr"] else None
        else:
            demand, _ = running_value(catalog, "greenhouse_heat_demand_m3_gas_per_m2_yr", region, case, build)
        gas_qty = drivers["structure_area_m2"] * demand if demand is not None else None
        # Lamp heat: LED electricity ends up as heat inside the cover. With lamp_heat_credit
        # "capped_monthly" it replaces heating month by month, never more than that month's demand.
        lamp_credit_kwh = 0.0
        if (lit is not None and lit.get("lamp_heat_credit") == "capped_monthly" and lamp_kwh_by_month
                and site_heat is not None and site_heat.get("monthly_share")):
            heat_yr = drivers["structure_area_m2"] * pick(site_heat["heat_kwh_th_m2_yr"], case, "low")
            lamp_credit_kwh = sum(min(lamp_kwh_by_month[m], heat_yr * site_heat["monthly_share"][m]) for m in range(12))
            if gas_qty is not None and heat_yr > 0:
                gas_qty = gas_qty * (1 - lamp_credit_kwh / heat_yr)
        elif lit is not None and lit.get("lamp_heat_credit") == "capped_monthly":
            gaps.add("lamp heat credit: needs site_models.heat_demand (monthly heat) and a priced lamp electricity line")
        drivers["lamp_heat_credit_kwh_yr"] = lamp_credit_kwh
        if heating_source == "gas_boiler":
            add_running("heating", "Heating gas", gas_qty, "m3 gas/yr", "natural_gas_price_per_m3")
            if not any(c["category"] == "heating" for c in components):
                gaps.add("gas boiler and heating installation: no catalog price (the glasshouse price excludes heating)")
        elif heating_source == "heat_pump":
            # Same heat, delivered by an electric heat pump: heat (kWh) = gas m3 x heat per m3 of gas;
            # electricity = heat / seasonal COP.
            heat_per_m3, _ = running_value(catalog, "gas_heat_kwh_per_m3", region, case, build)
            cop, _ = running_value(catalog, "heat_pump_seasonal_cop", region, case, build)
            heat_kwh = gas_qty * heat_per_m3 if gas_qty is not None and heat_per_m3 is not None else None
            if site_heat is not None:
                # The heat model gives the heat itself, so no gas-to-heat conversion is needed.
                heat_kwh = drivers["structure_area_m2"] * pick(site_heat["heat_kwh_th_m2_yr"], case, "low")
            if heat_kwh is not None:
                heat_kwh = max(0.0, heat_kwh - lamp_credit_kwh)
            drivers["heat_demand_kwh_yr"] = heat_kwh
            if heat_kwh is None:
                gaps.add("heat pump: heat demand in kWh (needs greenhouse_heat_demand and gas_heat_kwh_per_m3)")
            elif cop is None:
                gaps.add(f"heat pump: seasonal COP (heat_pump_seasonal_cop for {region})")
            else:
                heat_pump_kwh = heat_kwh / cop
                if power_price is None:
                    gaps.add("heat pump: electricity price")
                running.append({
                    "line_id": "heating", "label": "Heat pump electricity", "quantity": r(heat_pump_kwh, 0),
                    "quantity_unit": "kWh/yr", "unit_price": r(power_price, 4),
                    "cost_per_year": r(heat_pump_kwh * power_price) if power_price is not None else None,
                    "input_id": "heat_pump_seasonal_cop",
                })
            if not any(c["category"] == "heating" for c in components):
                gaps.add("heat pump: no heating component chosen, so its build cost is left out")
        else:
            raise ConfigError(f"Unknown heating.source '{heating_source}'. Known: gas_boiler, heat_pump")

    cooling_kwh = 0.0
    site_cool = site.get("cooling")
    if site_cool is not None:
        # Fan-pad electricity per m2 of covered floor (site cooling model), at the location's tariff.
        cooling_kwh = drivers["structure_area_m2"] * pick(site_cool["kwh_m2_yr"], case, "low")
        if power_price is None:
            gaps.add("cooling: electricity price")
        running.append({
            "line_id": "cooling", "label": "Cooling electricity (fan-pad)", "quantity": r(cooling_kwh, 0),
            "quantity_unit": "kWh/yr", "unit_price": r(power_price, 4),
            "cost_per_year": r(cooling_kwh * power_price) if power_price is not None else None,
            "input_id": "site_models.cooling",
        })
    if site.get("ph") is not None and not hydroponic:
        # Base bought to hold pH: g per kg of feed (UQ-019: mid = no returns credited) x feed, priced as KOH.
        g_per_kg = rule_value(catalog, build, "ph_base_g_per_kg_feed", case)
        base_kg = drivers["feed_kg_yr"] * g_per_kg / 1000.0 if drivers["feed_kg_yr"] is not None and g_per_kg is not None else None
        drivers["ph_base_kg_yr"] = base_kg
        add_running("ph_base", "pH base (priced as KOH)", base_kg, "kg/yr", "ph_base_koh_price_per_kg")

    regime_id = build.get("labour_regime")
    labour = {"regime_id": regime_id, "hours_per_year": None, "cost_per_year": None, "costed": False}
    if regime_id:
        regime = catalog.labour_regimes.get(regime_id)
        if regime is None:
            raise ConfigError(f"Unknown labour_regime '{regime_id}'. Known: {', '.join(catalog.labour_regimes)}")
        per_m2 = pick(as_range(regime.get("hours_per_m2_yr")), case, "low")
        per_kg = pick(as_range(regime.get("hours_per_kg_output")), case, "low")
        hours = None
        if regime.get("task_model"):
            hours = labour_task_hours(build, drivers, case, labour, gaps)
        elif per_m2 is not None:
            hours = per_m2 * drivers["grow_area_m2"]
        elif per_kg is not None and drivers["plant_kg_yr"] is not None:
            hours = per_kg * (drivers["plant_kg_yr"] + (drivers["fish_kg_yr"] or 0))
        labour["hours_per_year"] = r(hours, 0)
        labour["costed"] = bool(regime.get("costed", True))
        if hours is not None and labour["costed"]:
            labour["cost_per_year"] = r(hours * wage) if wage is not None else None
        labour["label"] = regime["label"]
    else:
        gaps.add("labour regime not chosen")

    # Plumbing, valves, fittings and small parts are not itemised in the catalog. UVI's build
    # spent a sourced share of hardware cost on them, so add that share as its own line.
    frac = rule_value(catalog, build, "plumbing_misc_fraction_of_hardware_capex", case)
    misc_life = rule_value(catalog, build, "plumbing_misc_lifetime_years", case)
    hardware = sum(l["capex_total"] or 0 for l in lines if l["category"] != "structure")
    if frac is not None and hardware:
        misc_total = hardware * frac
        lines.append({
            "component_id": "allowance_plumbing_misc", "category": "plumbing_misc",
            "name": "Plumbing, valves, fittings and small parts (UVI share of hardware cost)",
            "quantity": None, "quantity_unit": "allowance", "capex_total": r(misc_total),
            "capex_per_year": r(misc_total / misc_life) if misc_life else None,
            "electricity_kwh_yr": None, "electricity_cost_per_year": None, "missing": [],
        })

    elec_kwh = sum(l["electricity_kwh_yr"] or 0 for l in lines) + heat_pump_kwh + cooling_kwh
    capex_total = sum(l["capex_total"] or 0 for l in lines)
    cost_rows = []
    for l in lines:
        if l["capex_per_year"] is not None:
            cost_rows.append((f"build: {l['category']} ({l['component_id']})", l["capex_per_year"]))
        if l["electricity_cost_per_year"] is not None:
            cost_rows.append((f"electricity: {l['category']} ({l['component_id']})", l["electricity_cost_per_year"]))
    for row in running:
        if row["cost_per_year"] is not None:
            cost_rows.append((f"running: {row['label']}", row["cost_per_year"]))
    if labour["cost_per_year"] is not None:
        cost_rows.append(("running: labour", labour["cost_per_year"]))
    total = sum(v for _, v in cost_rows)
    plant_kg = drivers["plant_kg_yr"]
    fish_kg = drivers["fish_kg_yr"] or 0

    # Fish sales offset (opt-in, build["fish_credit"]["enabled"]): the fish sold at a candidate
    # price, set against the counted cost. Reported on its own line; the counted cost is unchanged.
    # Net cost per kg of plant = (counted cost - fish kg x fish price) / plant kg, the plant price
    # at which the unit covers its counted cost (scenario estimate, not validated).
    fish_credit = None
    if (build.get("fish_credit") or {}).get("enabled") and not hydroponic:
        input_id = f"{build['fish']}_sale_price_per_kg"
        price, item = running_value(catalog, input_id, region, case, build, gaps)
        if price is None:
            gaps.add(f"fish sales offset: price ({input_id} for {build.get('location')} / {region})")
        elif plant_kg:
            credit = fish_kg * price
            fish_credit = {
                "input_id": input_id, "unit_price": r(price, 4), "fish_kg_yr": r(fish_kg, 1),
                "credit_per_year": r(credit),
                "net_cost_per_kg_plant": r((total - credit) / plant_kg, 3),
                "basis": (item or {}).get("price_basis") or (item or {}).get("origin"),
            }
    breakdown = [
        {"line": name, "cost_per_year": r(v), "per_kg_plant": r(v / plant_kg, 3) if plant_kg else None,
         "share": r(v / total, 4) if total else None}
        for name, v in sorted(cost_rows, key=lambda x: -x[1])
    ]
    return {
        "case": case,
        "sizing": {k: (r(v, 3) if isinstance(v, (int, float)) or v is None else v) for k, v in drivers.items()},
        "components": lines,
        "running": running,
        "labour": labour,
        "electricity_kwh_yr": r(elec_kwh, 0),
        "electricity_price_used": power_price,
        "wage_used": wage,
        "capex_total": r(capex_total),
        "annual_cost_counted": r(total),
        "cost_per_kg_plant": r(total / plant_kg, 3) if plant_kg else None,
        "cost_per_kg_all_output": r(total / (plant_kg + fish_kg), 3) if plant_kg else None,
        "cost_per_m2_grow_yr": r(total / drivers["grow_area_m2"], 3) if drivers["grow_area_m2"] else None,
        "fish_credit": fish_credit,
        "heating_source": heating_source if heating.get("enabled") else None,
        "site_models": site.get("enabled", []),
        "breakdown": breakdown,
        "gaps": sorted(gaps),
    }


def resolve_components(catalog: Catalog, build: dict) -> list[dict]:
    chosen = []
    fish_only = set((catalog.rules.get("fish_only_categories") or {}).get("values") or []) if is_hydroponic(build) else set()
    for category, ids in build.get("components", {}).items():
        if category.startswith("_") or ids in (None, [], "") or category in fish_only:
            continue
        for cid in ids if isinstance(ids, list) else [ids]:
            comp = catalog.component(cid)
            if comp["category"] != category:
                raise ConfigError(f"Component '{cid}' is a {comp['category']}, not a {category}.")
            if comp["region"] not in (build["region"], "any"):
                raise ConfigError(f"Component '{cid}' is priced for {comp['region']}, not {build['region']}.")
            arch = comp.get("architectures")
            if arch and build["grow_architecture"] not in arch:
                raise ConfigError(f"Component '{cid}' does not fit a {build['grow_architecture']} system.")
            chosen.append(comp)
    return chosen


def validate_build(catalog: Catalog, build: dict) -> None:
    if build.get("system_type", "aquaponic") not in SYSTEM_TYPES:
        raise ConfigError(f"Unknown system_type '{build.get('system_type')}'. Known: {', '.join(SYSTEM_TYPES)}")
    if build.get("tax_view", "as_listed") not in TAX_VIEWS:
        raise ConfigError(f"Unknown tax_view '{build.get('tax_view')}'. Known: {', '.join(TAX_VIEWS)}")
    for key in ("region", "location", "fish", "plant", "grow_architecture"):
        if not build.get(key):
            raise ConfigError(f"The build needs '{key}'.")
    if build["fish"] not in catalog.fish:
        raise ConfigError(f"Unknown fish '{build['fish']}'. Known: {', '.join(catalog.fish)}")
    if build["plant"] not in catalog.plants:
        raise ConfigError(f"Unknown plant '{build['plant']}'. Known: {', '.join(catalog.plants)}")
    archs = catalog.rules.get("architectures", {}).get("values", ["dwc_raft", "nft", "media_bed"])
    if build["grow_architecture"] not in archs:
        raise ConfigError(f"Unknown grow_architecture '{build['grow_architecture']}'. Known: {', '.join(archs)}")


def compare_alternatives(catalog: Catalog, build: dict, components: list[dict], base_mid: dict) -> list[dict]:
    out = []
    base = base_mid["cost_per_kg_plant"]
    for comp in components:
        for alt in catalog.alternatives(comp, build["region"], build["grow_architecture"]):
            swapped = [alt if c is comp else c for c in components]
            res = evaluate_case(catalog, build, "mid", swapped, site_models(catalog, build, swapped))
            alt_line = next(l for l in res["components"] if l["component_id"] == alt["component_id"])
            out.append({
                "category": comp["category"],
                "instead_of": comp["component_id"],
                "alternative": alt["component_id"],
                "alternative_name": alt["name"],
                "cost_per_kg_plant_mid": res["cost_per_kg_plant"],
                "change_per_kg_plant_mid": r(res["cost_per_kg_plant"] - base, 3)
                if res["cost_per_kg_plant"] is not None and base is not None else None,
                "alternative_missing": alt_line["missing"],
                "trade_offs": alt.get("trade_offs", []),
            })
    return sorted(out, key=lambda x: (x["category"], x["change_per_kg_plant_mid"] if x["change_per_kg_plant_mid"] is not None else 1e9))


# --- optional simulator cross-check ----------------------------------------

def simulation_check(catalog: Catalog, build: dict, mid: dict, days: int) -> dict:
    plant = catalog.plants[build["plant"]]
    if is_hydroponic(build) or is_decoupled(build):
        return {"status": "not_available", "reason": "The crop-cycle simulator models one coupled loop; it has no bought-nutrient or two-loop mode."}
    if not plant.get("simulation_supported") or build["grow_architecture"] != "dwc_raft":
        return {"status": "not_available",
                "reason": f"The crop-cycle simulator has no calibration for {build['plant']}, or the grow unit is not a DWC raft."}
    s = mid["sizing"]
    if s.get("feed_kg_day") is None or s.get("fish_tank_volume_m3") is None:
        return {"status": "not_available", "reason": "Sizing is incomplete (feed or tank volume missing)."}
    base = plant.get("simulation_base_scenario")
    scenario = json.loads((PROJECT_ROOT / base if base else BASE_SIM_SCENARIO).read_text(encoding="utf-8"))
    rate = scenario["feeding"]["feed_rate_percent_body_weight_per_day"] / 100.0
    biomass = s["feed_kg_day"] / rate
    avg_kg = scenario["fish_batch"]["average_weight_g"] / 1000.0
    area = s["grow_area_m2"]
    density = species_value(plant, "planting_density_plants_per_m2", "mid", build, "plant") or 8.0
    cycle_days = species_value(plant, "cycle_days", "mid", build, "plant") or 28.0
    scenario["scenario_id"] = f"configurator_{build.get('build_id', 'build')}"
    # Basil now uses growth-based N uptake (PR #11), which already scales with volume. The legacy
    # placeholder fallback is in mg/L per plant per day, so rescale it to keep mg per plant constant.
    base_volume_l = scenario["system"]["water_volume_l"]
    new_volume_l = s["system_water_m3"] * 1000
    nm = scenario.get("nitrogen_model", {})
    if nm.get("plant_nitrate_uptake_mode") == "placeholder" and "nitrate_uptake_mg_l_per_plant_day" in nm:
        nm["nitrate_uptake_mg_l_per_plant_day"] = round(nm["nitrate_uptake_mg_l_per_plant_day"] * base_volume_l / new_volume_l, 6)
    scenario["system"]["water_volume_l"] = round(new_volume_l, 1)
    scenario["system"]["fish_tank_volume_l"] = round(s["fish_tank_volume_m3"] * 1000, 1)
    scenario["system"]["plant_zone_volume_l"] = round((s.get("hydro_volume_m3") or 0) * 1000, 1)
    scenario["system"]["recirculation_rate_lph"] = round(s["recirculation_flow_lph"], 1)
    scenario["system"]["nitrification_surfaces"]["raft_grow_area_m2"] = round(area, 2)
    scenario["system"]["nitrification_surfaces"]["basis"] = "configurator: sized from catalog design rules"
    scenario["fish_batch"]["total_biomass_kg"] = round(biomass, 2)
    scenario["fish_batch"]["count"] = max(1, round(biomass / avg_kg))
    scenario["plant_crop"]["plant_count"] = max(1, round(area * density))
    scenario["operations_policy"]["water_top_up_l_per_day"] = round((s["makeup_water_m3_yr"] or 0) / 365 * 1000, 1)

    spec = importlib.util.spec_from_file_location("simulate_crop_cycle", CROP_CYCLE_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "configurator_scenario.json"
        path.write_text(json.dumps(scenario, indent=2), encoding="utf-8")
        result = module.run_cycle(path, days)
    last = result["daily"][-1] if result["daily"] else {}
    harvested = result["summary"]["total_harvested_mass_kg"]
    return {
        "status": "ran",
        "days": days,
        "note": "Simulator cross-check of the sized system (one growing period). Model context only: not a fish-safety, aeration or yield proof.",
        "fish_biomass_kg_simulated": round(biomass, 1),
        "harvested_kg": harvested,
        "harvested_kg_per_m2": round(harvested / area, 3) if area else None,
        "catalog_yield_per_cut_kg_per_m2": r(s["plant_kg_yr"] / area / (365 / cycle_days), 3) if s.get("plant_kg_yr") else None,
        "mean_plant_growth_score": result["summary"]["mean_plant_growth_score"],
        "final_tan_mg_L": last.get("tan_mg_L"),
        "final_unionized_nh3_mg_L": last.get("unionized_nh3_mg_L"),
        "final_nitrate_mg_L": last.get("nitrate_mg_L"),
        "final_pH": last.get("pH"),
    }


# --- entry points -----------------------------------------------------------

def market_check(catalog: Catalog, build: dict, components: list[dict]) -> dict:
    """Tie every price the build uses to its market (region, currency, price year).

    A currency that differs from the location's currency is an error, since no exchange rate is
    applied inside a build. A price with no recorded year, or one taken from another place in the
    same region, is reported as a flag rather than hidden.
    """
    loc = catalog.locations.get(build["location"], {})
    currency = loc.get("currency_code")
    tags, flags = [], []

    def check(kind: str, item_id: str, market: dict | None, cur: str | None):
        if cur is not None and currency is not None and cur != currency:
            raise ConfigError(f"{kind} '{item_id}' is priced in {cur}, but location '{build['location']}' uses {currency}.")
        if market is None:
            flags.append(f"{item_id}: no market tag (region, currency, price year)")
            return
        if market.get("price_year_basis") == "not_a_price":
            return
        tags.append({"kind": kind, "id": item_id, **market})
        if market.get("price_year_basis") == "not_recorded" or not market.get("price_year"):
            flags.append(f"{item_id}: price year not recorded")
        if market.get("place"):
            flags.append(f"{item_id}: priced for {market['place']}, used for location '{build['location']}'")

    for comp in components:
        cp = comp.get("capex_per_unit")
        if cp is not None:
            check("component", comp["component_id"], cp.get("market"), comp.get("currency_code"))
    overrides = build.get("running_overrides", {})
    loc_running = location_running(catalog, build)
    for (input_id, region), item in sorted(catalog.running.items()):
        if region == build["region"] and input_id not in overrides and input_id not in loc_running:
            check("running_input", input_id, item.get("market"), item.get("currency_code"))
    for input_id, item in sorted(loc_running.items()):
        if input_id not in overrides:
            check("running_input", f"{input_id} (location {build['location']})", item.get("market"), item.get("currency_code"))
    for key in ("wage_per_hour", "electricity_per_kwh"):
        rate = loc.get(key)
        if isinstance(rate, dict) and key not in overrides:
            year = rate.get("price_year")
            if not year:
                flags.append(f"location {build['location']}.{key}: price year not recorded")
            elif None in (year.get("low"), year.get("high")):
                flags.append(f"location {build['location']}.{key}: price year recorded for one end of the range only")
    return {"currency_code": currency, "tags": tags, "flags": sorted(set(flags))}


def tax_views(catalog: Catalog, build: dict, components: list[dict], site: dict) -> dict:
    """Cost per kg with every price put on the same VAT basis: with VAT and without VAT.

    The main cases use prices as listed (or the build's own tax_view). These two views let the same
    build be compared as a buyer who pays VAT/GST and as a registered business that reclaims it, so
    tax treatments (and later subsidies) can be compared across markets.
    """
    out = {}
    for view in ("incl_vat", "excl_vat"):
        b = copy.deepcopy(build)
        b["tax_view"] = view
        cases = {case: evaluate_case(catalog, b, case, components, site) for case in CASES}
        tax_gaps = sorted({g for c in cases.values() for g in c["gaps"] if g.startswith("tax: ")})
        out[view] = {
            "note": TAX_VIEW_NOTES[view],
            "cost_per_kg_plant": {case: cases[case]["cost_per_kg_plant"] for case in CASES},
            "cost_per_kg_all_output": {case: cases[case]["cost_per_kg_all_output"] for case in CASES},
            "annual_cost_counted": {case: cases[case]["annual_cost_counted"] for case in CASES},
            "prices_used_as_listed": tax_gaps,
        }
    return out


def build_result(build: dict, components_path: Path = DEFAULT_COMPONENTS,
                 species_path: Path = DEFAULT_SPECIES, locations_path: Path = DEFAULT_LOCATIONS,
                 run_simulation: bool | None = None) -> dict:
    catalog = Catalog(load_json(components_path), load_json(species_path), load_json(locations_path))
    validate_build(catalog, build)
    components = resolve_components(catalog, build)
    market = market_check(catalog, build, components)
    site = site_models(catalog, build, components)
    cases = {case: evaluate_case(catalog, build, case, components, site) for case in CASES}
    currency = catalog.locations.get(build["location"], {}).get("currency_code")
    result = {
        "estimate_status": "scenario_estimate",
        "label": f"{LABEL} {SCOPE_NOTE}",
        "generated_by": "scripts/configure_system.py",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "build": build,
        "currency_code": currency,
        "catalog_files": [rel(components_path), rel(species_path), rel(locations_path)],
        "case_definitions": {
            "low_cost": "cheapest end of every price, longest life, highest yield, lowest labour",
            "mid": "midpoint of every range",
            "high_cost": "dearest end of every price, shortest life, lowest yield, highest labour",
        },
        "cases": cases,
        "alternatives_mid": compare_alternatives(catalog, build, components, cases["mid"]),
        "gaps": sorted(set().union(*(set(c["gaps"]) for c in cases.values()))),
        "site_models": {k: v for k, v in site.items() if k != "gaps"},
        "market": market,
        "species_legal": species_legal(build),
        "tax_view": build.get("tax_view", "as_listed"),
        "tax_views": tax_views(catalog, build, components, site),
        "not_included": SCOPE_NOTE,
    }
    sim = build.get("simulation_check") if run_simulation is None else ({"days": 28} if run_simulation else None)
    if sim:
        result["simulation_check"] = simulation_check(catalog, build, cases["mid"], int(sim.get("days", 28)))
    return result


def species_legal(build: dict) -> dict:
    """Legal status of the build's plant and fish where it is priced (candidate register, Batch 056).
    A banned species is reported here; the break-even view drops such pairs before ranking."""
    spec = importlib.util.spec_from_file_location("species_legal", SPECIES_LEGAL_SCRIPT)
    sl = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sl)
    out = {"plant": sl.legal_status(build["plant"], build["location"])}
    if not is_hydroponic(build):
        out["fish"] = sl.legal_status(build["fish"], build["location"])
    return out


def summary_lines(result: dict) -> list[str]:
    cur = result["currency_code"] or ""
    b = result["build"]
    c = result["cases"]
    mid = c["mid"]
    s = mid["sizing"]

    def three(key: str, nd: int = 2) -> str:
        vals = [c[k].get(key) for k in CASES]
        return " / ".join("n/a" if v is None else f"{v:,.{nd}f}" for v in vals)

    def fmt(v, nd=1):
        return "n/a" if v is None else f"{v:,.{nd}f}"

    lines = [
        f"CONFIGURATOR  {b.get('build_id', '')}  [{LABEL}]",
        (f"  {b['fish']} + {b['plant']}, {b['grow_architecture']}, {b['region']} (prices for {b['location']}, {cur})"
         if not is_hydroponic(b) else
         f"  NO-FISH HYDROPONIC BASELINE: {b['plant']}, {b['grow_architecture']}, {b['region']} (prices for {b['location']}, {cur}), bought nutrients")
        + ("  [DECOUPLED: fish RAS + separate plant loop, top-up salts]" if is_decoupled(b) else ""),
        f"  labour: {mid['labour'].get('label', 'not chosen')}",
        "  legal (" + b["location"] + "): " + "; ".join(f"{v['species']} {v['label'].lower()}"
                                                      for v in result["species_legal"].values()),
        "",
        f"  Cost per kg of plant output (low cost / mid / high cost): {cur} {three('cost_per_kg_plant')}",
        f"  Cost per kg of all output, fish included:                 {cur} {three('cost_per_kg_all_output')}",
        f"  Annual cost counted:  {cur} {three('annual_cost_counted', 0)}     Build cost (total): {cur} {three('capex_total', 0)}",
    ]
    if any(c[k].get("fish_credit") for k in CASES):
        vals = " / ".join("n/a" if not c[k].get("fish_credit") else f"{c[k]['fish_credit']['net_cost_per_kg_plant']:,.2f}"
                          for k in CASES)
        prices = " / ".join("n/a" if not c[k].get("fish_credit") else f"{c[k]['fish_credit']['unit_price']:,.0f}"
                            for k in CASES)
        lines.append(f"  After selling the fish (price {cur} {prices} per kg):     {cur} {vals}  per kg plant [fish sales offset]")
    tv = result.get("tax_views") or {}
    if tv:
        lines.append(f"  Prices used: {TAX_VIEW_NOTES[result.get('tax_view', 'as_listed')]}.")
        for view, label in (("incl_vat", "with VAT/GST   "), ("excl_vat", "without VAT/GST")):
            v = tv[view]
            vals = " / ".join("n/a" if v["cost_per_kg_plant"][k] is None else f"{v['cost_per_kg_plant'][k]:,.2f}" for k in CASES)
            n = len(v["prices_used_as_listed"])
            lines.append(f"  Cost per kg of plant, {label} (low / mid / high): {cur} {vals}"
                         + (f"  [{n} price(s) with unknown VAT basis or rate used as listed]" if n else ""))
    lines += [
        "",
        "  SYSTEM (mid case)",
        f"    grow area {fmt(s['grow_area_m2'])} m2 | minimum area {fmt(s['minimum_area_m2'])} m2 (grow + equipment)"
        f" | planning area {fmt(s.get('planning_area_m2_uvi_ratio'))} m2 (UVI land ratio)",
        f"    plant output {fmt(s['plant_kg_yr'], 0)} kg/yr | fish output {fmt(s['fish_kg_yr'], 0)} kg/yr"
        f" | feed {fmt(s['feed_kg_yr'], 0)} kg/yr ({fmt(s['feed_kg_day'], 2)} kg/day)",
        f"    fish tanks {fmt(s['fish_tank_volume_m3'], 1)} m3 | system water {fmt(s['system_water_m3'], 1)} m3"
        f" | make-up water {fmt(s['makeup_water_m3_yr'], 0)} m3/yr | electricity {fmt(mid['electricity_kwh_yr'], 0)} kWh/yr",
        water_line(s, fmt),
        f"    pump flow {fmt(s['recirculation_flow_lph'], 0)} L/h | air {fmt(s['air_flow_lpm'], 0)} L/min"
        f" | fingerlings {fmt(s['fingerlings_per_yr'], 0)}/yr | plant starts {fmt(s['plants_started_per_yr'], 0)}/yr",
        "",
        f"  WHERE THE MONEY GOES (mid case, {cur} per kg of plant output, share of counted cost)",
    ]
    for row in mid["breakdown"]:
        lines.append(f"    {row['line']:<62} {fmt(row['per_kg_plant'], 3):>9}  {row['share'] * 100:5.1f}%")
    if mid["labour"].get("hours_per_year") and not mid["labour"].get("costed"):
        lines.append(f"    owner hours needed (not costed): {mid['labour']['hours_per_year']:,.0f} h/yr")
    alts = result["alternatives_mid"]
    if alts:
        lines += ["", f"  ALTERNATIVES (swap one part, mid case, change in {cur} per kg of plant output)"]
        for a in alts:
            change = a["change_per_kg_plant_mid"]
            ch = "n/a" if change is None else f"{change:+,.3f}"
            miss = f"  [missing: {', '.join(a['alternative_missing'])}]" if a["alternative_missing"] else ""
            lines.append(f"    {a['category']:<14} {a['alternative']:<44} {ch:>9}{miss}")
            if a["trade_offs"]:
                lines.append(f"    {'':<14} trade-off: {a['trade_offs'][0]}")
    sim = result.get("simulation_check")
    if sim:
        lines += ["", "  SIMULATOR CROSS-CHECK (mid case)"]
        if sim["status"] == "ran":
            lines.append(
                f"    {sim['days']} days: harvested {sim['harvested_kg']} kg ({sim['harvested_kg_per_m2']} kg/m2;"
                f" catalog yield implies {sim['catalog_yield_per_cut_kg_per_m2']} kg/m2 per cut)"
            )
            lines.append(
                f"    final TAN {sim['final_tan_mg_L']} mg/L | NH3 {sim['final_unionized_nh3_mg_L']} mg/L"
                f" | nitrate {sim['final_nitrate_mg_L']} mg/L | pH {sim['final_pH']} (model context, not a fish-safety check)"
            )
        else:
            lines.append(f"    not run: {sim['reason']}")
    site = result.get("site_models") or {}
    if site.get("enabled"):
        lines += ["", "  SITE MODELS (" + ", ".join(site["enabled"]) + ")"]
        if site.get("heat"):
            h = site["heat"]
            gas = h.get("gas_m3_m2_yr")
            lines.append(f"    heat demand {h['heat_kwh_th_m2_yr']['low']:,.0f}-{h['heat_kwh_th_m2_yr']['high']:,.0f} kWh/m2/yr"
                         + (f" ({gas['low']}-{gas['high']} m3 gas/m2/yr)" if gas else "")
                         + f", setpoints: {', '.join(h['setpoint_cases'])}")
        if site.get("cooling"):
            k = site["cooling"]["kwh_m2_yr"]
            lines.append(f"    fan-pad cooling {k['low']:,.0f}-{k['high']:,.0f} kWh/m2/yr (confidence {site['cooling']['confidence']})")
            pw = site["cooling"].get("pad_water")
            if pw:
                lines.append(f"    fan-pad pad water {pw['annual_mean_l_per_m2_h']:.2f} L/m2 per running hour (year mean, upper value), "
                             f"{pw['l_per_m2_day']['low']:.1f}-{pw['l_per_m2_day']['high']:.1f} L/m2/day at "
                             f"{pw['hours_per_day']['low']:g}-{pw['hours_per_day']['high']:g} h/day")
        if site.get("light"):
            f = site["light"]["annual_light_factor"]
            lines.append(f"    annual light factor on yield {f['low']:.2f}-{f['high']:.2f} (structure {site['light']['structure']})")
        if site.get("lighting"):
            g = site["lighting"]
            fl = g["annual_light_factor"]
            lines.append(f"    grow lights {g['fixture']}: {g['installed_ppfd_umol_m2_s']:.0f} umol/m2/s installed, "
                         f"photon utilisation {g['photon_utilisation_fraction']['low']:.2f}-{g['photon_utilisation_fraction']['high']:.2f}, "
                         f"lamp light {g['lamp_mol_m2_yr']['low']:.0f}-{g['lamp_mol_m2_yr']['high']:.0f} mol/m2/yr, "
                         f"light factor with lights {fl['low']:.2f}-{fl['high']:.2f}, lit months {g['lit_months']['low']}, "
                         f"lamp heat credit: {g['lamp_heat_credit']}")
            lines.append(f"    caveat: {g['caveat']}")
        if site.get("oxygen"):
            o = site["oxygen"]
            ms = mid["sizing"]
            lines.append(f"    oxygen balance: water {o['water_temp_c']['low']:g}-{o['water_temp_c']['high']:g} C, DO target "
                         f"{o['do_target_mg_l']:g} mg/L, elevation {fmt(o['elevation_m'], 0) if o['elevation_m'] is not None else 'n/a'} m; "
                         f"mid: demand {fmt(ms.get('oxygen_demand_kg_day'), 2)} kg O2/day, saturation "
                         f"{fmt(ms.get('do_saturation_mg_l'), 2)} mg/L, field factor {fmt(ms.get('aeration_field_factor'), 2)}, "
                         f"aeration {fmt(ms.get('aeration_kwh_yr_oxygen_balance'), 0)} kWh/yr"
                         + (" (used)" if o["apply_to_aeration_energy"] else " (reported only)"))
        lines += [f"    note: {n}" for n in site.get("notes", [])]
    flags = result.get("market", {}).get("flags", [])
    if flags:
        lines += ["", "  MARKET FLAGS (prices used but not fully tied to this market and year)"]
        lines += [f"    - {f}" for f in flags]
    if result["gaps"]:
        lines += ["", "  GAPS (left out of the totals, never filled in)"]
        lines += [f"    - {g}" for g in result["gaps"]]
    lines += ["", f"  Not included: {SCOPE_NOTE}"]
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("build", help="build JSON file")
    parser.add_argument("--out", help="write the full result JSON here")
    parser.add_argument("--no-simulation", action="store_true", help="skip the simulator cross-check")
    args = parser.parse_args(argv)
    try:
        build = load_json(project_path(args.build))
        result = build_result(build, run_simulation=False if args.no_simulation else None)
    except ConfigError as exc:
        print(f"Error: {exc}")
        return 2
    if args.out:
        out = project_path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
