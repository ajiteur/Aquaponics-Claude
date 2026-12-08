"""Full-cycle timeline: from a built, empty unit to steady fish and plant harvests, with sequencing.

Candidate model, pending review (Approval Batch 054). Rules: data/knowledge/models/cycle_timeline_models.json.

It joins the existing parts; it adds no new biology:

    fill and test       FAO TP 589 2-3 days (PRB_0004)
    biofilter cycling   src/biofilter_startup.py ready day (start method, water temperature, growth case)
    fish supply         own nursery phase (fish stage model) or a purchase lead time (gap)
    fish stocking       one tank each stagger interval = fish cycle / tanks (src/nitrogen_balance.py stagger rule)
    plants              sow one nursery lead time before transplant; planting groups and area from
                        src/planting_schedule.py; groups follow the feed or go in weekly
    harvests            fish: stock day + cycle days, then restock; plants: transplant + crop cycle days

Sequencing is a critical path calculation on finish-to-start links with a lag: earliest start, latest start,
slack and the critical path. Day 0 is the end of the build (the build time of a small unit is a gap).

Scenario estimate, not validated. Not fish safety. No money.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

import biofilter_startup
import fish_growth
import feeding_schedule
import fish_stages
import nitrogen_balance as nb
import planting_schedule as ps

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "data" / "knowledge" / "models" / "cycle_timeline_models.json"
LABEL = "Scenario estimate, not validated. Not fish safety."


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


# --- sequencing --------------------------------------------------------------

def critical_path(steps: dict[str, dict]) -> dict:
    """Critical path method. steps: {id: {"days": d, "after": [[id, lag_days], ...], "lead": bool}} (finish-to-start).

    A lead step (fingerlings, sowing) is scheduled as late as possible: it never delays the steps after it, and it
    starts its own days before the first of them. Its start can be below 0 (start it before the build is done).
    Returns per step: earliest start/finish, latest start/finish, slack; plus the end day and the critical path
    (zero-slack chain from a start step to the last-finishing step). Raises ValueError on a loop or a link to a
    missing step."""
    for sid, s in steps.items():
        for pred, _lag in s.get("after", []):
            if pred not in steps:
                raise ValueError(f"step {sid!r} waits for missing step {pred!r}")
    order, state = [], {}

    def visit(sid: str, path: list[str]) -> None:
        if state.get(sid) == "done":
            return
        if state.get(sid) == "open":
            raise ValueError("loop in step order: " + " -> ".join(path + [sid]))
        state[sid] = "open"
        for pred, _lag in steps[sid].get("after", []):
            visit(pred, path + [sid])
        state[sid] = "done"
        order.append(sid)

    for sid in steps:
        visit(sid, [])
    lead = {sid for sid, s in steps.items() if s.get("lead")}
    for sid in lead:
        if steps[sid].get("after"):
            raise ValueError(f"lead step {sid!r} cannot wait for other steps")
    es, ef = {}, {}
    for sid in order:
        if sid in lead:
            continue
        s = steps[sid]
        es[sid] = max([ef[p] + lag for p, lag in s.get("after", []) if p not in lead] or [0])
        ef[sid] = es[sid] + s["days"]
    end = max(ef.values())
    succ: dict[str, list[tuple[str, int]]] = {sid: [] for sid in steps}
    for sid, s in steps.items():
        for pred, lag in s.get("after", []):
            succ[pred].append((sid, lag))
    for sid in lead:
        ef[sid] = min([es[n] - lag for n, lag in succ[sid]] or [end])
        es[sid] = ef[sid] - steps[sid]["days"]
    ls, lf = {}, {}
    for sid in reversed(order):
        lf[sid] = min([ls[n] - lag for n, lag in succ[sid]] or [end])
        ls[sid] = lf[sid] - steps[sid]["days"]
    rows = {sid: {"label": steps[sid].get("label", sid), "days": steps[sid]["days"],
                  "after": [list(x) for x in steps[sid].get("after", [])],
                  "lead": sid in lead, "earliest_start": es[sid], "earliest_finish": ef[sid],
                  "latest_start": ls[sid], "latest_finish": lf[sid], "slack": ls[sid] - es[sid]}
            for sid in order}
    last = max((sid for sid in order if rows[sid]["slack"] == 0 and sid not in lead),
               key=lambda x: (ef[x], order.index(x)))
    path = [last]
    while True:
        cur = path[-1]
        preds = [p for p, lag in steps[cur].get("after", []) if p not in lead and rows[p]["slack"] == 0
                 and ef[p] + lag == es[cur]]
        if not preds:
            break
        path.append(preds[0])
    return {"order": order, "steps": rows, "end_day": end, "critical_path": list(reversed(path))}


# --- fish feed by tank -------------------------------------------------------

def feed_by_age(scenario: dict, feeding: dict, stock_g: float, market_g: float, count: int, temp_c: float,
                days: int) -> list[float]:
    """Daily feed (g) of one tank from its stocking day, clean water, no deaths; restocked at market size."""
    gm, fmodel = fish_growth.load_model(), feeding_schedule.load_model()
    do = scenario["water_state"]["dissolved_oxygen_mg_L"]
    out, w = [], stock_g
    for _ in range(days):
        feed = w * nb.ration_pct(feeding, w, temp_c, do, 0.0, fmodel, gm) / 100.0
        out.append(feed * count)
        w += fish_growth.fish_day(feed, w, temp_c, gm, do_mg_l=do)["gain_g"]
        if w >= market_g:
            w = stock_g
    return out


# --- timeline ----------------------------------------------------------------

def build(scenario: dict, feeding: dict, crop: str, *, tanks: int = 4, temp_c: float | None = None,
          start_method: dict | None = None, rate_case: str = "mid", fish_supply: str = "buy_fingerling_50g",
          plant_supply: str = "seeds_separate_nursery",
          first_transplant: str = "with_first_fish", plant_pace: str = "follow_feed", fill_case: str = "high",
          horizon_days: int | None = None, stock_g: float | None = None, cycling_temp_c: float | None = None,
          model: dict | None = None) -> dict:
    """Steps, order, critical path and a daily feed and planting timeline for one unit, crop and start method.

    stock_g: fingerling size at stocking (default: the fish stage model's smallest grow-out size). cycling_temp_c:
    water temperature during cycling only (default: temp_c). Both are lead-time levers."""
    model = model or load_model()
    st = model["steps"]
    temp = float(temp_c if temp_c is not None else scenario["water_state"]["water_temperature_c"])
    start_method = start_method or {"id": "fishless", "kind": "fishless"}
    gaps = [st["build"]["basis"]]

    # fish side: cycle, stagger, fish per tank, mean feed of the full unit
    fish = ps.fish_side(copy.deepcopy(scenario), feeding, tanks, water_temp=temp)
    cycle = fish["cycle_days_stock_to_market"]
    stagger = round(cycle / tanks)
    smodel = fish_stages.load_model()
    tilapia = smodel["species"]["tilapia"]
    fopt = model["supply_options"]["fish"][fish_supply]
    popt = model["supply_options"]["plants"][plant_supply]
    if stock_g is None and fopt["stock_g"] != tilapia["min_growout_stocking_g"]["low"]:
        stock_g = fopt["stock_g"]
    default_stock = tilapia["min_growout_stocking_g"]["low"]
    market_g = tilapia["market_size_g_by_channel"][nb.load_model()["defaults"]["market_channel"]]["low"]
    if stock_g is not None and stock_g != default_stock:
        cycle = nb.cycle_days(feeding, stock_g, market_g, lambda d: temp,
                              scenario["water_state"]["dissolved_oxygen_mg_L"], fish_growth.load_model(),
                              feeding_schedule.load_model())
        stagger = round(cycle / tanks)
        gaps.append(f"Fingerlings stocked at {stock_g:g} g: the fish cycle is {cycle} days; the grow-bed area still "
                    f"uses the mean feed of {default_stock:g} g fingerlings.")
    stock_g = stock_g or default_stock

    # biofilter
    bf_temp = float(cycling_temp_c) if cycling_temp_c is not None else temp
    bf = biofilter_startup.run(copy.deepcopy(scenario), start_method, temp_c=bf_temp, rate_case=rate_case,
                               tanks=tanks, days=200)
    ready = bf["ready_day"]
    if ready is None:
        raise ValueError("biofilter not ready within 200 days at these inputs")
    fish_in = start_method["kind"].startswith("fish_in")

    # plants
    pmodel, data = ps.load_model(), ps.catalog()
    interval = pmodel["planting_interval_days"]["value"]
    area = ps.area_by_ratio(fish["feed_g_day"]["mean"], crop, data)
    sched = ps.schedule(crop, area["mid_m2"], interval, model=pmodel, data=data)
    sow_days = round(sched["nursery"]["lead_time_days"]) if popt["nursery_days"] != 0 else 0
    crop_cycle = round(sched["cycle_days"])
    groups = sched["groups"]
    group_m2 = sched["group_area_m2"]
    ratio_low = area["ratio_band_g_m2_day"][0]

    fill = st["fill_and_test"]["days"][fill_case]
    supply_days = fopt["own_nursery_days"] or fopt["purchase_lead_days"]
    if not fopt["own_nursery_days"] and fopt["purchase_lead_days"] is None:
        gaps.append(f"Fish purchase lead time ({fopt['label']}) is a gap; counted as 0 days (order early).")
    supply_days = supply_days or 0
    if popt["nursery_days"] == 0 and popt.get("purchase_lead_days") is None:
        gaps.append(f"Plant purchase lead time ({popt['label']}) is a gap; counted as 0 days.")
    for opt in (fopt, popt):
        for field in ("extra_cost", "availability"):
            if opt.get(field) is None:
                gaps.append(f"{opt['label']}: {field.replace('_', ' ')} is a gap (market or supplier input).")
    lead = model["order_rules"]["first_transplant"]["during_cycling_lead_days"]["value"]
    if first_transplant == "during_cycling" and lead is None:
        gaps.append("First transplant during cycling: no sourced lead time; the with_first_fish rule is used.")
        first_transplant = "with_first_fish"

    steps: dict[str, dict] = {
        "fill_and_test": {"label": "Fill, run pumps, fix leaks, let chlorine go", "days": fill, "after": []},
        "biofilter_cycling": {"label": f"Biofilter cycling ({start_method['id']})", "days": 0 if fish_in else ready,
                              "after": [["fill_and_test", 0]]},
    }
    first_stock_after = [["biofilter_cycling", 0]]
    for k in range(1, tanks + 1):
        if fopt["nursery_waits_for_unit"]:
            steps[f"fingerlings_{k}"] = {"label": f"Fingerlings for tank {k} ({fopt['label']})",
                                         "days": supply_days, "after": [["biofilter_cycling", 0]]}
        else:
            steps[f"fingerlings_{k}"] = {"label": f"Fingerlings for tank {k} ({fopt['label']})",
                                         "days": supply_days, "after": [], "lead": True}
        after = first_stock_after if k == 1 else [[f"stock_tank_{k - 1}", stagger]]
        steps[f"stock_tank_{k}"] = {"label": f"Stock tank {k}", "days": 0,
                                    "after": after + [[f"fingerlings_{k}", 0]]}
    steps["grow_tank_1"] = {"label": "Grow tank 1 to market size", "days": cycle, "after": [["stock_tank_1", 0]]}
    steps["first_fish_harvest"] = {"label": "First fish harvest and restock (tank 1)", "days": 0,
                                   "after": [["grow_tank_1", 0]]}

    # daily feed of the unit from day 0, used for the follow-feed plant pace
    horizon = horizon_days or (fill + ready + cycle + groups * interval + crop_cycle + 2 * stagger)
    stock_days = {}
    tmp = critical_path(steps)
    for k in range(1, tanks + 1):
        stock_days[k] = tmp["steps"][f"stock_tank_{k}"]["earliest_start"]
    per_tank = fish["fish_per_tank"]
    tank_feed = feed_by_age(scenario, feeding, stock_g, market_g, per_tank, temp, horizon)
    feed = [0.0] * horizon
    for k, d0 in stock_days.items():
        for d in range(d0, horizon):
            feed[d] += tank_feed[d - d0]

    # Each group takes a free weekly place in the bed rotation (days from group 1 that differ by whole intervals,
    # and no two groups in the same place modulo groups x interval), so that once all groups are in, one group is
    # harvested each interval.
    first_tp = stock_days[1]
    slot = groups * interval
    transplant_days = []
    for g in range(groups):
        if plant_pace != "follow_feed":
            transplant_days.append(first_tp + g * interval)
            continue
        need = ratio_low * group_m2 * (g + 1)
        if g == 0:
            d = first_tp
            while d < horizon and feed[d] < need:
                d += 1
        else:
            used = {(x - transplant_days[0]) % slot for x in transplant_days}
            d = transplant_days[-1] + interval
            while d < horizon and (feed[d] < need or (d - transplant_days[0]) % slot in used):
                d += interval
        transplant_days.append(d)

    for g, tday in enumerate(transplant_days, start=1):
        steps[f"sow_group_{g}"] = ({"label": f"Sow plant group {g}", "days": sow_days, "after": []}
                                   if popt["nursery_waits_for_unit"] else
                                   {"label": f"Sow plant group {g}", "days": sow_days, "after": [], "lead": True})
        after = [[f"sow_group_{g}", 0]]
        if g == 1:
            after.append(["stock_tank_1", tday - first_tp])
        else:
            after.append([f"transplant_group_{g - 1}", tday - transplant_days[g - 2]])
        steps[f"transplant_group_{g}"] = {"label": f"Transplant plant group {g}", "days": 0, "after": after}
        steps[f"grow_group_{g}"] = {"label": f"Grow plant group {g}", "days": crop_cycle,
                                    "after": [[f"transplant_group_{g}", 0]]}
    steps["full_rhythm"] = {"label": "Full rhythm: fish and plant harvests every interval", "days": 0,
                            "after": [["first_fish_harvest", 0], [f"grow_group_{groups}", 0],
                                      [f"stock_tank_{tanks}", 0]]}
    cpm = critical_path(steps)
    s = cpm["steps"]
    # a nursery that waits for the unit can push the transplants later than the feed rule asked for
    transplant_days = [s[f"transplant_group_{g}"]["earliest_start"] for g in range(1, groups + 1)]
    full_day = s["full_rhythm"]["earliest_start"]
    mean_feed = fish["feed_g_day"]["mean"]
    feed_at_mean = next((d for d, f in enumerate(feed) if f >= mean_feed), None)

    # whole-bed plant crops in the first 365 days from build done (group harvests / groups)
    year1 = sum(len(range(t0 + crop_cycle, 365, slot)) for t0 in transplant_days) / groups

    # events
    events = [{"day": 0, "event": "build done: fill the unit"},
              {"day": s["biofilter_cycling"]["earliest_start"], "event": f"start cycling ({start_method['id']})"},
              {"day": s["biofilter_cycling"]["earliest_start"] + ready, "event": "biofilter ready (model signs)"}]
    for k in range(1, tanks + 1):
        d0 = s[f"stock_tank_{k}"]["earliest_start"]
        if supply_days:
            events.append({"day": s[f"fingerlings_{k}"]["earliest_start"],
                           "event": f"start fingerlings for tank {k} ({fopt['label']})"})
        events.append({"day": d0, "event": f"stock tank {k}"})
        h = d0 + cycle
        while h <= full_day + stagger:
            events.append({"day": h, "event": f"harvest and restock tank {k}"})
            h += cycle
    for g in range(1, groups + 1):
        tday = s[f"transplant_group_{g}"]["earliest_start"]
        events.append({"day": s[f"sow_group_{g}"]["earliest_start"], "event": f"sow group {g}"})
        events.append({"day": tday, "event": f"transplant group {g}"})
        events.append({"day": tday + crop_cycle, "event": f"first harvest group {g}"})
    events.sort(key=lambda e: (e["day"], e["event"]))

    weekly = []
    for w in range(0, min(horizon, full_day + 7), 7):
        planted = sum(1 for t in transplant_days if t <= w)
        f = feed[w]
        weekly.append({"day": w, "tanks_stocked": sum(1 for d in stock_days.values() if d <= w),
                       "feed_g_day": round(f, 1), "groups_planted": planted,
                       "planted_m2": round(planted * group_m2, 2),
                       "feed_g_per_planted_m2": round(f / (planted * group_m2), 1) if planted else None})

    return {
        "estimate_status": "scenario_estimate", "label": LABEL,
        "inputs": {"crop": crop, "tanks": tanks, "water_temp_c": temp, "start_method": start_method["id"],
                   "rate_case": rate_case, "fish_supply": fish_supply, "plant_supply": plant_supply, "first_transplant": first_transplant,
                   "plant_pace": plant_pace, "fill_days": fill, "fish_per_tank": per_tank,
                   "cycling_temp_c": bf_temp},
        "fish": {"cycle_days": cycle, "stagger_days": stagger, "stock_g": stock_g, "market_g": market_g,
                 "mean_feed_g_day": mean_feed},
        "biofilter": {"ready_day_of_cycling": ready, "peak_nitrite_mg_n_l": bf["summary"]["peak_nitrite_mg_n_l"],
                      "peak_nitrite_with_fish_mg_n_l": bf["summary"]["peak_nitrite_with_fish_mg_n_l"]},
        "plants": {"area_m2": area["mid_m2"], "groups": groups, "group_m2": group_m2, "interval_days": interval,
                   "sow_to_transplant_days": sow_days, "crop_cycle_days": crop_cycle,
                   "ratio_low_g_m2_day": ratio_low, "transplant_days": transplant_days},
        "milestones": {
            "first_sowing": s["sow_group_1"]["earliest_start"],
            "fingerlings_start": s["fingerlings_1"]["earliest_start"],
            "first_fish_stocked": stock_days[1], "all_tanks_stocked": stock_days[tanks],
            "first_plant_harvest": transplant_days[0] + crop_cycle,
            "all_groups_planted": transplant_days[-1],
            "first_fish_harvest": s["first_fish_harvest"]["earliest_start"],
            "feed_reaches_full_unit_mean": feed_at_mean,
            "full_rhythm": full_day,
            "plant_bed_crops_year_1": round(year1, 1),
            "plant_bed_crops_per_year_full_rhythm": round(365.0 / slot, 1),
        },
        "sequencing": cpm,
        "events": events, "weekly": weekly, "gaps": gaps,
    }
