# Glados Review 2026-12-10 Adjacent Fields

A run of [[Project/Glados Question Persona|Glados]] on the ranked lever list in [[Learnings/Adjacent Field Solutions|Adjacent Field Solutions]]. Written by hand, 2026-12-10, on branch `claude/project-thread-7xehqs` (main after PR #156). Part of the plan Ajit chose on 2026-12-10 (option C).

**Input.** The eight ranked levers and the "set aside" list.

**Result.** 10 questions. 4 pick up, 2 narrow it, 2 already answered, 2 not now, 0 reject. The main new work is a potassium balance before the lime swap, and the KERC net-metering rule before the PV lever.

| # | Question (Ajit's style) | Verdict | Checks and reason |
|---|---|---|---|
| 1 | If we put lime instead of KOH, where does the basil get its potassium from, and at what cost? | **Pick up** | No K balance in the repo (search for "potassium" finds only fertiliser names in `scripts/configure_system.py`). Moves cost by up to 14 %. Evidence exists (plant K uptake, feed K). Do it before the lime lever is used. |
| 2 | Is net metering even allowed for an aquaculture LT-5 connection in Karnataka, and how is the extra kWh paid? | **Pick up** | ADJ_0008 says net metering 1-1,000 kW for non-domestic, but the settlement rule is in the 2026 Regulations, not read. It decides between 9 % and 22 %. Tier 1 source exists. |
| 3 | How do we measure DO to switch the blower: which probe, and at what cost? | **Pick up** | DO meters are a gap in the equipment inventory (2026-11-25). Blower control is lever 5. Commercial sources exist. |
| 4 | Can we not stack all of these and see the cost per kg with all of them on? | **Narrow it** | `scripts/cost_levers.py` already stacks levers. Error: rows 1, 5 and 7 cut the same kWh, so a plain sum double-counts. Add PV and lime to the lever stack after approval, with the overlap rule. |
| 5 | Do the fine-bubble numbers from wastewater hold in a 1 m deep fish tank? | **Narrow it** | The oxygen balance already uses a field factor (Batch 013). Error: the DOE ratio is for deep basins, so only the ratio, not the value, can carry over. Check diffuser depth in the OWQ model, not a new model. |
| 6 | What happens in a power cut if the solar is tied to the grid? | **Already answered** | A grid-tied inverter stops when the grid fails; the battery backup is sized in [[Learnings/Fish Survival in a Power Cut|Fish Survival in a Power Cut]]. Error: PV is a cost lever, not a backup. |
| 7 | Can we not run the blower on solar in the day and the grid at night? | **Already answered** | That is lever 7 (PV sized to the average load, all used on site): INR 2.6-6.2 per kg. |
| 8 | Instead of buying BSF meal, can we not grow the larvae on basil waste and fish sludge? | **Not now** | Right idea, but no waste volume, labour or food-safety source for larvae grown on fish sludge. Error: the waste stream is too small to judge before the base unit runs. Keep as a lead. |
| 9 | Does a cold room or a zero-energy chamber pay for basil? | **Not now** | Post-harvest belongs to the logistics layer, which Ajit deferred (2026-12-02). Basil is chilling-sensitive, so a cold room needs a temperature source first. |
| 10 | Can a Dutch unit use waste heat from a factory or data centre? | **Not now** | Waste heat is a site input, not a base-unit part. Error: it tunes the model to one site; add it as a location input later. |

## Checks used

The seven checks in [[Project/Glados Question Persona|Glados Question Persona]]. Check 6 ("does it move the result") used the lever run of 2026-12-10.

## Related Notes

- [[Learnings/Adjacent Field Solutions|Adjacent Field Solutions]]
- [[Project/Glados Question Persona|Glados Question Persona]]
