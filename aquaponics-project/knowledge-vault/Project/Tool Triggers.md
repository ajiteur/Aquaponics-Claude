# Tool Triggers

When to review a new tool or platform. Written by hand. Built 2026-12-07 (asked by Ajit, list tested by [[Project/Glados Review 2026-12-07 Tool Triggers|Glados]]).

**Rule.** Keep the current stack (GitHub repo, Python engine, Obsidian vault, Claude threads, artifacts) until a trigger is met. A met trigger starts a review. It does not start a purchase.

**Limit.** Every threshold here is a judgement by Ajit and Claude (2026-12-07). None is a sourced value. Change a threshold when experience shows it is too early or too late, and record why in the [[Project/Decisions Log|Decisions Log]].

## How the triggers are checked

1. At each save point, the Gatekeeper runs `python scripts/check_tool_triggers.py`. It counts sources, crops, fish and markets, and prints "met", "near" (80 % of the threshold) or "not met".
2. The Gatekeeper answers the questions that the script lists for the other triggers.
3. The coordinator tells Ajit about each met or near trigger, in one line.
4. At every tenth save point (save-point-030, -040 and so on), re-read this note. Check that each threshold still makes sense.

## What to do when a trigger is met

1. Check the repo and the current stack first. Can GitHub, Obsidian or a script do it?
2. Research the tool, its cost (free tier first), and two alternatives, including a cheap trick (research rule, 2026-12-04).
3. Check the exit path: the data must export in an open format (CSV, JSON, BibTeX, Markdown).
4. Send Ajit a short plan with a check for each step (`AGENTS.md` 7A). Ajit decides.
5. Record the decision in the [[Project/Decisions Log|Decisions Log]].

## The triggers

"Counted" means the script checks it. "Asked" means a person answers it at the save point.

| Id | Tool to review | Trigger (judgement) | How checked | Why this trigger |
|---|---|---|---|---|
| T1 | Reference manager (Zotero or similar) | 500 distinct sources, or a wrong or duplicate source id reaches a PR | Counted (sources); asked (ids) | At this size a typed source id goes wrong (Lessons for Agents, 2026-12-04). **Near on 2026-12-07: 499 sources.** |
| T2 | Front-end tool (Lovable or similar) | Someone outside the project will use the game or configurator | Asked | Outsiders need a cleaner page than an internal artifact. |
| T3 | Database instead of JSON files | 20 crops, 10 fish or 5 markets, or one game day takes more than about 2 seconds on Ajit's PC | Counted (crops, fish, markets); asked (game time) | Hand-edited JSON gets hard to keep right at this size; a slow game day blocks play. |
| T4 | Farm record software (farmOS or similar) | A date is set for fish to go into a real unit | Asked | Start the [[Learnings/Fish Farm Practice\|Fish Farm Practice]] records checklist in a sheet on day 1; review software then. |
| T5 | Sensor data platform | A sensor or logger records data on a real or test unit | Asked | Hourly logger data outgrows a sheet fast (see [[Project/Warm Water Lettuce Plan\|Warm Water Lettuce Plan]]). |
| T6 | Paid expert | The [[Learnings/Sensitivity Ranking\|Sensitivity Ranking]] shows an open value that moves cost per kg by more than 10 %, and two research passes find no free source | Asked | Pay only where the answer moves the result. Try a farm visit first. |
| T7 | Cloud host or real game engine | Two or more people use the game at the same time, or a planned game feature does not fit the browser | Asked | The browser version runs on one PC for one player. |
| T8 | Work tracking (GitHub Issues or Projects first) | More than 5 PRs open, or a PR or approval batch waits more than 3 days | Asked | PR #113 waited with no review (2026-12-04). GitHub Issues is free and already there. |
| T9 | Bookkeeping software | Real money is about to be spent on a real unit | Asked | Receipts must keep prices with and without VAT/GST (Ajit, 2026-12-01). |
| T10 | Claude plan or usage | Claude usage limits stop work on 2 or more days in a month | Asked | Token efficiency rule (Ajit, 2026-11-25). |

Already started: GitHub Actions to run the tests on every PR (separate thread, 2026-12-07).

T1 acted on 2026-12-08: 573 sources, Zotero set up. See [[Project/Zotero|Zotero]].

## Status 2026-12-07

| Id | Count | Threshold | Status |
|---|---|---|---|
| T1 | 499 sources | 500 | near (open PRs #142-#145 add more) |
| T3 | 3 crops | 20 | not met |
| T3 | 2 fish | 10 | not met |
| T3 | 2 markets | 5 | not met |

Asked triggers: none met. T8 has 4 open PRs (#142-#145).

## Related Notes

- [[Project/Project|Project]]
- [[Project/Save Points|Save Points]]
- [[Project/Glados Question Persona|Glados Question Persona]]
