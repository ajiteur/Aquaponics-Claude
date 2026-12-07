# Glados Review 2026-12-07 Tool Triggers

A run of [[Project/Glados Question Persona|Glados]] on the tool-adoption trigger list. Written by hand, 2026-12-07, on `main` after PR #140. Asked by Ajit (2026-12-07): "run it by the persona AI that thinks like me and see if anything else comes up".

**Input.** The coordinator's list of six triggers: Zotero at about 500 sources, a front-end tool when outsiders use the game, a database at about 20 crops, 10 fish or 5 markets, farm record software when the first real unit gets fish, paid experts when one unknown moves cost per kg by more than about 10 %, and a cloud host or game engine at more than one user.

**Result.** 15 questions. 7 pick up, 4 narrow it, 0 already answered, 2 not now, 2 reject. The run adds four triggers (sensor data, work tracking, bookkeeping, Claude limits), makes "game slow" measurable, labels every threshold as a judgement, and adds a count script. The result is in [[Project/Tool Triggers|Tool Triggers]].

**Finding.** The repo already cites 499 distinct sources (`python scripts/check_tool_triggers.py`, 2026-12-07). The open PRs #142-#145 add more. So the Zotero trigger is met in practice now.

No simulation was run. No new numbers about the farm are added. Every threshold below is a judgement, not a sourced value.

## Questions and verdicts

Checks: 1 already answered, 2 base unit first, 3 location-agnostic, 4 cost-first, 5 evidence exists, 6 moves the result, 7 blocked claim. For a tool question, check 4 reads "does it start from what the tool costs and what it saves?".

| # | Question (Glados) | Verdict | Checks failed | Error in the thinking | Evidence |
|---|---|---|---|---|---|
| 1 | Where did 500 sources come from? Is it a real number or a guess? | **pick up** | 5 | none. It is a fair challenge: no source gives a tool threshold. | No threshold in the list has a source. Fix: label each one as a judgement and say what it protects. |
| 2 | We are at 499 sources already. Does that mean we start Zotero now? What does it cost and what else is there? | **pick up** | none | none | `scripts/check_tool_triggers.py` counts 499 (truths plus catalogs). Ajit's research rule (2026-12-04): research cost and alternatives before a choice. No Zotero price is written here; the review finds it. |
| 3 | Can we not count the triggers automatically, instead of waiting for someone to remember? | **pick up** | none | none | Sources, crops, fish and markets are in `data/`. A short script counts them; the Gatekeeper runs it at each save point. |
| 4 | Can we not just use a spreadsheet for the farm records as well as the sensor data, and skip farmOS? | **narrow it** | none | It joins two needs in one ask. Daily records and hourly logger data are different loads. | [[Learnings/Fish Farm Practice\|Fish Farm Practice]] has the records checklist (start it in a sheet). [[Project/Warm Water Lettuce Plan\|Warm Water Lettuce Plan]] has an hourly logger. Split into T4 (records) and a new T5 (sensor data). |
| 5 | When we spend the first real money on a unit, where do we keep the receipts and the VAT and GST? | **pick up** | none | none | Decisions (Ajit, 2026-12-01): keep prices with and without VAT/GST. New trigger T9 (bookkeeping). |
| 6 | How do I know when there are too many threads and PRs to keep track of? Do we need Trello or Jira? | **narrow it** | 1 | It reaches for a new tool before it checks the current stack. GitHub Issues and Projects are already in the repo host. | PR #113 waited with no review (2026-12-04). New trigger T8; the first step is GitHub Issues, not a new tool. |
| 7 | What happens if Claude runs out of tokens or the plan limits stop the work? | **pick up** | 5 (partly) | none | Ajit's token-efficiency rule (2026-11-25). New trigger T10. |
| 8 | Can we not move the game to Lovable now, so it looks better before we show it? | **reject** | 2 | It polishes the look before the base unit works and before anyone outside asks for it. | Decisions (2026-12-02): a working base unit first. Tools (Ajit, 2026-12-07): keep the current stack; a front end reads engine output later. Stays under T2. |
| 9 | Can we not have ChatGPT or Gemini check Claude's numbers as a second opinion? | **reject** | 5 | It treats another model as corroboration. A model is not a source. | Project rule 4: corroborate against sources with a tier. The Gatekeeper review already checks each value against its source. |
| 10 | Should we not buy a website and a domain now, so the name is ours? | **not now** | 2, 4 | It is market-first. There is no outside user yet. | Decisions (2026-11-25): cost-first, not market-first. Review it under T2. |
| 11 | Is the vault getting too big for Obsidian? When do we need something else? | **not now** | 5, 6 | It plans for a problem that nobody has seen. The vault has 650 notes and no slowness is reported. | No sourced limit was found. If Ajit sees slowness, treat it as T3. |
| 12 | What does "the game gets slow" mean? How do we measure it? | **pick up** | none | none | Make it a time: one game day takes more than about 2 seconds on Ajit's PC (judgement). Time it with a stopwatch over 10 days. |
| 13 | Before we pay an expert, can we not ask a real farm on a visit? | **narrow it** | none | none in the question; it is a cheaper first step for T6. | Strategy (Ajit, 2026-12-05): model problems in advance to know what to ask on farm visits. T6 now tries a farm visit before a paid expert. |
| 14 | Who checks the triggers, and what happens when one is met? Do we just buy the tool? | **pick up** | none | none | Plan-first rule (`AGENTS.md` 7A). A met trigger starts a review and a plan for Ajit, not a purchase. |
| 15 | Can we not set dates instead, like a tool review every 3 months? | **narrow it** | 6 | A date does not track need. A trigger does. | Keep the triggers. Add one backstop: re-read the thresholds at every tenth save point (save-point-030, -040 and so on). |

## What is wrong with the thinking (the patterns)

1. **A new tool before the current stack** (questions 6, 8, 10). GitHub, Obsidian and the artifacts already do most of it. Fix: ask "can the current stack do it?" first.
2. **A model as a source** (question 9). Fix: corroborate against tiered sources only.
3. **Planning for an unseen problem** (question 11). Fix: wait for a measurable sign.
4. **Chained asks** (question 4). Two needs hid in one ask. Fix: one need per trigger.

## Changes to the list

- Every threshold is labelled a judgement (question 1).
- T1 Zotero is near now: start the review (question 2).
- A count script, `scripts/check_tool_triggers.py` (question 3).
- New T5 sensor data, split from T4 farm records (question 4).
- New T8 work tracking, GitHub Issues first (question 6).
- New T9 bookkeeping (question 5).
- New T10 Claude limits (question 7).
- T3 "game slow" is a time (question 12).
- T6 tries a farm visit first (question 13).
- A met trigger starts a review, not a purchase; backstop at every tenth save point (questions 14, 15).

## Related Notes

- [[Project/Tool Triggers|Tool Triggers]]
- [[Project/Glados Question Persona|Glados Question Persona]]
