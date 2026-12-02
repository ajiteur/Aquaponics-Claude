"""Oxygen balance and aeration energy (candidate model, approved for scenario use in Batch 013; report-only for cost).

Canon: data/knowledge/models/oxygen_aeration_models.json. Evidence:
data/sources/research_reports/markdown/Aquaponics oxygen and water quality.md.

    O2 demand (kg/day)    = feed (kg/day) x (fish + nitrifiers + heterotrophs)     [kg O2 / kg feed]
    DO saturation         = Benson & Krause (USGS TM 2011.03), pressure from elevation (standard atmosphere)
    delivered efficiency  = SAE x alpha x theta^(T-20) x (beta x DO_sat(T, P) - DO_target) / DO_sat(20 C, 1 atm)
    aeration kWh/day      = O2 demand / delivered efficiency

Every output is a low/high range and a scenario estimate, not validated. It is not aeration
adequacy, oxygen-transfer capacity or total oxygen demand of a real system: plant roots,
plant ammonium uptake and mineralisation are not in the budget, and the SAE range comes from
ponds and 0.9-1.2 m diffusers, not shallow airstones.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "oxygen_aeration_models.json"
LABEL = "Scenario estimate, not validated."


def load_models(path: Path = MODEL_PATH) -> dict[str, dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return {r["model_id"]: r for r in data["records"]}


# --- saturation ---------------------------------------------------------------

def _bk(models: dict | None = None) -> dict:
    return (models or load_models())["do_saturation_benson_krause"]["coefficients"]


def do_saturation_mg_l(t_c: float, pressure_atm: float = 1.0, models: dict | None = None) -> float:
    """Fresh-water DO saturation (mg/L) at t_c and total pressure (atm), Benson & Krause."""
    co = _bk(models)
    t_k = t_c + 273.15
    c = co["c"]
    ln_do = c[0] + c[1] / t_k + c[2] / t_k ** 2 + c[3] / t_k ** 3 + c[4] / t_k ** 4
    vp = co["vapour_pressure"]
    u = math.exp(vp[0] + vp[1] / t_k + vp[2] / t_k ** 2)
    th = co["theta0"]
    theta0 = th[0] + th[1] * t_c + th[2] * t_c ** 2
    f_p = (pressure_atm - u) * (1 - theta0 * pressure_atm) / ((1 - u) * (1 - theta0))
    return math.exp(ln_do) * f_p


def pressure_atm_from_elevation(elevation_m: float, models: dict | None = None) -> float:
    """Standard-atmosphere pressure (atm) at an elevation (m)."""
    co = (models or load_models())["standard_atmosphere_pressure"]["coefficients"]
    return co["p0_pa"] * (1 - co["k_per_m"] * elevation_m) ** co["exponent"] / 101325.0


# --- demand -------------------------------------------------------------------

def oxygen_demand_kg_per_kg_feed(protein_fraction: float | None = None, models: dict | None = None) -> dict:
    """Low/high kg O2 per kg feed, split by term."""
    terms = (models or load_models())["oxygen_demand_per_kg_feed"]["terms_kg_o2_per_kg_feed"]
    fish, het = terms["fish"], terms["heterotrophs"]
    if protein_fraction is not None:
        tan = protein_fraction * terms["tan_n_per_kg_feed_protein"]["value"]
        stoich = terms["nitrifiers_g_o2_per_g_tan_n"]
        nit = {"low": tan * stoich["low"], "high": tan * stoich["high"], "basis": "stoichiometry (protein fraction given)"}
    else:
        b = terms["nitrifiers_budget"]
        nit = {"low": b["low"], "high": b["high"], "basis": "Timmons budget term (no feed protein given)"}
    split = {
        "fish": {"low": fish["low"], "high": fish["high"]},
        "nitrifiers": {"low": nit["low"], "high": nit["high"]},
        "heterotrophs": {"low": het["low"], "high": het["high"]},
    }
    return {
        "low": sum(v["low"] for v in split.values()),
        "high": sum(v["high"] for v in split.values()),
        "split": split,
        "nitrifier_basis": nit["basis"],
    }


# --- transfer -----------------------------------------------------------------

def field_factor(t_c: float, do_target_mg_l: float, pressure_atm: float, alpha: float, beta: float,
                 models: dict | None = None) -> float:
    """Field transfer as a fraction of standard transfer (0 when the target is at or above saturation)."""
    models = models or load_models()
    theta = models["aerator_field_transfer"]["parameters"]["theta"]["value"]
    cs = do_saturation_mg_l(t_c, pressure_atm, models)
    cs20 = do_saturation_mg_l(20.0, 1.0, models)
    deficit = beta * cs - do_target_mg_l
    if deficit <= 0:
        return 0.0
    return alpha * theta ** (t_c - 20.0) * deficit / cs20


def aeration_energy(feed_kg_day: float, water_temp_c: dict, do_target_mg_l: float = 5.0,
                    elevation_m: float | None = 0.0, pressure_atm: float | None = None,
                    protein_fraction: float | None = None, sae_kg_o2_per_kwh: dict | None = None,
                    models: dict | None = None) -> dict:
    """Aeration electricity range for a daily feed.

    water_temp_c: {"low": .., "high": ..}. Low-cost case pairs the low demand with the coolest water,
    the high SAE and the best alpha and beta; the high-cost case pairs the opposite ends (a stacked
    worst case, wide on purpose); mid uses midpoints and the source's mean alpha and beta.
    Either pressure_atm or elevation_m sets the pressure (pressure_atm wins).
    """
    models = models or load_models()
    params = models["aerator_field_transfer"]["parameters"]
    sae = sae_kg_o2_per_kwh or params["sae_kg_o2_per_kwh"]
    p_atm = pressure_atm if pressure_atm is not None else pressure_atm_from_elevation(elevation_m or 0.0, models)
    per_feed = oxygen_demand_kg_per_kg_feed(protein_fraction, models)
    def mid(r: dict) -> float:
        return (float(r["low"]) + float(r["high"])) / 2

    cases = {}
    for case, (d_end, t_end, eff_end) in {"low_cost": ("low", "low", "high"), "mid": ("mid", "mid", "mid"),
                                          "high_cost": ("high", "high", "low")}.items():
        if case == "mid":
            # Midpoints of demand, water temperature and SAE; the source's mean alpha and beta.
            t, demand, sae_v = mid(water_temp_c), feed_kg_day * mid(per_feed), mid(sae)
            alpha, beta = params["alpha"]["mean"], params["beta"]["mean"]
        else:
            t, demand, sae_v = float(water_temp_c[t_end]), feed_kg_day * per_feed[d_end], float(sae[eff_end])
            alpha, beta = params["alpha"][eff_end], params["beta"][eff_end]
        ff = field_factor(t, do_target_mg_l, p_atm, alpha, beta, models)
        delivered = sae_v * ff
        cases[case] = {
            "water_temp_c": t,
            "do_saturation_mg_l": round(do_saturation_mg_l(t, p_atm, models), 3),
            "field_factor": round(ff, 4),
            "o2_demand_kg_day": round(demand, 4),
            "delivered_kg_o2_per_kwh": round(delivered, 4),
            "kwh_day": round(demand / delivered, 3) if delivered > 0 else None,
        }
    mid_t = (float(water_temp_c["low"]) + float(water_temp_c["high"])) / 2
    return {
        "label": LABEL,
        "feed_kg_day": feed_kg_day,
        "do_target_mg_l": do_target_mg_l,
        "pressure_atm": round(p_atm, 4),
        "elevation_m": elevation_m if pressure_atm is None else None,
        "o2_kg_per_kg_feed": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in per_feed.items()},
        "do_headroom_mg_l_at_mid_temp": round(do_saturation_mg_l(mid_t, p_atm, models) - do_target_mg_l, 3),
        "cases": cases,
        "kwh_per_kg_feed": {c: (round(v["kwh_day"] / feed_kg_day, 3) if v["kwh_day"] and feed_kg_day else None)
                            for c, v in cases.items()},
        "not_included": "Plant root respiration, plant ammonium uptake, mineralisation, peak-hour sizing (SRAC 453 "
                        "design factor 1.5) and blower or air-line losses beyond the SAE basis.",
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Aeration energy from feed (scenario estimate, not validated).")
    ap.add_argument("--feed-kg-day", type=float, required=True)
    ap.add_argument("--temp-low", type=float, required=True)
    ap.add_argument("--temp-high", type=float, required=True)
    ap.add_argument("--elevation-m", type=float, default=0.0)
    ap.add_argument("--do-target", type=float, default=5.0)
    ap.add_argument("--protein", type=float, default=None, help="feed protein fraction, e.g. 0.32")
    a = ap.parse_args()
    res = aeration_energy(a.feed_kg_day, {"low": a.temp_low, "high": a.temp_high}, a.do_target,
                          elevation_m=a.elevation_m, protein_fraction=a.protein)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
