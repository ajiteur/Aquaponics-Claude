"""Problem likelihood: how often each problem card of the farm game is likely to happen.

Two kinds of evidence, kept apart:
  survey   shares of surveyed farms that named the problem (truths PFQ_0001-0005, candidates); not a yearly rate
  model    for cards linked to a game rule: the share of days the rule fires in the year run of the starter unit
           (src/nitrogen_balance.py, the harvest rhythm cases of runs/harvest_rhythm.json, plus unheated water from
           site climate); for start-up cards: the nitrite and ammonia days of src/biofilter_startup.py
Each card gets a class by the bands in data/knowledge/models/problem_likelihood_models.json (a convention, not
evidence). A card with no survey share, no rule count and no start-up result is a gap.
Candidate (Approval Batch 061 E). Scenario estimate, not validated. Not fish safety.

Usage:
    python scripts/problem_likelihood.py runs/problem_likelihood.json [--out result.json]
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import biofilter_startup as bs  # noqa: E402
import nitrogen_balance as nb  # noqa: E402
import water_temperature  # noqa: E402


def load_script(name: str, module_name: str):
    spec = importlib.util.spec_from_file_location(module_name, PROJECT_ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


hr = load_script("harvest_rhythm", "harvest_rhythm_for_likelihood")
bss = load_script("biofilter_startup", "biofilter_startup_script_for_likelihood")

MODEL = PROJECT_ROOT / "data" / "knowledge" / "models" / "problem_likelihood_models.json"
GUIDE = PROJECT_ROOT / "data" / "game" / "problem_guide_v0.json"
GAME = PROJECT_ROOT / "data" / "game" / "farm_game_v0.json"
LABEL = "Scenario estimate, not validated. Not fish safety."


def load(path: Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def rule_tests(species_file: str) -> dict:
    """Game rules the year run can test: rule_id -> (daily key, test). Thresholds come from the fish profile and the
    rule file, as the game reads them."""
    fish = load(PROJECT_ROOT / species_file)
    chem, env = fish["chemistry_response"], fish["environment"]
    rules = {r["rule_id"]: r for r in load(GAME)["problems"]}
    return {
        "nh3_warning": ("nh3_mg_L", lambda v, t=chem["unionized_nh3_warning_mg_L"]: v > t),
        "nh3_critical": ("nh3_mg_L", lambda v, t=chem["unionized_nh3_critical_mg_L"]: v > t),
        "fish_density_high": ("density_share_of_limit", lambda v, t=rules["fish_density_high"]["threshold_value"]: v > t),
        "nitrate_short": ("nitrate_score", lambda v, t=rules["nitrate_short"]["threshold_value"]: v < t),
        "fish_water_cool": ("water_temp_c", lambda v, t=env["preferred_temp_c"]["min"]: v < t),
    }


def year_cases(cfg: dict) -> list[dict]:
    """Share of days (%) each testable rule fires, per run case."""
    hcfg = load(PROJECT_ROOT / cfg["harvest_rhythm_run"])["harvest_rhythm"]
    scenario, _ = hr.unit(hcfg)
    u = hcfg["unit"]
    tests = rule_tests(cfg["fish_species_file"])
    runs = [(c["id"], c, u["water_temp_c"]) for c in hcfg["cases"]]
    base = hcfg["cases"][0]
    for cid in cfg["unheated_climates"]:
        runs.append((f"{base['id']}_unheated_{cid}", base,
                     {"monthly_c": water_temperature.monthly_water_c(cid), "start_day_of_year": 0}))
    out = []
    for rid, case, temp in runs:
        res = nb.run(copy.deepcopy(scenario), u["feeding"], tanks=case.get("fish_tanks", u["fish_tanks"]),
                     beds=u["plant_groups"], water_temp=temp, harvest=case.get("harvest"))
        d = res["daily"]
        out.append({"case": rid, "days": len(d),
                    "rule_days_pct": {r: round(100.0 * sum(1 for x in d if test(x[key])) / len(d), 1)
                                      for r, (key, test) in tests.items()},
                    "fish_harvest_kg_per_year": res["fish"]["harvest_kg_per_year"]})
    return out


def startup_cases(cfg: dict) -> list[dict]:
    """Days with nitrite or free ammonia over the guide levels in the first weeks, per start method and temperature."""
    scfg = load(PROJECT_ROOT / cfg["biofilter_startup_run"])["biofilter_startup"]
    scenario = bss.load_scenario(scfg)
    out = []
    for m in cfg["startup_methods"]:
        method = next(x for x in scfg["methods"] if x["id"] == m)
        for temp in cfg["startup_temps_c"]:
            r = bs.run(copy.deepcopy(scenario), method, days=scfg.get("days"), temp_c=temp, rate_case="mid",
                           tanks=scfg.get("tanks", 4))
            s = r["summary"]
            out.append({"method": m, "water_temp_c": temp, "days": scfg.get("days"), "ready_day": r["ready_day"],
                        "days_nitrite_over_guide_limit": s["days_nitrite_over_guide_limit"],
                        "days_nh3_n_over_growth_level": s["days_nh3_n_over_growth_level"],
                        "peak_nitrite_with_fish_mg_n_l": s["peak_nitrite_with_fish_mg_n_l"]})
    return out


def survey_class(share: float) -> str:
    return "common" if share >= 40 else "occasional" if share >= 10 else "rare"


def days_class(pct: float) -> str:
    return "common" if pct >= 10 else "occasional" if pct >= 1 else "rare" if pct > 0 else "not_triggered"


def classify(cards: dict, guide: dict, years: list[dict], starts: list[dict]) -> list[dict]:
    out = []
    for c in guide["problems"]:
        entry = cards[c["problem_id"]]
        row = {"problem_id": c["problem_id"], "area": c["area"], "title": c["title"]}
        survey = entry.get("survey") or []
        if survey:
            top = max(survey, key=lambda s: s["share_pct"])
            row["survey"] = survey
            row["survey_top_pct"] = top["share_pct"]
            row["survey_scope"] = "card" if any(s["scope"] == "card" for s in survey) else "group"
        rules = [r for r in c.get("game_rules") or [] if r in years[0]["rule_days_pct"]]
        if rules:
            row["rule_days_pct"] = {r: {y["case"]: y["rule_days_pct"][r] for y in years} for r in rules}
            row["rule_days_max_pct"] = max(y["rule_days_pct"][r] for y in years for r in rules)
        untested = [r for r in c.get("game_rules") or [] if r not in years[0]["rule_days_pct"]]
        if untested:
            row["rules_not_in_year_run"] = untested
        event = entry.get("model_event")
        if event:
            temps = [s["water_temp_c"] for s in starts]
            pick = [s for s in starts if event != "biofilter_startup_cool" or s["water_temp_c"] == min(temps)]
            row["startup"] = pick
        if survey and row["survey_scope"] == "card":
            row["class"], row["class_basis"] = survey_class(row["survey_top_pct"]), "survey names this problem"
        elif survey:
            row["class"] = "up_to_" + survey_class(row["survey_top_pct"])
            row["class_basis"] = "survey names a wider group: upper bound"
        elif event:
            row["class"], row["class_basis"] = "every_start", "start-up model"
        elif rules:
            row["class"], row["class_basis"] = days_class(row["rule_days_max_pct"]), "year-run rule days"
        else:
            row["class"], row["class_basis"] = "gap", "no source and no model count"
        out.append(row)
    return out


def run_spec(spec: dict) -> dict:
    cfg = spec["problem_likelihood"]
    model = load(MODEL)
    years = year_cases(cfg)
    starts = startup_cases(cfg)
    rows = classify(model["cards"], load(GUIDE), years, starts)
    counts = {}
    for r in rows:
        counts[r["class"]] = counts.get(r["class"], 0) + 1
    return {"estimate_status": "scenario_estimate", "label": LABEL, "model_id": model["model_id"],
            "classes": model["classes"], "survey_scope": model["survey_scope"], "class_counts": counts,
            "year_run_cases": years, "startup_cases": starts, "cards": rows}


def summary_lines(result: dict) -> list[str]:
    lines = [f"Problem likelihood per card ({result['label']})", "",
             "  Classes: " + ", ".join(f"{k} {v}" for k, v in sorted(result["class_counts"].items())), "",
             "  Year run, share of days each game rule fires:"]
    rules = list(result["year_run_cases"][0]["rule_days_pct"])
    lines.append("    case" + " " * 54 + "".join(f"{r[:14]:>15}" for r in rules))
    for y in result["year_run_cases"]:
        lines.append(f"    {y['case'][:56]:<58}" + "".join(f"{y['rule_days_pct'][r]:>14.1f}%" for r in rules))
    lines += ["", "  Start-up (first weeks), days over the guide levels with fish in:"]
    for s in result["startup_cases"]:
        lines.append(f"    {s['method']:<22} {s['water_temp_c']:>3} C  ready day {str(s['ready_day']):>4}  "
                     f"nitrite {s['days_nitrite_over_guide_limit']:>3} d  NH3 {s['days_nh3_n_over_growth_level']:>3} d")
    lines += ["", "  Cards:"]
    for r in result["cards"]:
        extra = f"{r['survey_top_pct']}% of farms ({r['survey_scope']})" if "survey_top_pct" in r else \
            f"rule days up to {r['rule_days_max_pct']}%" if "rule_days_max_pct" in r else ""
        lines.append(f"    {r['problem_id']:<36} {r['class']:<13} {extra}")
    return lines


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("spec")
    ap.add_argument("--out")
    a = ap.parse_args()
    result = run_spec(load(Path(a.spec)))
    if a.out:
        Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n".join(summary_lines(result)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
