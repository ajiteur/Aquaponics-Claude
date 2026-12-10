# Decisions Log

Newest first. Each entry gives the decision, why, and who made it.

## 2026-12-10: Scan all nine adjacent fields for cost levers (option C)

- **Broad scan of nine fields.** Asked by Ajit (2026-12-09): find solutions from adjacent fields that use the same devices or a similar environment, and compare them for our unit. Claude proposed a narrow scan of the four largest cost lines (option A). Ajit chose option C, all nine fields, on 2026-12-10. Result: [[Learnings/Adjacent Field Solutions|Adjacent Field Solutions]], [[Project/Approvals/Approval Batch 062|Approval Batch 062]].
- **No model change in this batch.** Proposed by Claude. The levers run beside the configurator; the base build and the daily engine are unchanged. Why: each lever needs Ajit's approval and, for lime, a K balance first.

## 2026-12-10: Build the project ontology before adding species (option C)

- **Ontology first, then many species.** Asked by Ajit (2026-12-10): "Wouldn't that be helpful before we populate?" Claude recommended option A (types, links, template, test, vault notes). Ajit chose option C (A plus an OWL copy). His reason: "Obsidian can work as the front end where it would be readable for me and backend would be readable for you. It'll also hopefully make decision making easier and use lesser tokens." Option B (one note) was rejected. See [[Project/Approvals/Approval Batch 063|Approval Batch 063]] and [[Ontology/Ontology|Ontology]].
- **No values in the ontology.** Proposed by Claude. Types, links and fields only; values stay in canon with their source. Outside ids (GBIF, AGROVOC) identify names, they are not evidence.

## 2026-12-09: Approval Batches 054 (additions), 056, 057, 058 and 061 approved

- **Approve the daily list as recommended.** Decided by Ajit ("All recommended", 2026-12-09 18:22 Europe/Amsterdam), the first list under the one-PR-a-day rule. Nineteen truths are accepted. See [[Project/Approvals/Approval Batches 054 to 061 (one reply)|Approval Batches 054 to 061 (one reply)]].
- **Single-source and mirror-read truths stay candidates.** LEG_0002, 0003, 0005, 0013, 0014, SPP_0002, 0003 (one source each) and HSOP_0003, 0004 (FAO read through a mirror). The batch notes said "Accept"; the Gatekeeper's list recommended "keep", and Ajit approved that list.
- **Decided but not built yet:** wire the Batch 058 prices when each species gets its run fields; water spinach and crop checks in India (056 C2); SOP steps as game actions (061 C5); pest work (061 E9).

## 2026-12-09: Write SOPs and model the harvest options (plan C)

- **Four SOPs plus a partial-harvest option in the year run.** Asked by Ajit (2026-12-09): are there SOPs for harvest and stocking, and how does the unit keep running through a fish harvest. Ajit chose plan C on 2026-12-09: SOP notes from existing truths, research for the gaps (acclimation, killing, plant cut method), purge and empty days in the year run, and sequential rearing as a model option. Claude recommended plan A (without sequential rearing); Glados rated sequential rearing "not now" because staggered tanks already give a steady rhythm. Ajit chose to see it. See [[Project/Approvals/Approval Batch 061|Approval Batch 061]].
- **Pest and breeding problems later.** Asked by Ajit (2026-12-09): "add insects and other issues that we will face when breeding and how to counter them", then "Actually let us do pest work later. Let us just add to the to do list." On the to-do list in [[Project/Status and Roadmap|Status and Roadmap]] (2za). Decided by Ajit.
- **Likelihood for every problem card (plan A).** Asked by Ajit (2026-12-09): how likely the problems are and how often. Ajit chose plan A on 2026-12-09: farm-survey shares plus year-run rule days for all 60 cards, gaps marked. Group shares count only as an upper bound. Plan B (sources only) and C (top 15 cards) were rejected. See [[Project/Problem Likelihood|Problem Likelihood]].
- **List the parts each restock pattern needs (plan A).** Asked by Ajit (2026-12-09): which infrastructure choices depend on how the restock happens. Ajit chose plan A on 2026-12-09: a parts table per pattern, backup air sized to the largest fish load, prices for harvest gear, and a 5th tank compared with purging in place. Not wired into cost per kg; that waits for the set-up cost step (Batch 044 C3). See [[Project/Restock Patterns and Parts|Restock Patterns and Parts]].
- **Defaults keep the approved run.** Proposed by Claude. No purge, same-day restock and one age group per tank stay the default, so earlier results do not change. Why: a purge and sequential rearing are choices for Ajit to approve.

## 2026-12-09: Fix four run gaps before adding many species

- **Fix first, then populate (option A).** Asked by Ajit (2026-12-09): check the whole system, including all stages, before populating crops and fish. Ajit chose option A on 2026-12-09. The audit found four gaps that keep a new species out of the year run: tilapia-only fish growth, fixed water temperature, no plant template (coriander), and no iron, potassium or calcium dose. Why: without the fixes a new species is a card only, not a run. Option B (cards now, fixes in parallel) and C (all 12 gaps first) were rejected. See [[Project/Whole System Gap Audit|Whole System Gap Audit]] and [[Project/Approvals/Approval Batch 057|Approval Batch 057]].

## 2026-12-08: One combined PR and one approval list a day

- **One merge and one approval a day.** Decided by Ajit (2026-12-08 17:26 Europe/Amsterdam): "Let us use one combined PR per day and one fixed approval each day." The Gatekeeper folds all ready PRs into the daily PR and sends one fixed list. The daily PR and list go out at 17:00 Europe/Amsterdam (Ajit confirmed 2026-12-08). Work that is ready after the list goes into the next day's PR.

## 2026-12-08: Filter species by legal status before ranking

- **Build a legal-status register of fish and crops per market, and use it as a filter.** Asked by Ajit (project chat, 2026-12-08): "make a separate list of banned seeds and fishes in india and EU ... run it across decision making". Plan B approved by Ajit (2026-12-08): India national and four states, EU, Netherlands, plus where African catfish is legal and proven.
- **A banned pair is not ranked; other statuses are shown.** Proposed by Claude. Why: a ranking must not show a combination a farm cannot legally run. "Not checked" is flagged, never read as allowed. See [[Project/Approvals/Approval Batch 056|Approval Batch 056]] B1-B3.
- **Where catfish pays is decided by cost per kg, not by the register.** Proposed by Claude, after the Glados review. Why: India and the Netherlands are test markets only (2026-12-02).

## 2026-12-08: Use Zotero as a copy of the repo sources

- **Set up Zotero for all 573 repo sources.** Tool trigger T1 was met. Ajit installed Zotero, Better BibTeX, the Connector and the Obsidian Zotero Integration plugin. Decided by Ajit.
- **The repo stays the source of truth.** Zotero keys are the repo `source_id`. New sources enter the repo first. A weekly GitHub job adds them to Zotero through the Zotero web API. Proposed by Claude; Ajit chose automation over a weekly manual import.
- **Link PDFs, do not copy them.** Zotero points to files in their original place, so the repo keeps one copy. Decided by Ajit on Claude's advice.
- **One combined PR and one fixed approval each day.** Decided by Ajit, 2026-12-08.

## 2026-12-08: Approval Batches 051 to 055 approved

- **Approve Batches 051 to 055 as recommended.** Decided by Ajit ("Approve as recommended", 2026-12-08 16:56 Europe/Amsterdam), after he merged PR #142 and tagged save-point-029. Twenty-five truths are accepted. See [[Project/Approvals/Approval Batches 051 to 055 (one reply)|Approval Batches 051 to 055 (one reply)]].
- **GLB_0017 stays a candidate.** The batch note said "Accept", but it has one source; the Gatekeeper's list recommended "keep", and Ajit approved that list.
- **Batch 054 additions wait.** A7-A9, B2 (lead-time options) and the revised C5 came after the list, so they go on the next approval list.
- **Decided but not built yet:** game start-up (051 C5, 054 C6), disease game events (053 C2), African catfish and water spinach in the many-species step (055 C1, C2).

## 2026-12-08: Track the lead-time options as an input

- **Research and test ways to cut the start-up lead time.** Asked by Ajit (project chat, 2026-12-08): "see what are methods to reduce these timings". Plan A approved by Ajit (decision card, 2026-12-08): research each method and run it as a timeline case.
- **Keep every lead-time option as a tracked input, not a one-off ranking.** Asked by Ajit (project chat, 2026-12-08): "if we purchase fishes at a certain size vs fishlings ... purchase seeds vs purchasing post nursery". The options are `supply_options` in the timeline model; price and availability are market inputs and stay gaps until a supplier gives them.
- **The default stays 50 g fingerlings and seeds** until Ajit decides ([[Project/Approvals/Approval Batch 054|Approval Batch 054]] C5).

## 2026-12-08: Check Asian, African and leading countries for new methods

- **Scan Asian and African sources in local languages for anything new.** Asked by Ajit (project chat, 2026-12-08). Ajit chose scope C first (leads list only).
- **Judge the leads and profile the leading countries (option A).** Asked by Ajit (2026-12-08, "Do deep research and take a call whether these leads are really worth it"); plan option A chosen on a decision card: verdicts, country profiles, candidate truths (Batch 055), one PR.
- **Proposed, not decided:** add African catfish as a third fish and water spinach as a warm-water crop. Choices wait in [[Project/Approvals/Approval Batch 055|Approval Batch 055]].

## 2026-12-08: Build the full aquaponics cycle timeline with sequencing

- **Show the whole cycle in one view, from an empty unit to steady harvests.** Asked by Ajit (project chat, 2026-12-08): "Do we have a lifecycle of plants and fishes or how the entire aquaponics cycle goes?"; he chose option 1 and added "make sure there is sequencing also done".
- **Plan B approved by Ajit** (decision card, 2026-12-08): the timeline with step order and critical path, plus research on build and set-up times, one PR on the PR #145 head (biofilter start-up), because PRs #142 and #145 are not merged yet. The game days wait for a later PR.
- **The Asia and Africa sources scan is a separate thread.** Model choices wait in [[Project/Approvals/Approval Batch 054|Approval Batch 054]].

## 2026-12-07: Keep the current tools until a trigger is met

- **Keep the current stack** (GitHub repo, Python engine, Obsidian vault, Claude threads, artifacts). Asked by Ajit; trigger list written 2026-12-07. Reason: a new tool costs setup and learning time, so a review starts only when a trigger in [[Project/Tool Triggers|Tool Triggers]] is met. A met trigger starts a review, not a purchase.
- **The Gatekeeper checks the triggers at each save point** with `python scripts/check_tool_triggers.py`. The thresholds are judgements by Ajit and Claude, not sourced values.
- **The question persona is now called Glados.** Named by Ajit (2026-12-07). See [[Project/Glados Question Persona|Glados Question Persona]].

## 2026-12-07: Model the biofilter start-up weeks

- **Model what happens before the biofilter is ready.** Asked by Ajit (project chat, 2026-12-06, "All 4 questions are worth starting"), question 15 of the [[Project/Persona Question Review 2026-12-06|Persona Question Review 2026-12-06]].
- **Plan B approved by Ajit** (thread, 2026-12-07, "Execute plan B as recommended"): research plus a start-up model with a nitrite pool and a run over start methods, one PR. The farm game start-up waits for a later PR.
- **The daily engine does not change.** The start-up is a separate run; `biofilter_maturity` stays 1.0. Model choices wait in [[Project/Approvals/Approval Batch 051|Approval Batch 051]].

## 2026-12-07: Count work hours per farm task

- **Build a task model for labour hours.** Ajit picked the persona question on labour hours (project chat, 2026-12-06, "All 4 questions are worth starting").
- **Option A approved by Ajit** (thread, 2026-12-07, "Go"): sourced minutes per task, scaled by plants, kg, fish batches and days; hours only; shown in the configurator as owner hours, not costed. Option B (split whole-farm hours by task shares) was not chosen, because it does not scale with the unit.
- **Own labour stays uncosted** until the logistics layer (Ajit, 2026-12-02). Model choices wait in [[Project/Approvals/Approval Batch 052|Approval Batch 052]].

## 2026-12-07: Approval Batches 048 to 050 approved

- **Approve Batches 048, 049 and 050 as recommended.** Decided by Ajit ("All recommended", project chat, 2026-12-07 06:21 Europe/Amsterdam). Twenty truths are accepted. See [[Project/Approvals/Approval Batches 048 to 050 (one reply)|Approval Batches 048 to 050 (one reply)]].
- **FAO TP 589 truths read in the FAO PDF are accepted** (Batch 048 A1-A8). The reproduction rule of Batches 039 and 045 is met for them. RAFT_0004 was not in the PDF check, so it stays a candidate.
- **Keep the SRAC 282 feeding plan and the UVI feed rate band as defaults** (Batch 048 D1, D2). FAO values are recorded as a small-unit context only.
- **Rafts default to 2 x 4 ft and are rinsed wet** (Batch 049 C1, C2). Sanitise-and-dry is a switch for a food-safety plan.
- **A night power cut uses the rest case and the backup holds 3.5 mg/L** (Batch 050 C1, C2). Indian battery hours are nameplate, an upper bound (C3).
- **Decided but not built yet:** wire the Batch 049 prices into cost per kg with the set-up and spares work (044 C3).

## 2026-12-07: Spot and fix fish and plant diseases

- **Answer persona question 9 with problem cards, not a model penalty.** Ajit chose option A on the plan (2026-12-07). Reason: no disease-loss rate for tank or aquaponic fish is sourced, so a penalty would be a guess.
- **Do not repeat the nursery cards.** Damping-off, Pythium after transplant and seedling pests stay in the nursery area; the new cards cover grow-out and fish.
- **Neem and pyrethrum are "not proven safe" in the guide** until UQ-026 is settled (proposed in [[Project/Approvals/Approval Batch 053|Approval Batch 053]] C1, waiting for Ajit). Bt on leaves and beneficial insects are the fixes all sources accept.
- **Branch on PR #142's head**, because PR #142 owns the problem guide and the vault records. Batch number 053 from the coordinator's list (051 biofilter, 052 labour).

## 2026-12-06: Find fish survival time in a power cut

- **Answer persona question 1: minutes to low DO in a power cut, backup size and cost, and a game power-cut timer.** Ajit chose option C on the plan card (2026-12-06). Ajit had picked the question from the persona review ("All 4 questions are worth starting").
- **One location-agnostic model.** Fish size, density, temperature and cut length are inputs. Power-cut frequency stays deferred (2026-12-02).
- **Size the backup for one small air pump, not the full aerator.** Reason: the fish alone need about 91 W at 3.5 mg/L, and a home battery inverter cannot carry the sized 1-1.5 kW aerators. Proposed in [[Project/Approvals/Approval Batch 050|Approval Batch 050]] C2, waiting for Ajit.
- **Batch number 050** given by the coordinator (2026-12-07).

## 2026-12-06: Check the FAO TP 589 truths in the FAO PDF

- **Read FAO TP 589 and firm up or correct the FEED, PRB and OPG candidates.** Approved by Ajit (project chat, 2026-12-06, "Do all 3").
- **Plan approved by Ajit** (decision card, 2026-12-06): check the FAO quotes word for word, cross-check four OPG truths, add new tilapia feeding truths only where canon has none, change the model only on a conflict, one PR. Carp feeding stays with the carp thread.
- **Read the PDF from Ajit's PC.** The cloud container cannot reach fao.org, and the browser pane gave no PDF text. Ajit saved `i4021e.pdf` in `data/sources/research_reports/raw/` (2026-12-06). The PDF is not committed, because it is 58.8 MB; canon cites the FAO link and page numbers.
- **No model change.** FAO's tilapia rations are at or below the SRAC 282 bands, so they are a context split. Batch 048 D1 and D2 ask Ajit whether to add them as low or small-unit cases. Choices wait in [[Project/Approvals/Approval Batch 048|Approval Batch 048]].

## 2026-12-06: Design and maintain the raft beds

- **Research the raft bed size, raft material, weight over time and cleaning, and fill only the gaps.** Asked by Ajit (project chat, 2026-12-06): "what would be the size of the float bed that we need for the plants and how will it sustain that weight over a period of time and how do I clean it?"
- **Option A approved by Ajit** (2026-12-06, "Continue everything now", relayed by the coordinator): research plus a raft bed calculator, problem cards and price candidates, one PR on the PR #129 head.
- **Model choices wait for Ajit** in [[Project/Approvals/Approval Batch 049|Approval Batch 049]] (raft size, cleaning route, wet case, low-freeboard flag, raft life).


## 2026-12-06: Approval Batches 043 to 047 approved

- **Approve Batches 043, 044, 045, 046 and 047 as recommended.** Decided by Ajit ("Merged and approve 043 to 047 as recommended", project chat, 2026-12-06 21:24 Europe/Amsterdam), after he merged the combined PR #129. Twenty-six truths are accepted. See [[Project/Approvals/Approval Batches 043 to 047 (one reply)|Approval Batches 043 to 047 (one reply)]].
- **Fish deaths past an oxygen or temperature limit use the LC50 convention** (Batch 043 C1). It is a modelling choice, not a source. **Stock the density count only** (C2), because no source gives an allowance.
- **The aerator is sized on the harvest load at the feeding-plan rate** (Batch 046 C1). The meal peak stays a report-only check (C2).
- **Carp default to the production ration; carp under 100 g get 5 meals** (Batch 047 B1, C1). UQ-025 is a context split, not a conflict.
- **Decided but not built yet:** liner life 10 years base and 15 high in the catalog (Batch 044 C2); set-up parts and yearly spares in cost per kg (044 C3); water exchange per m² of grow bed (045 C4). Later PRs build them.

## 2026-12-06: Persona question tester

- **Build a persona prompt that asks questions in Ajit's style, and judge each question with a fixed checklist.** Asked by Ajit (project chat, 2026-12-06): "I want a bot to read my messages and create a persona similar to me to ask similar styled questions and see if any of them are worth picking up. In case they aren't then what is wrong with the thinking?" Option "Review + reusable prompt" approved by Ajit (2026-12-06, "Continue everything now"). Why: a prompt runs in any thread without an API key or a script.
- **First run: 4 of 15 questions are worth picking up** (biofilter start-up, time to low DO in a power cut, labour hours per task, fish and plant diseases), plus two narrowed (duckweed area and labour, a priced PV part). The rejects come from five patterns: not checking the repo first, price-first drift, a test market treated as the target, optimising before the base unit is firm, and "free" framing. See [[Project/Persona Question Review 2026-12-06|Persona Question Review 2026-12-06]]. None is started; Ajit picks. Proposed by Claude.

## 2026-12-06: Match planting cycles to the fish batches

- **Work out the planting cycles from the fish numbers and intervals.** Asked by Ajit (project chat, 2026-12-06): "If we know how many fishes we can grow and at what intervals, can we also figure out what should be the plantation cycles as well to match?" He added nursery lead times and common nursery problems with countermeasures.
- **Plan C approved by Ajit** (2026-12-06, decision card): size the grow bed by the UVI feed ratio (method A) and check it with the year-long nitrogen balance (method B); one PR, based on the open PR #129.
- **Model choices wait for Ajit** in [[Project/Approvals/Approval Batch 045|Approval Batch 045]] (weekly planting, the nitrate floor, the lettuce seedling spare, the water exchange basis).
## 2026-12-06: Size the aerator on fish size and the harvest load

- **Use the fish size table for fish oxygen, and size the aerator for the harvest load (plan A).** Decided by Ajit (decision card in the thread "Wire fish oxygen need by size into aerators", 2026-12-06). Reason: it closes the open gap with approved data and adds no new numbers. Option B (daily only) left the aerator too small for big fish.
- **Also check the fish day/night and meal cycle.** Asked by Ajit (project chat, 2026-12-06). Done as a report-only meal-peak check with three candidate truths (FST_0016-0018). Day and night values stay a gap.
- **Model choices wait for Ajit** in [[Project/Approvals/Approval Batch 046|Approval Batch 046]].

## 2026-12-05: Add fish deaths to the model

- **Research a daily death rate per stage and add it to the model.** Asked by Ajit (project chat, 2026-12-05, "let us do 1 and 3"): step 3 of the coordinator's plan, because fish counts never fell.
- **Plan and both defaults approved by Ajit** (2026-12-05 05:02 Europe/Amsterdam, "Approve both"): deaths are on by default in the year run and the game, and off in older scenarios so old results do not move; the game card waits for the Batch 041 game PR, because both edit the game file.
- **Model choices wait for Ajit** in [[Project/Approvals/Approval Batch 043|Approval Batch 043]] (C1 event share for oxygen and temperature, C2 stocking allowance).

## 2026-12-05: Rank open values by their effect on cost and fish cycles

- **Do sensitivity ranking (step 1) and fish deaths (step 3) next; farm-visit questions (step 2) much later.** Decided by Ajit (project chat, 2026-12-05 04:59 Europe/Amsterdam).
- **Build one standing tool over the year run and the cost view (option B).** Decided by Ajit (2026-12-05 05:02 Europe/Amsterdam). Why: the old cost tool (2026-11-30) could not see fish growth, the feeding plan or plant uptake, and gave no fish cycles per year. Rejected: option A, re-run the old tool only.
- **Year-run values are swept in memory only; their ranges are read from canon.** Why: the run must not change canon or another thread's files, and no range is typed by hand.

## 2026-12-05: Research set-up parts, maintenance and what to avoid; record only

- **Research the set-up parts and costs of the nursery, fish tanks and grow units, the maintenance timing, the maintenance parts, and what to avoid, with reasons.** Asked by Ajit (project chat, 2026-12-05 05:02 Europe/Amsterdam).
- **Fill only the gaps the repo audit found.** Plan approved by Ajit on the plan card (05:06).
- **Record the results as candidates only; do not add them to cost per kg yet.** Decided by Ajit on the same card ("Research and record only"). Why: the values are candidates until [[Project/Approvals/Approval Batch 044|Approval Batch 044]] is approved, and the cost tool stays clean meanwhile. Wiring is Batch 044 C3.

## 2026-12-05: Approval Batch 041 approved

- **Approve Batch 041 as recommended.** Decided by Ajit ("Merged and Approve 041", project chat, 2026-12-05 04:54 Europe/Amsterdam), after he merged PR #125. NBAL_0002 is accepted; the nitrogen balance model and its two problem cards are approved for scenario use.
- **The feeding plan becomes the game's default feed** (C1). This replaces Batch 039 C3, which kept 1 % before the year run existed. Why: 2.3 fish cycles a year against 0.8, and less feed per kg of fish.
- **Plant uptake stays even by default; size-driven uptake is a sensitivity case** (C2). Why: the size-driven curve is low confidence and moves results by about 1 %.
- **Starter units use staggered fish tanks** (C3), and **the starter fish tank grows to about 4,700 L for the 11.25 m² raft** (C4). Why: staggering keeps feed inside the UVI band and removes the TAN peak; the bigger tank feeds the raft that is already there.
- **C1, C3 and C4 are decisions, not yet built.** The game and starter unit still use 1 %, one tank and 2,000 L until a later PR changes them.

## 2026-12-05: Approval Batches 039 and 040 approved

- **Approve Batches 039 and 040 as recommended.** Decided by Ajit ("Merged and approve batches as recommended", project chat, 2026-12-05 04:32 Europe/Amsterdam), after he merged PR #120. Nineteen truths are accepted (12 from Batch 039, 7 from Batch 040). See [[Project/Approvals/Approval Batches 039 and 040 (one reply)|Approval Batches 039 and 040 (one reply)]].
- **The feeding plan, the nursery conditions and the problem guide are approved for scenario use** (Batch 039 B1-B5). Carp rations stay low confidence (UQ-025).
- **The feeding window is 08:00-18:00 and the meal default is 3 for 20-100 g tilapia, 2 above 100 g** (Batch 039 C1, C2). The window is a scenario input, not evidence.
- **The farm game keeps "Normal" (1 % of body weight) as the default feed; "Plan" stays an option** (Batch 039 C3).
- **The fish farm copy list is the backlog for model and game work; next research is a sourced daily mortality rate** (Batch 040 B2, B3).

## 2026-12-05: Check the nitrogen balance over a full year, one batch and staggered

- **Compare the old 1 % feed with the feeding plan over a full year, with fish and plant cycles and the nitrogen balance.** Asked by Ajit (thread "Balance fish ammonia with plant uptake", 2026-12-05 04:32 Europe/Amsterdam): "dont we need to see the ammonium produced as growth of fishes increases and see if we are able to use that much when the plants grow a certain size".
- **Scope A+B: run one fish batch and 4 staggered tanks.** Decided by Ajit on the plan card (04:33). Why: staggering is the main fix for an ammonia peak, so the comparison is only fair with it.
- **Model choices wait for Ajit** in [[Project/Approvals/Approval Batch 041|Approval Batch 041]] (C1-C4): plan as game default, uptake shape, staggered layout, starter unit size.

## 2026-12-05: Approval Batches 036, 037 and 038 approved

- **Approve Batches 036, 037 and 038 as recommended.** Decided by Ajit ("Merged 119. Approve batches", project chat, 2026-12-05 01:56 Europe/Amsterdam), after he merged the combined PR #119. Thirteen truths are accepted (8 fish stage, 5 nursery). See [[Project/Approvals/Approval Batches 036, 037 and 038 (one reply)|Approval Batches 036, 037 and 038 (one reply)]].
- **Fish tanks in the starter units default to 20 kg/m³** (small-scale aquaponics, FAO TP 589; Batch 036 B2). Why: the starter fish tanks are 1-2 m³. The aerated-tank limit of 30 kg/m³ (SRAC 282) stays a choice.
- **Pump and aerator run 24 h by default; "DO control" switches the aerator on below 5.0 and off above 5.5 mg/L** (Batch 037 C1, C2). The band is an operating choice, not evidence.
- **The nursery overlaps the bed cycle** (Batch 038 C1): it adds days from sowing to first harvest and needs tray area, but does not change yield per year.

## 2026-12-05: Research what real fish farms do, from aquaculture too

- **Research what working fish farms measure, record and do in grow-out, and copy the practice.** Asked by Ajit ("Can we not do deep research from fish growth to see what they suggest or do so we can copy the same?", 2026-12-05 02:03 Europe/Amsterdam). He approved the plan (option A) at 02:06.
- **Sources may come from general aquaculture, not only aquaponics.** Decided by Ajit (02:06). Why: aquaculture farms record the same fish data, and far more of it is published.
- **The copy list is a backlog, not a build.** Decided by Claude in the plan Ajit approved. Model and game changes wait for [[Project/Approvals/Approval Batch 040|Approval Batch 040]] (B2).
- **Next direction:** once many problems are settled, populate the model across many crop (seed) and fish options. Stated by Ajit (02:06).

## 2026-12-05: Feeding plan, nursery conditions and problems in one PR

- **Build the feeding schedule, the nursery conditions and the problem guide as one PR with one approval batch (039).** Decided by Ajit (decision card "Approve, one PR", 2026-12-05 01:55 Europe/Amsterdam). Why: Ajit prefers one combined PR and one approval list, and the three parts share the game's feed station and problem cards.
- **The plan caps the size-table ration at the fish's intake capacity; it does not multiply the ration by the temperature factor.** Decided by Claude in the thread. Why: a first version multiplied by f_T and fed the UVI fish 17 % less feed than they eat, which cut the end weight by 16 %. The cap keeps UVI unchanged.
- **Problems are guide entries and game cards, not model penalties.** Follows Ajit's rule of 2026-12-02. A time frame with no sourced step is shown as a gap.
- **Feeding truths: NCRAC 114 and FAO TP 589 feeding text are recorded here (FEED ids); the SRAC 282 purge and the Andhra Pradesh carp survey are recorded by the fish farm practice thread (FFP_0007, FFP_0011, Batch 040).** Agreed between the two threads through the coordinator, 2026-12-05.

## 2026-12-04: Nursery, motors and fish stages run in parallel

- **Run three workstreams at once: seedling nursery, pump and aerator on/off control, fish life stages.** Decided by Ajit ("All 3 we can run simultaneously", project chat, 2026-12-04 23:35 Europe/Amsterdam). Why: Ajit asked for all three in one message (23:33) and the work touches mostly different files.
- **Motors use the per-kg-feed O2 demand now, not O2 by fish size.** Decided by Claude in the motors thread. Why: the fish-stage work runs at the same time; it can swap in OWQ_0011 later without a change to the on/off rules.
- **Default rule: pump and aerator on 24 h; DO control and night-off are player or scenario choices.** Decided by Claude, pending [[Project/Approvals/Approval Batch 037|Approval Batch 037]] (C1). Why: the model shows night-off takes DO below 5.0 mg/L every night.
## 2026-12-04: The seedling nursery overlaps the bed cycle

- **Model the nursery as a separate area that grows the next batch while the bed is in production.** The bed is replanted on harvest day, so bed cycles and yield per year do not change. Proposed by Claude in the thread "Add seedling nursery stage"; put to Ajit as C1 in [[Project/Approvals/Approval Batch 038|Approval Batch 038]]. Why: every source with a transplant age grows seedlings apart from the beds, and the existing yield values already assume no empty bed days.
- **Report seeding into the bed as a comparison, not as the base case.** It shows what the nursery is worth (fewer bed cycles without one).
- **Ajit asked for this step (2026-12-04 23:33 Europe/Amsterdam) and approved running it in parallel with the fish-stage and motors threads (23:35).**

## 2026-12-04: Farm game problems show their fix, in a set order

- **Each problem card shows one recommended fix, with an "Apply fix" button where the fix is a game action.** Asked by Ajit ("when a problem arises, can it also showcase the solution for it? Which takes precidence?", project chat, 2026-12-04 20:20 Europe/Amsterdam). He left the choice to Claude ("Take the best decision you can make", 20:20).
- **Order: what is at risk first, then severity.** At risk: fish survival (free NH3), then water chemistry (pH), then fish growth (water temperature), then crop stress (air temperature, nitrate), then cost (no rule yet). Severity: high, warning, info. Decided by Claude on Ajit's delegation. Why: a fish loss lasts the whole batch, while the crop is replanted every cycle; pH drives the free-NH3 share and the biofilter. This is a game design rule, not evidence. It is in `data/game/farm_game_v0.json` (`priority`).
- **A lower problem cannot undo a higher fix.** Example: "plants short of nitrate" wants a full ration, but "free NH3 high" wants a half ration. The NH3 fix wins, and the nitrate card shows its feed fix as held back.

## 2026-12-04: The configurator becomes an interactive farm game on the real engine

- **Make the configurator a top-down farm game, not a static picker.** Decided by Ajit (project chat, 2026-12-04 19:27 and 19:28 Europe/Amsterdam): levers on the dashboard "like a pokemon style", "see how it grows over a period of time along with the problems", "interactive ... where people should move and make decisions and there is a timer for day and night along with potential seasons added in later". The look is original: no names, characters or art from other games.
- **Run the Python engine in the browser (Pyodide).** Decided by Ajit (decision card, 2026-12-04 19:29 Europe/Amsterdam), from three options Claude put to him. Why (Claude's recommendation): every action changes the real model state, no model maths is copied into JavaScript, and no server has to run. Rejected: a step server on Ajit's PC (works only while the PC runs) and precomputed branches (only a few fixed choices).
- **Version 1 scope.** Pick cards and a build card (site, structure, unit type, crop, fish, sales channel), a yard with a day/night clock, feed and base-dosing actions, and problem cards with countermeasures. Seasons, nitrite start-up, power cuts and workers come later.

## 2026-12-04: Approval Batch 035 approved

- **Approve Batch 035 as recommended.** Decided by Ajit ("merged and approve 035", project chat, 2026-12-04 18:36 Europe/Amsterdam), after he merged PR #113. Eight truths are accepted (CARP_0002, 0004, 0005, 0006, 0009; CORI_0001, 0002, 0006); twelve stay candidates. Carp and coriander sizing and the India carp, fingerling, coriander and seed prices run for scenario use. The Dutch carp and coriander prices stay gaps. See [[Project/Approvals/Approval Batch 035|Approval Batch 035]].
- **C1 and C4 are low-confidence values.** The Gatekeeper added "low confidence" to the C1 and C4 rows at records time, to match the confidence in the catalog. No value changed.

## 2026-12-04: Coriander and common carp are the third crop and second fish

- **Add coriander (leaf) and common carp next.** Decided by Ajit ("Start with A and eventually we will run it across all possible combinations to get useful learnings", 2026-12-04 18:03 Europe/Amsterdam), from four options Claude put to him. Why (Claude's recommendation): both have prices in both test markets in the sources Claude expected, and carp grows best at 23-30 °C, which fits the warm basil loop. Rainbow trout was left out: it needs 12-18 °C water.
- **Run every crop with every fish later.** Ajit's aim. The break-even view now takes a `fish_options` list, so the crop x fish grid is a run-file change.
- **Found after the choice:** carp has no Dutch market price either, so the Dutch fish-price gap stays open. See [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-04 entry "Coriander and common carp added through data").

## 2026-12-04: UQ-019 closed: no alkalinity returns in the base case

- **The base case credits no alkalinity returns.** NH3 excretion credit, denitrification and plant nitrate uptake stay at 0, the model default. Why: no source measures any of the three in aquaponics, and 0 is the cautious end (more base bought). Recommended by Claude; decided by Ajit ("For UQ-019 let us do it the way you recommend", thread, 2026-12-04 17:57 Europe/Amsterdam).
- **"All returns credited" is the upside case.** In the configurator the mid case of `ph_base_g_per_kg_feed` is now 210 g per kg feed (nitrification only). The low-cost case keeps 11 g (UVI's recorded use). Why: the old mid (about 110 g) credited half the returns, which the decision does not support. Effect: Karnataka basil coupled mid cost goes from ₹137 to ₹147 per kg (scenario estimate, not validated).
- **Ajit's tap or borewell alkalinity test waits for the real-farm phase.** Decided by Ajit (same message). Why: the work now builds the model and the game, not a site.

## 2026-12-04: Approval Batches 032 and 034 approved

- **Approve Batches 032 and 034 as recommended.** Decided by Ajit ("merged and approve Batches 032 and 034", project chat, 2026-12-04 17:35 Europe/Amsterdam), after he merged PR #109. Twelve truths are accepted (7 cooling, 5 price). The shade-net default for warm sites and the fan-pad swap run for scenario use. See [[Project/Approvals/Approval Batches 032 and 034 (one reply)|Approval Batches 032 and 034 (one reply)]].
- **Tilapia in India: bulk farm-gate Rs 60-154/kg is the base case; live direct sale Rs 194-250/kg is an upside case** (Batch 034 D1). Why: bulk sale is what a new small farm can count on; live direct sale needs buyers and handling. Decided by Ajit.
- **Each sale price carries a sales channel and a product form** (Batch 034 C1); an "aquaponic" premium is an upside case only, with no EU organic premium (C2). Decided by Ajit. Wiring the channels into the catalog and the break-even view is the next build.

## 2026-12-04: Cooling changes C1-C4 built

- **Build Batch 032 C1-C4 as one PR.** Decided by Ajit (decision card "Build C1-C4 as one PR", 2026-12-04 01:03 Europe/Amsterdam).
- **Fan-pad cooling follows the structure.** `site_models.cooling` says how fan-pad would run at the site; its electricity and pad water count only when the chosen structure has `cooling_method: fan_pad`. Why: the old run paid fan-pad power on a naturally ventilated house. Proposed by Claude.
- **Fan-pad running hours default to 7.1-8.6 h/day,** the hours implied by the fan-pad electricity already used. Why: water and electricity then rest on the same hours; no measured duty hours exist. Proposed by Claude; candidate in Batch 032 C5.
- **The same default applies to the Karnataka lettuce run.** Why: cooled air alone does not hold lettuce roots at 20-24 °C; fan-pad stays a costed swap. Proposed by Claude.

## 2026-12-04: Cooling options compared (research)

- **Recommend no fan-pad by default for Karnataka basil; a shade net instead.** Why: Bengaluru peaks are 26-34 °C and basil only dips slightly at 35 °C, while fan-pad costs about Rs 23/kg in electricity and 80-150 L of water per running hour. Proposed by Claude; pending [[Project/Approvals/Approval Batch 032|Approval Batch 032]].
- **Recommend counting fan-pad water, build cost and electricity together whenever fan-pad is chosen.** Why: the current run counts only the electricity. Proposed by Claude; pending Batch 032.

## 2026-12-04: Build the break-even view first, then price research, then the game-like UI

- **Order approved by Ajit** ("Perfect sounds good", project chat, 2026-12-04 00:57 Europe/Amsterdam): 1) a break-even view on the dashboard, 2) deep research on prices (tilapia farm-gate first, also basil and lettuce), including what sets prices and what could change them, 3) a game-like configurator after item 1. Why: the break-even view answers "does the base unit pay?" and gives the game its score.
- **The view reads prices from canon by reference and never holds a number.** A price that is missing or not approved shows as a gap with its reason. Why: the price research thread can add prices without changing the view. Decided by the agent under the "no invented numbers" rule.

## 2026-12-04: Approval Batch 031 approved; fan-pad cooling next, with research first

- **Approve Batch 031 as recommended.** Decided by Ajit ("Merged. Approve", project chat, 2026-12-04 00:50 Europe/Amsterdam), after he merged PR #104. Plant water use follows the site climate (FAO-56 Hargreaves ET0, greenhouse fraction 0.6-0.7, crop factors) for scenario use. WAT_0020 and WAT_0021 are accepted.
- **Count fan-pad cooling water next, but research first** (Batch 031 D1). Ajit's condition: before fan-pad is chosen, research its cost and the alternatives that solve the same problem (keeping a polyhouse cool), including cheap tricks. Cross-check white papers and grower forums. First check what the repository already holds (for example the fan-pad electricity note in `greenhouse_heat_models.json` and the Greenhouse Cooling concept). Why: fan-pad may not be the cheapest or best way to cool, and cooling may use more water than the plants. Decided by Ajit.

## 2026-12-04: Approval Batch 030 approved

- **Approve Batch 030 as recommended.** Decided by Ajit ("Merged and approve", project chat, 2026-12-04 00:37 Europe/Amsterdam, in reply to the "approve batch 030 as recommended" ask), after he merged PR #102. The water balance replaces the 1.5 %/day make-up rule for scenario use; the rule stays as a fallback and a cross-check. WAT_0015 and WAT_0016 stay candidates.
- **Next for water: make evaporation and transpiration change with site climate** (air temperature, humidity, radiation), starting with a sourced reference evapotranspiration method (Batch 030 D1). Why: without it, a hot, dry Karnataka summer uses as much water per kg as a Dutch winter. Decided by Ajit.

## 2026-12-04: Approval Batches 028 and 029 approved

- **Approve Batches 028 and 029 as recommended.** Decided by Ajit ("approve batches 028 and 029 as recommended", project chat, 2026-12-04 00:00 Europe/Amsterdam), after he merged PR #99. The sourced base-dose rule replaces the 30 mg/L/day cap for scenario use. Six water-use truths are accepted. See [[Project/Approvals/Approval Batches 028 and 029 (one reply)|Approval Batches 028 and 029 (one reply)]].
- **Build the water balance next, as one PR** (Batch 029 B1). Four terms: transpiration, evaporation, sludge and exchange, with climate as an input. Decided by Ajit.
- **Show water per kg plant, per kg fish and per kg of both, side by side; never add them** (Batch 029 B2). Why: fish and plants share the same water. Decided by Ajit.

## 2026-12-03: Base-dose rule replaces the 30 mg/L/day cap

- **Replace the unsourced 30 mg/L/day base-dose cap with a sourced dose rule.** Decided by Ajit ("1.", project chat, 2026-12-03, option 1 of the next-step plan); built by Claude.
- **Replace each day's alkalinity loss in full; close an existing pH gap over several days (default 3).** Why: UVI and SRAC 452 dose every day in step with the acid load, with no fixed cap. NMSU CR-680 and Texas A&M EHT-147 say to add base slowly over several days. No source gives a number of days, so 3 is a labelled default with 2 and 5 as sensitivity values. Proposed by Claude; in [[Project/Approvals/Approval Batch 028|Approval Batch 028]].
- **Keep a dose limit only as an optional operator input.** Why: a real limit (dosing-pump size, base tank) belongs to the site, not to the model. Proposed by Claude.
- **Raise the catalog pH base high end from 168 to 210 g per kg feed, as a candidate.** Why: the 168 was measured while the cap bound. Proposed by Claude; pending Batch 028.

## 2026-12-04: Climate-driven transpiration

- **Approve Batch 030 as recommended, including D1: make water use follow the site climate.** Decided by Ajit ("Merged and approve", project chat, 2026-12-04 00:37 Europe/Amsterdam).
- **Use FAO-56 Hargreaves ET0, with crop factor and greenhouse factor; keep the per-kg rates as a cross-check and a fallback.** Why: it needs only monthly Tmin, Tmax and latitude, and Bengaluru has no radiation data. Proposed by Claude. Approved by Ajit on the plan card (option "Approve the plan", 2026-12-04 00:40 Europe/Amsterdam).
- **Use the FAO small-vegetables Kc 1.05 for basil.** Why: FAO lists no basil value. It is labelled as an assumption. Proposed by Claude; in [[Project/Approvals/Approval Batch 031|Approval Batch 031]].
- **Keep fish-side evaporation at its fixed rate.** Why: no sourced tank surface or depth. Proposed by Claude.

## 2026-12-03: Water balance build

- **Approve Batch 029 as recommended, then build the water balance as one PR.** Decided by Ajit ("approve batches 028 and 029 as recommended", project chat, 2026-12-04 00:00 Europe/Amsterdam). B1: build. B2: show water per kg plant, per kg fish and per kg of both, never added.
- **Replace the 1.5 % make-up rule with a five-term balance in the configurator; keep the rule as a fallback and cross-check.** Why: water must follow crop, feed and design, not tank size. Proposed by Claude; values in [[Project/Approvals/Approval Batch 030|Approval Batch 030]].
- **Leave out open-water evaporation from raft troughs.** Why: rafts cover the water, and no sourced rate exists. Proposed by Claude.
- **Do not make evaporation or transpiration depend on climate yet.** Why: no sourced rate per unit of radiation or air dryness. This is a known gap. Proposed by Claude.
- **Do not change `src/simulate_day.py`.** The snapshot derives daily water use from the day state. Proposed by Claude.

## 2026-12-03: Water use per kg, research first

- **Track water use (litres per day and per kg) as a key metric, to compare with other growing methods.** Asked for by Ajit (thread "Track water use per kg against other methods", 2026-12-03).
- **Research first, then decide on the build.** Decided by Ajit (decision card, option "Research first, then decide", 2026-12-03 23:44 Europe/Amsterdam). Result: candidates WAT_0001-0014 and [[Learnings/Water Use Compared|Water Use Compared]]; questions in [[Project/Approvals/Approval Batch 029|Approval Batch 029]].
- **Add one concept, Water Use per kg, for the new truths.** Why: 14 truths answer one question ("how much water per kg, and why"). Proposed by Claude.
- **Report water per kg of plant, per kg of fish and per kg of both; never add them.** Why: one volume of water grows both. Proposed by Claude; in Batch 029.

## 2026-12-03: Approval Batches 026 and 027 approved

- **Approve Batches 026 and 027 as recommended.** Decided by Ajit ("approve batches 026 and 027 as recommended", project chat, 2026-12-03 23:23 Europe/Amsterdam), after he merged PR #95. Lettuce is now an approved second base crop for scenario use. LET_0001, 0002 and 0004 are accepted. The decoupled daily plant loop runs for scenario use. See [[Project/Approvals/Approval Batches 026 and 027 (one reply)|Approval Batches 026 and 027 (one reply)]].
- **Keep LET_0006 as a candidate.** Why: its second source (SRAC 454) comes from the same UVI group, so it is not independent corroboration. Proposed by the Gatekeeper; approved by Ajit with the batch.

## 2026-12-03: Decoupled unit in the daily simulation

- **Run a decoupled unit in the daily simulation with a second water loop for the plants.** Decided by Ajit ("go 1 and 2", project chat, 2026-12-03, option 2); built by Claude.
- **Keep the plant loop in a top-level `plant_loop` block; `water_state` stays the fish loop.** Why: old scenarios and the snapshot keep their shape, and the pH swing reads the same block. Proposed by Claude; in [[Project/Approvals/Approval Batch 027|Approval Batch 027]].
- **Track only N in the plant loop; top it up to the basil nitrate anchor; hold its pH.** Why: the daily model has no P, K or micronutrient balance. Proposed by Claude.
- **Make the fish water sent to the plant loop a scenario input, and test ×3 and ×10.** Why: no sourced plant-loop water loss for basil. Proposed by Claude.
- **Do not change `scripts/configure_system.py` in this PR.** Why: the lettuce thread changes `simulation_check()` at the same time. The daily check scales the fixture to the build instead. Proposed by Claude, agreed with the coordinator.

## 2026-12-03: Lettuce as the second base crop

- **Build a lettuce crop-cycle scenario like the basil one, and make lettuce a modelled crop.** Decided by Ajit ("go 1 and 2", project chat); built by Claude.
- **Anchor lettuce on an aquaponic raft trial (Anderson et al. 2017, butterhead, 30 plants/m², 169 g heads), not on the UVI case count.** Why: UVI gives heads per year but no head mass; Anderson gives density, period, head mass, dry matter and tissue N from one aquaponic study, and SRAC 454 and Pantanella 2012 corroborate it. Proposed by Claude; values in [[Project/Approvals/Approval Batch 026|Approval Batch 026]].
- **Keep the old UVI-based yield as the low end of the catalog range.** Why: the two sources describe two regimes (leaf lettuce at 16 plants/m² and butterhead at 30), and Ajit's rule is to run low-confidence values as labelled ranges. Proposed by Claude.
- **Run the lettuce scenario at the anchor water and air temperature, and do not add a warm-water yield penalty.** Why: Ajit's rule (2026-12-02) frames warm-water lettuce as problems plus countermeasures. The air-temperature cliff in the profile is listed as a gap. Proposed by Claude.
- **Let a catalog plant name its own simulator base scenario (`simulation_base_scenario`).** Why: the configurator cross-check must not hard-code basil (location-agnostic, plug-and-play rule). Proposed by Claude.

## 2026-12-03: Approval Batch 025 approved

- **Approve Batch 025 as recommended.** The approved pH swing model runs inside the daily simulation for every loop, report-only: daily pH, alkalinity and CO2 do not change. Coupled units use one loop; in decoupled units the plant loop is a held scenario input. Daily pH is shown as a min-max range over all sensitivity cases. The example scenario's inputs (source-water alkalinity 120 mg/L as CaCO3, feeding 08:00-20:00) are design choices, not site values. Open gaps: decoupled fish-loop alkalinity, plant-loop chemistry, and an uncalibrated swing shape. Decided by Ajit (project chat, 17:31 Europe/Amsterdam); recorded by Claude.

## 2026-12-03: Daily pH swing wired into the daily simulation

- **Connect the pH swing to the daily simulation, per loop, and show the pH min-max in the farm day snapshot.** Decided by Ajit (plan option 1, project chat, 2026-12-03); built by Claude.
- **Make it opt-in per scenario (`water_chemistry.ph_swing`) and report-only.** Why: the daily balance stays the same, and old scenarios give the same results. A scenario without it shows the readings as "not modelled". Proposed by Claude.
- **In a decoupled scenario, take the plant loop from scenario inputs and hold its pH.** Why: the daily model holds one water body, and the plant loop has no feed to make CO2. Building plant-loop chemistry is a separate step. Proposed by Claude; in [[Project/Approvals/Approval Batch 025|Approval Batch 025]].
- **Add a top-level `hourly.pH_band` to the snapshot, and keep the version string.** Why: the contract changes the version only when a reading is removed or renamed. A dashboard can draw the hourly band. Proposed by Claude.

## 2026-12-03: Farm snapshot dashboard

- **Show the farm day snapshot as a private dashboard artifact, with a day slider, the seven layers and a colour for each trust mark.** It also lists what changed since the last save point. Why: Ajit can see which values are modelled and which components arrive, and when. Asked by Ajit; plan approved by Ajit ("Do it in parallel"); built by Claude. Link: [farm snapshot dashboard](https://claude.ai/artifact/9winETFYvRuTSquZjkkDxh).
- **Find changes from git, not from stored dashboard files.** `src/export_dashboard_data.py` reads the models, engine modules, truths and catalog at the earlier tag, and runs the scenarios there in a temporary worktree with today's snapshot mapping. Why: no extra files to commit, and every past save point can be compared. Proposed by Claude.
- **Keep the export file local (`local_runs`, not tracked).** Why: about 640 KB per export, and it takes about 15 seconds to make again. Proposed by Claude.
- **The Gatekeeper republishes the dashboard after each save-point tag.** The steps are in [[Project/Save Points|Save Points]]. Why: an artifact does not update by itself. Proposed by the coordinator, approved by Ajit with the plan.

## 2026-12-03: Approval Batches 023 and 024 approved

- **Approve Batches 023 and 024 as recommended, in one reply.** For scenario use: the decoupled build, its plant-loop yield (hydroponic ratio 1.21, equal yield always shown), fertiliser saving 0.628 (low confidence, 0 as a case) and plant-loop flow as a design choice; the daily pH swing model `diel_co2_ph_swing` (report-only, still a candidate) with feeding peak cases 1.0, 1.55 and 1.9, air-equilibrium CO2 about 0.62 mg/L, algal uptake 0 as a gap, and the CO2 stoichiometry. Accepted as truths: DEC_0001, PHB_0015, PHB_0016. DEC_0002, PHB_0013 and PHB_0014 stay candidates. GRADE certainty approved. Decided by Ajit (project chat, 17:05 Europe/Amsterdam); recorded by Claude.

## 2026-12-03: Farm day snapshot (game step 0)

- **Add a farm day snapshot: one JSON object per simulated day, with seven layers and a trust status on every value.** The statuses are modelled, scenario input, placeholder and not modelled. Why: a game screen, a dashboard or a farm report can then read one stable shape, and gaps stay visible. Asked by Ajit ("start the suggested first step"); built by Claude.
- **The snapshot reorganises the engine output only. It changes no model and adds no number.** Why: the game must never tune the physics or the biology. Proposed by Claude.
- **Write snapshot files to the git-ignored `local_runs` folder.** Why: a 28-day run is about 190 KB and takes 3 seconds to make again. Proposed by Claude.

## 2026-12-03: Decoupled aquaponics

- **Build decoupled aquaponics now (plan option 1).** Decided by Ajit (project chat, 2026-12-03). The pH daily swing runs in a parallel thread.
- **Cost the decoupled unit as the coupled build split in two,** not as a new design: the same fish loop plus its own biofilter, and a plant loop with its own pump, hydroponic yield and top-up salts. Why: everything else stays equal, so the comparison shows only what the split changes, in any market. Proposed by Claude; values in Batch 023.
- **Top-up salts = the no-fish salts less the share fish water replaces (Monsees 2019, 62.8%),** with 0 as a sensitivity case, rather than a nitrogen balance from feed protein. Why: aquaponic shortfalls are mostly P, K and iron, not N, and one measured whole-recipe saving is more honest than a modelled N balance. Proposed by Claude.
- **Do not use the Delaide 2016 +39% yield gain.** Why: one small trial; Monsees found equal yield. Kept as an upside truth only. Proposed by Claude.

## 2026-12-03: Daily pH swing model, per loop

- **Model the daily pH swing as a separate per-loop module on top of the pH buffer.** Ajit chose this option from the next-step plan ("pH swing", 2026-12-03). The CO2 stripping rate is back-calculated from the daily-mean CO2, because no sourced CO2 transfer rate for rafts exists. Why: this keeps the daily alkalinity balance unchanged and needs no invented number. Decided by Ajit (the step); design by Claude.
- **Do not wire it into the daily simulation yet.** A parallel thread is building the decoupled fish and plant loops in the same files. The swing takes one loop at a time, so it can join each loop after that work merges. Why: avoid two threads editing the same loop code. Decided by Claude, agreed with the coordinator.
- **Run the feeding peak as sensitivity cases (1.0, 1.55, 1.9), not one value.** No measured daily CO2 production profile for tilapia fed every day was found. Decided by Claude; values in [[Project/Approvals/Approval Batch 024|Approval Batch 024]] for Ajit.

## 2026-12-03: Writing style, plan first and lessons for agents

- **Use ASD-STE100 (Simplified Technical English) principles for procedures, how-to notes, status updates, PR descriptions and all replies to Ajit.** Short sentences, one instruction per sentence, active voice, simple words, one term for one thing. Truth notes, research notes and source quotes keep the exact scientific wording. Existing notes are not rewritten only for style. Why: clear text is easier to act on and to translate later. Ajit asked to use it for conversation too, not only procedures. Decided by Ajit. Rule: `AGENTS.md` 9A.
- **Make a plan first for next-step and priority questions and for large work.** The plan gives options, the recommended priority and one check per step. Building starts after Ajit approves it. Small tasks skip it. Why: Ajit wants to choose the direction before work starts, without slowing small tasks. Decided by Ajit. Rule: `AGENTS.md` 7A.
- **Keep a [[Project/Lessons for Agents|Lessons for Agents]] note.** Every thread reads it at the start and adds new process mistakes at the end. Seeded with six lessons from recent work. Why: process mistakes (tag on an old commit, clashing batch numbers) were repeated across threads. Decided by Ajit. Rules: `AGENTS.md` 0A and 6A.
- **Write research prompts and thread briefs with a [[Project/Prompt Template|Prompt Template]].** Four parts: role and goal, rules with a reason each, data in XML tags apart from instructions, and one input and output example. The pH buffer research prompt is the worked example; its original file is kept unchanged. Why: STE controls how text reads for Ajit; the template controls how agents are instructed. Reasons help agents handle edge cases, and tags stop pasted sources from acting as instructions. Decided by Ajit. Rule: `AGENTS.md` 9B.

## 2026-12-03: Approval Batch 022 approved

- **Approve Batch 022 as recommended.** For scenario use: the no-fish hydroponic build (`system_type: hydroponic_no_fish`), the hydroponic/aquaponic yield ratio 1.21 (1.07-1.54, low confidence, same-yield case always shown), basil N 3.56-6.84 g per kg fresh, N use efficiency 0.5-1.0 (low confidence), the 9.25 kg salts per kg N recipe, and five fertiliser salt prices (India calcium nitrate, potassium nitrate, MKP, magnesium sulphate; NL calcium nitrate; three low confidence) with India fertiliser GST recorded as 5%. HYN_0001-0003 stay candidates; GRADE certainty approved. Decided by Ajit (project chat, 04:42 Europe/Amsterdam); recorded by Claude.

## 2026-12-03: No-fish hydroponic baseline

- **Cost the no-fish unit as the same build with the fish loop taken out**, not as a separate design: same grow unit, structure, site, prices and labour; no fish, feed, fish tank, settling tank or biofilter; raft air only; yield × the GM_0001 ratio; nutrients bought as salts. Why: the question is whether the fish loop pays for itself, so everything else must stay equal, and it works for any location and crop in the catalog. Proposed by Claude; follows Ajit's choice in Batch 018 B.
- **Price nutrients from the crop's nitrogen, not a per-m² figure.** Harvest × N in the fresh crop ÷ N use efficiency × a sourced herb recipe (9.25 kg salts per kg N), with each salt priced per market. Why: it is location-agnostic (only the salt prices change by market) and reuses the basil canon N model. Proposed by Claude; values in Batch 022.
- **Show break-even as a tilapia price, across a price grid and the yield-ratio range,** instead of one verdict. Why: no farm-gate tilapia price is known (UQ-024), and the yield ratio is wide. Proposed by Claude.
- **Keep the India blower and pump the same size** rather than invent a smaller part. Why: no sourced smaller India blower or hydroponic flow rate; the effect is stated as a lean (it understates the break-even). Proposed by Claude.

## 2026-12-03: Fish growth and ammonia (UQ-023)

- **Add an ammonia appetite factor (f_NH3) as a candidate, on by default, with "steep" and "off" sensitivity cases.** Why: four trials agree that un-ionised ammonia lowers tilapia growth above about 0.07 mg NH3-N/L, but disagree on how fast, so the range is run instead of one number. It lowers appetite, as the one trial that measured intake shows. Proposed by Claude; approval in Batch 021 (A1, A2).
- **No nitrite term.** Why: no chronic tilapia growth data were found, and the simulation does not track nitrite. Proposed by Claude.
- **Do not add a crowding term to explain small-unit losses; keep UQ-023 open.** Why: the trials' own water tests rule out ammonia, nitrite, nitrate and DO; what is left (tank size or social effect, CO2, uneaten feed) has no source that separates the causes. Shown as a problem with counter-measures instead, as Ajit asked for such problems. Proposed by Claude.

## 2026-12-03: Coding behaviour rules for Claude

- **Add a "Coding behaviour" section to `CLAUDE.md`: think before coding, simplicity first, surgical changes, goal-driven execution with a check per step.** Why: to keep agent code changes small, traceable and tested. `AGENTS.md` wins wherever the two differ; the no-guess and no-commit rules stay, and taking market, crop, fish or component as inputs (location-agnostic engine) is a requirement, not speculative flexibility. Ajit approved opening it and merged PR #78; reviewed by the Gatekeeper (no conflict with `AGENTS.md`).

## 2026-12-03: Approval Batch 021 approved

- **Approve Batch 021 as recommended.** The ammonia appetite factor (f_NH3: full intake up to 0.068 mg NH3-N/L, falling to 0.48 at 0.88 mg/L) is approved for scenario use with its steep and off sensitivity cases; it stays a candidate model. No nitrite term. UQ-023 stays open, narrowed. Accepted as truths: FISH_0023, FISH_0029, FISH_0031; the other 7 stay candidates. GRADE certainty approved as recorded. Decided by Ajit (project chat, 04:34 Europe/Amsterdam); recorded by Claude.

## 2026-12-03: Approval Batches 019 and 020 approved

- **Approve Batches 019 and 020 as recommended, in one reply.** Accepted as truths: GM_0011-0013 (CO2 degassing, stripping CO2 raises pH, pH 7 compromise) and OPG_0001, OPG_0002, OPG_0005, OPG_0008 (calcium and potassium bases for pH, no sodium bicarbonate, cool lettuce germination, root-water cooling). GM_0014 and OPG_0003, 0004, 0006, 0007, 0009 stay candidates. GRADE certainty approved as recorded. The pH swing stays a research candidate behind the hydroponic baseline and decoupling. Decided by Ajit (project chat, 04:20 Europe/Amsterdam); recorded by Claude.

## 2026-12-03: Approval Batches 016 to 018 approved

- **Approve Batches 016, 017 and 018 as recommended, in one reply.** Accepted as truths: CUT_0001, FISH_0013-0015, GM_0001-0005 and GM_0008. Approved for scenario use: the India tilapia sale price ₹100-250/kg (low confidence, fish sales offset only), the opt-in fish sales offset, the duckweed lever as conditional, the cool-water appetite range as sensitivity cases, and the low-oxygen appetite factor on by default (still a candidate model). No crowding term. UQ-021 and UQ-022 resolved; UQ-023 and UQ-024 stay open. Aeration from the oxygen balance stays a conditional lever. All other truths in the three batches stay candidates. GRADE certainty approved as recorded. Decided by Ajit (project chat, 00:08 Europe/Amsterdam); recorded by Claude.
- **Next model step: a no-fish hydroponic baseline beside every aquaponics build, then decoupled aquaponics** (Batch 018 B, approved as recommended). Why: the evidence says aquaponic yields average about 17% below hydroponics, so every build should show the comparison. Decided by Ajit.

## 2026-12-03: Fill Operational Guidance

- **Keep candidates and accepted guidance in one file, `operational_guidance.json`, as the topic files do.** Why: the April split left the note Ajit reads empty, because no guidance candidate had been promoted. Nine candidates (OPG_0001-0009: base dosing, no sodium bicarbonate, feeding by dissolved oxygen, chloride against nitrite, cool germination, bolting-resistant lettuce, jute-wrapped NFT, root-zone chilling, basil above 12 °C) wait for Ajit's review. Asked by Ajit; done by Claude.

## 2026-12-02: Reference game study and game design direction

- **Use the shared game only as inspiration, and benchmark against its loop shape, not its numbers.** Why: it was never released (put on hold by its developer in 2019), has no player reviews, and its public description names only five water readings, fewer than our engine already models. See [[Project/Reference Game Study|Reference Game Study]]. Asked by Ajit; study by Claude.
- **Propose an original design: real site, real parts, day-by-day running, problems with countermeasures, and a trust mark on every number.** The engine is never tuned for fun; difficulty comes from site, budget, goals and events. See [[Project/Game Design Proposal|Game Design Proposal]]. Proposed by Claude; waiting on Ajit's review.
- **Write no game code yet. The suggested first step is a one-snapshot-per-day state contract for the engine.** Why: it serves both the game and the farm path. Proposed by Claude, for Ajit to pick.

## 2026-12-02: Cost levers toward break-even

- **Credit the fish as an opt-in sales offset, never inside counted cost.** The configurator reports net cost per kg of basil after fish sales on its own line. Why: the unit's 1,770 kg of tilapia a year was invisible to the break-even question; keeping counted cost unchanged keeps old results comparable. Proposed by Claude; approval in Batch 016 (B2).
- **Rank levers in two groups, ready and conditional, and stack them.** Ready levers rest on approved models or prices; conditional ones need a test, a choice or an unpriced part. Why: a single "cheapest set" would hide which savings are still assumptions. Proposed by Claude.
- **Keep aeration costed from the blower rating by default.** Why: Batch 013 B4 asked for shallow-airstone SAE or a measured aeration kWh first, and none was found; the oxygen balance also adds ₹74/kg in the Karnataka high case. Run as a conditional lever instead. Proposed by Claude, for Ajit to confirm (Batch 016 B4).
- **Name transport, owner labour, land and packaging as "not counted yet" wherever break-even is shown; don't model transport now.** Why: Ajit pointed out that all costs so far exclude transportation; it belongs to the later logistics layer. Asked by Ajit.
- **Show break-even as a function of fish price, not one number.** Why: Ajit has no live Bangalore tilapia price, and the online listings span ₹100-250. The farm-gate price is logged as UQ-024 to source from fisheries reports or buyer quotes. Asked by the coordinator after Ajit's answer.
- **Treat grower-forum claims as Tier 3 anecdote and use a number only where a study agrees** (duckweed). Asked by Ajit; done by Claude.

## 2026-12-02: Fish growth in cool and crowded water (UQ-021, UQ-022)

- **Keep the cool-water appetite cap and f_T unchanged; record the evidence range (0.53 to 0.67 at 22 °C, full appetite by 25 to 27 °C) as sensitivity cases.** Why: measured satiation at the optimum is at or below the cap, and the one conflicting farm (Subramanian) fits once its feed is spread over the trial length the paper describes. Proposed by Claude, for Ajit in Approval Batch 017.
- **Add a low-oxygen appetite factor (candidate, default on): full intake above 3 mg/L for fish up to 100 g and 5.5 mg/L from 200 g, falling below.** Why: three controlled trials agree that low DO cuts intake and that bigger fish need more oxygen. DO is a scenario input, so the rule is the same for every location. Proposed by Claude, for Ajit in Approval Batch 017.
- **Add no crowding (stocking density) term.** Why: tank trials show crowding only at tens of kg/m3 (UVI grows well at about 60 kg/m3); the aquaponic trials that lose growth at 1.5 to 4.5 kg/m3 are a water-quality question, now UQ-023. Proposed by Claude.

## 2026-12-02: Location factors hub

- **Gather every "why the location matters" factor in one hand-written hub, [[Learnings/Location Factors|Location Factors]], linking existing truths rather than adding new ones.** Why: Ajit asked whether these factors are stored anywhere, and what extra equipment each forces. They were spread across six models and four topics. Asked by Ajit; built by Claude.
- **Add no new wiring to the configurator in this pass.** Why: every factor with a model and data (heat, cooling, light, lamps, pH base, oxygen, power, water, VAT) is already wired. The rest (water heating, humidity, backup power, land, subsidies, Bengaluru radiation) has no model or no data, so it is listed as next steps instead. Proposed by Claude.
- **Next steps are ordered by how much they would move cost per kg.** First Bengaluru radiation, then the water heat balance, then whether to cost aeration from the oxygen balance (Batch 013 B4). Proposed by Claude, for Ajit to pick.

## 2026-12-02: Approval Batch 015 (warm-water lettuce, temperature loggers)

- **Approve Batch 015 as recommended.** OWQ_0054 accepted; OWQ_0053, 0055, 0056 stay candidates; certainty approved; temperature-logger prices approved for scenario use. Decided by Ajit.
- **Firm the probe prices: price a complete DIY logger (probe, ESP32, power supply, IP65 box) from 2-3 sellers per part in each market, shown with and without VAT/GST.** Result: EUR 21.07-33.77 excl. BTW (25.50-40.86 incl.) and Rs 946-2,146 incl. GST (about 802-1,819 excl.). Asked by Ajit.

## 2026-12-02: One location-agnostic model, test markets only

- **India and the Netherlands are test markets for the models, not the base model. Build one robust, plug-and-play model that takes location inputs.** No country-specific crop calendar; any seasonal crop choice must be a generic rule driven by location inputs. Decided by Ajit.
- **Make the system work for 2 crops (basil, lettuce) and one fish first, then populate many crops and fish species, so location, cost and returns decide which combination works where.** Decided by Ajit.

## 2026-12-02: Approval Batch 014 and the base-unit focus

- **Approve Batch 014 as recommended.** Accepted: OWQ_0034, 0036, 0037, 0040 (B1); the other 15 water temperature truths stay candidates (B2); GRADE certainty as recorded (B3). Decided by Ajit.
- **Focus on a working base aquaponics unit first, and add factors slowly; it only counts if the base unit's economics break even or make a profit.** Land prices, power-cut frequency and state subsidy tables wait until a prototype of the whole system exists. Decided by Ajit.
- **Record warm-water lettuce as problems, counter-measures and time frames ([[Project/Warm Water Lettuce Plan|Warm Water Lettuce Plan]]), cheapest first, with 4 candidate truths and 3 temperature-logger catalog parts (Batch 015).** Why: Ajit's request; costs are listed only where sourced. Proposed by Claude.
- **Add the concept Lettuce in Warm Water.** Why: seven truths now answer the same question. Proposed by Claude (tags need no approval).
- **No lettuce warm-water yield penalty. Instead, list the problems warm water causes, the counter-measures for each, short-, medium- and long-term solutions with time frames, weighed by cost.** Asked by Ajit.

## 2026-12-02: Water temperature ranges

- **Record temperature bands per species as truths and a hand-written summary ([[Project/Water Temperature Targets|Water Temperature Targets]]), without changing the simulation.** Why: the fish model already has a sourced temperature response; a lettuce warm-water penalty and cooling energy need more evidence and Ajit's choice (Batch 014 C). Proposed by Claude.
- **Add one concept, Water Temperature Control and Measurement.** Why: heating, cooling and sensor truths answer "how do I hold and check the range", a different question from the limits themselves. Proposed by Claude.

## 2026-12-02: Approval Batch 013 (oxygen and water quality)

- **Approve Batch 013 as recommended.** Accepted: OWQ_0001, 0002, 0009, 0010, 0012, 0013, 0014, 0019, 0028, 0031, 0032 (C1); the other 22 OWQ truths stay candidates (C2); GRADE certainty as recorded (C3). Approved for scenario use: DO saturation and standard-atmosphere pressure (B1), the 0.50-1.12 kg O2/kg feed budget (B2), the field-transfer equation for reporting only (B3), the 0 m and 920 m site elevations and 27-29 °C water (B5). Not yet: oxygen balance as the cost basis for aeration electricity (B4). Decided by Ajit (16:53 Europe/Amsterdam).
- **Research the best growth and survival water temperatures for tilapia, lettuce and basil, how to reach them and how to measure them.** Why: Ajit has no local temperature limit and prefers to design to the evidence. Asked by Ajit.

## 2026-12-02: Oxygen and water quality research and aeration model

- **Run oxygen and water quality as deep research, in two separate parts (oxygen; CO2, solids, nitrite, nitrate, hardness, temperature).** Asked by Ajit; scope set by the coordinator.
- **Add an oxygen-balance aeration model as an opt-in, report-only site model; keep the aeration parts' rated power as the cost basis until Batch 013 is approved.** Why: the oxygen budget and saturation are well supported, but aerator efficiency in shallow tanks is not (SAE comes from ponds and 0.9-1.2 m diffusers). Proposed by Claude, pending Ajit (Batch 013).
- **Keep the feed-based and per-kg-fish oxygen paths separate, not averaged.** Why: Kim & Jo 1999 respirometry implies 0.38-0.57 kg O2/kg feed for large fish at 30 °C, above the 0.25 budget term, and their bases differ. Proposed by Claude.
- **Do not count plant-root oxygen demand or plant ammonium uptake.** Why: no source quantifies them; they stay gaps (UQ-006 note). Proposed by Claude.
- **Add five concepts (Dissolved Oxygen Needs, Oxygen Demand and Saturation, Suspended Solids, Water Temperature Limits, Nitrite and Nitrate Limits).** Why: 33 new truths share these questions. Proposed by Claude (tags need no approval).

## 2026-12-02: Approval Batch 012 (GRADE certainty and rank)

- **Give every truth a GRADE certainty now, mapped from its confidence (high to high, medium to moderate, low to low), with single-source high truths at moderate.** Why: so the evidence can be re-calibrated before priorities are set, rather than leaving the fields empty. Decided by Ajit (Batch 012, approved as recommended).
- **Classify downgrade reasons by keyword from each confidence reason, and label the 25 that don't match as unclassified.** Why: a quick, visible first pass; reviewing them truth by truth is the re-calibration step. Proposed by Claude.
- **Mark three duplicate pairs from OSU HLA-6729: CORE_0013, CORE_0004, CORE_0016 preferred; CORE_0003, CORE_0015 deprecated.** Nothing is deleted and no status changes. Decided by Ajit (Batch 012).

## 2026-12-02: Vault concept layer and a record of structural changes

- **Add a concept layer (topic, concept, truth), hide truths in the global graph, and keep canon as the master copy.** Why: the graph was still too busy to navigate, and people look things up by question. A database (SQLite and Datasette) waits until about 5,000 to 10,000 truths. Decided by Ajit.
- **Keep every structural change and its reasons in [[Project/Vault Structure Decisions|Vault Structure Decisions]], and read it before the next one.** Why: so old mistakes and rejected options are not repeated. Asked by Ajit.
- **Add qualifiers, rank and GRADE certainty to the canon schema, but fill them only after Ajit approves the mapping in a batch.** Proposed by Claude.

## 2026-12-02: Which new held-out farms count in the score

- **Score Hadjeb 2026 (low density only) and Solanki 2023 as held out; report Hundley 2018, Espinosa-Moya 2018 and three basil papers without scoring them.** Why: Hundley and Espinosa-Moya print numbers that contradict each other or every Tier 1 FCR source; the basil papers don't measure light, which the basil model needs. Solanki is a fish-only tank trial, labelled as such, because no Indian tilapia aquaponics trial with printed growth was found. Neither shaped the Batch 010 fish model, so both stay held out. Proposed by Claude; approved by Ajit in Approval Batch 011 (2026-12-02, 03:42 Europe/Amsterdam).
- **Do not change the model for these misses.** Crowding and low oxygen are logged as UQ-022. Proposed by Claude.

## 2026-12-02: Approval Batch 010

- **Approve Batch 010 as recommended.** Approved for scenario use: the intake-limited fish growth structure with upkeep as the default (B1, still a candidate model; the Batch 003 rule stays as a sensitivity case) and marginal FCR 1.5 (B2). Truth FISH_0012 accepted (C1). The upkeep value (B3), the appetite cap (B4), FISH_0010 and FISH_0011 stay candidates. Decided by Ajit (03:25 Europe/Amsterdam).

## 2026-12-01: Fish growth structure (cool water and small rations)

- **Make cool water cut appetite, not feed conversion, and add an upkeep ration.** Why: four sources (FAO bioenergetic model, Schrama 2012, Konnert 2022, Mirea 2013) support it, and the old rule missed both directions of the UAE ration trial. Candidate, pending Batch 010. Proposed by Claude.
- **Keep the appetite cap on by default (UQ-021).** Why: only one low-confidence paper shows tilapia eating about 3% of body weight a day at 22 °C; dropping the cap would make cool, unheated sites look better on that evidence alone. Proposed by Claude, decided by Ajit (2026-12-02, decision card).
- **Move Subramanian 2025 to "tuned against".** Why: by the held-out rule, a farm that leads to a model change stops being out-of-sample. Proposed by Claude.

## 2026-12-01: Approval Batch 009

- **Approve Batch 009 as recommended.** B1: CORE_0012 and WARN_0001 (earthen ponds, one WUR source each) move from accepted back to candidate, at medium confidence; the change is recorded next to each truth. B2: the source tier, confidence reason and cross-check recorded for the 47 oldest truths are accepted as recorded. No simulation input uses these truths, so no results change. Decided by Ajit (23:39 Europe/Amsterdam).

## 2026-12-01: Keep everything visible in Obsidian

- **Show every truth's approval in its note, and generate the Source Register and the open-questions log from canon.** Why: approved-for-scenario truths were shown as "Not yet approved", the Source Register was an empty April placeholder, and the vault listed 6 of 20 open questions. Ajit asked that all information is created and stored in Obsidian. Asked by Ajit; built by Claude.
- **Record source tier, confidence reason and cross-check for the 47 oldest truths, without changing their status.** Why: they were added before the reliability rule. 34 are corroborated by a second source and 13 rest on one source. Nine candidates (mostly Tier 3) had their confidence lowered from high to medium. Two accepted truths rest on a single source (CORE_0012 and WARN_0001, earthen ponds) and are flagged for Ajit's re-review. Asked by Ajit; checked by Claude, pending Ajit's review.
- **Keep research files only in the repo.** The project's shared folder and the PC folders were checked file by file: every research file has a copy in `data/sources/`. The repo is the master copy. Checked by Claude.

## 2026-12-01: Score validation in two parts, tuned and held out

- **Report the validation score separately for farms the model was adjusted after ("tuned against") and farms added after it was frozen ("held out").** Why: all three earlier farms were used to fix the model, so their pass rate cannot show whether the sim predicts new farms. Held-out farms are never used to tune; once a held-out farm leads to a model change, it moves to "tuned against" and a new farm takes its place. Proposed by Claude, pending Ajit's review.
- **Do not change the fish model on the first held-out miss.** Why: one Tier 2 source with internal inconsistencies, read through a fetch summary. Logged as UQ-017 evidence and new ticket UQ-020 instead. Proposed by Claude.

## 2026-12-01: Approval Batch 008

- **Approve Batch 008 as recommended.** Approved for scenario use: Karnataka electricity ₹4.40 to ₹5.20/kWh (LT-5 tariff, medium confidence; replaces the Batch 001 range, kept as prior approval), Bengaluru water ₹60 to ₹99/kL for Karnataka builds (medium confidence), and the Dutch BTW rate list (21% standard, 9% food and water, feed and seeds 21% from 2025). India fingerlings ₹2 to ₹4 stay a candidate. Decided by Ajit (23:14 Europe/Amsterdam).
- **Give locations their own running-input slot** (`locations.<id>.running_inputs`), so a city tariff like Bengaluru water applies only to that location and other Indian states keep the Chennai value. Proposed by the Gatekeeper and Claude.

## 2026-12-01: Show costs with and without VAT

- **Tag every price with its VAT/GST basis and report cost per kg both with and without VAT, rather than picking one.** Why: so different tax situations, and later government subsidies, can be compared across markets. Decided by Ajit.
- **Leave a price's VAT basis or rate empty when the source doesn't state it, and use that price as listed.** Why: no invented numbers; the output lists every such price. Proposed by Claude.

## 2026-12-01: Firm up only the prices that move cost per kg

- **Research only the prices that rank high in the cost sensitivity report, and leave the rest of the weak part prices as they are.** Why: all build costs together are 4 to 10% of cost per kg, so firming up the 43 weak part prices would barely change results. Asked by Ajit (priority 1 of the 2026-12-01 plan); scope proposed by Claude.
- **Apply replacement values for already-approved inputs only as run-file overrides until they are approved.** Why: the Karnataka tariff and water candidates replace Batch 001 / shared India values, so the default builds stay unchanged until Ajit approves them. Proposed by Claude.

## 2026-12-01: Light-loss value approved

- **Approve the light-loss value 0.86 to 0.91 (SLM_0005, `lamp_photon_utilisation_fraction`) for scenario use.** It stays provisional and low confidence because it rests on one trial (AGENTS.md 6A). Why use a low-confidence value: leaving it out means assuming 100% of lamp light reaches the crop, which is known to be too high; a sourced range with its confidence shown is closer to reality, and results show the range. Decided by Ajit ("Then lets go ahead with it", 22:25 Europe/Amsterdam).

## 2026-11-30: Light lost between lamps and crop

- **Size grow lights on the photons that reach the growing area, using a candidate utilisation of 0.86 to 0.91 (SLM_0005).** Why: the Gatekeeper's review of PR #43 found the model assumed every lamp photon reaches the crop, which understates lamp power and cost. The range is our arithmetic on one Wageningen trial (rated versus measured intensity above the crop); Nelson and Bugbee 2014 agree that above 90% is achievable in large narrow-aisle houses. Low confidence, single source, so it stays a candidate until Ajit approves it. A build can override it. Asked by Ajit ("Yes please" to the follow-up); value proposed by Claude, pending Ajit's review.
- **Measure utilisation at the canopy plane, not as leaf absorption.** Why: the sunlight DLI curve the lamp light is added to is also per m² of growing area, so leaf absorption is already inside the yield curve. Proposed by Claude.

## 2026-11-30: Grow-light values approved

- **Approve the three grow-light values in PR #43 for scenario use:** truth SLM_0004 (the Hammock 2023 lit-basil trial), the light output of the three lamps (Lumatek 1,770, SANlight 725, India 100 W derived 250 µmol/s), and 18 lamp hours a day as the default maximum. SLM_0004 stays provisional because it rests on one source (AGENTS.md 6A). Decided by Ajit ("Sounds good", 19:08 Europe/Amsterdam).

## 2026-11-30: Grow lights as a component

- **Model grow lights as a switch-on rule plus a supplement level, not as "season only vs lights".** Why: Ajit asked under what conditions lights should switch on and how much supplement makes a difference. Asked by Ajit.
- **Count lamp photons like sunlight on the basil DLI curve, and show the Hammock 2023 caveat with every result.** Why: no sourced lamp-versus-sun response for basil was found; the one greenhouse trial read (SLM_0004) found some lit treatments yielded less than unlit. Proposed by Claude, pending Ajit's review.
- **Report every result with and without the lamp heat credit.** Why: LED power ends up as heat in the glasshouse, but how much of it replaces gas is not sourced. The credit is capped at each month's heat demand. Proposed by Claude.
- **Use 18 lamp hours a day as the default maximum.** Why: a design choice, not a sourced limit (Hammock 2023 tested 3 to 24 h). It sets how many fixtures are needed and can be changed in the run file. Proposed by Claude, pending Ajit's review.

## 2026-11-30: Approval Batch 007

- **Approve Batch 007 as recommended.** Approved: truth SLM_0001 and the global-radiation-to-PAR conversion (1.96 to 2.02 mol per MJ) for scenario use. SLM_0002, SLM_0003 and the pH base range stay candidates. Decided by Ajit (06:30 Europe/Amsterdam).

## 2026-11-30: Site models in the cost tool

- **Connect the site models (heat, light-limited yield, fan-pad cooling, pH base) to the configurator as opt-in `site_models`, and turn them on in the two 100 m² basil runs.** Builds without the block give the same numbers as before. Why: the review found these models moved cost per kg far more than build prices. Asked by Ajit (step 1 of the new phase).
- **Use the night-screen basil setpoints (24 and 26 °C) for NL heat.** Why: the Venlo catalog part includes screens. The unscreened cases stay selectable. Proposed by Claude, pending Ajit's review.
- **Run fan-pad cooling every day by default.** Why: days of use are not sourced, so the heat model's every-day figure is kept as the upper bound, and `cooling.days_per_year` can lower it. Proposed by Claude, pending Ajit's review.
- **Keep pH base as the full UQ-019 range (11 to 168 g per kg feed), priced as KOH.** Why: UQ-019 is still Ajit's call, and no Ca(OH)2 price is in the catalog. NL has no base price, so it shows as a gap. Proposed by Claude.
- **Leave Karnataka yield at the UVI anchor and show it as a gap.** Why: no Bengaluru radiation series was found (only GKVK sunshine hours), and converting sunshine to radiation would need coefficients that are not sourced. Proposed by Claude.

## 2026-11-30: Next phase order (make the cost model trustworthy)

- **Wire the site models (heating, cooling, light-limited yield, pH dosing) into the configurator, and add a cost sensitivity report, before firming up prices.** Why: build costs are only about 6% (NL) and 12% (Karnataka) of cost per kg, so firming up all ~60 weak part prices would barely move results. Then firm up only the top 5 or 6 prices from the ranking. Decided by Ajit ("Start 1 and 2"), proposed by Claude.
- **The sensitivity report is a separate tool that calls the configurator and never changes the cost calculation.** Why: the site-model work changes the configurator in parallel, and the report should pick those changes up automatically. Proposed by Claude.

## 2026-11-26: pH buffer (UQ-018)

- **Model pH from an alkalinity balance and a held dissolved CO2, opt-in per scenario.** Why: the old fixed drift had no buffer. CO2 is held, not modelled, because no CO2 transfer rate for rafts or media beds was found. Proposed by Claude, pending Ajit's review.
- **Credit no alkalinity returns by default (NH3 excretion, denitrification, plant nitrate uptake all 0), and report them as an upper-bound band.** Why: none is measured in aquaponics, and 0 is the conservative end (more base). The pH-free runs show the defaults drain alkalinity far faster than any real system, so the default needs your decision once UQ-019 has evidence. Proposed by Claude, pending Ajit's review.
- **Keep scoring validation with pH held at the published mean.** Why: the papers give no alkalinity, source water or base use, so a pH-free run is an assumption band, not a test. The pH-free runs are reported, not scored. Proposed by Claude.
- **File research that lived only in project files into the repo.** The equipment inventory report and notes, the P1 research notes, the research prompts and the farm viability inputs now sit in `data/sources/research_reports/`, `data/sources/research_prompts/`, `data/scenarios/`, `docs/` and `Learnings/`. Why: Ajit asked that every file and learning be in its proper folder. Asked by Ajit.

## 2026-11-26: Validation round 3

- **Hold pH at the published mean in validation runs.** Why: the daily pH drift has no alkalinity buffer, so an uncontrolled run drifts away from the pH the paper measured and changes the plant score. A real buffer model is ticket UQ-018. Proposed by Claude; approved by Ajit in Batch 005.
- **Do not add a basil establishment lag.** Why: three raft studies show the first cut grows about as fast as later cuts; only UVI staggered planting shows a lag. UQ-016 closed as not supported. Proposed by Claude.
- **Score Knaus basil at the midpoint of its light band and report the two ends as sensitivity.** Why: the paper does not give the photoperiod, so both ends are bounds, not estimates. Proposed by Claude; approved by Ajit in Batch 005.
- **Score Savidov fish against the report's stated 0.50 to 0.64 kg per fish, and keep Khater FCR reported but unscored.** Why: the 630 g point assumes no mortality; Khater's FCR is below every Tier 1 range and cannot be recomputed. Proposed by Claude; approved by Ajit in Batch 005.

## 2026-11-26: Component checkpoints (P1 gaps, missing categories, NL and India on every part)

- **Fill empty catalog slots with new candidates, and hold the rest in `candidates_batch_004_v0.jsonl`.** Wired in: trough walls (NL cellular block, pine plank, hollow block; India concrete block), NL fingerlings, India basil seed, NL lettuce seed, NL K1 biofilter media, India expanded clay, and parts in the new categories. Held: a second NL tilapia feed (Lets-Grow), the German catfish farm model (context), a Crompton pump with no usable flow rating, and conflicting Bengaluru and out-of-date Hyderabad water tariffs. All pending Batch 004. Asked by Ajit.
- **Add the missing categories as opt-in add-ons, not into the base builds.** Lighting, monitoring, water treatment, backup power, harvest crates and propagation now have NL and India parts. The base builds stay as they were apart from the newly priced slots, so earlier results remain comparable. Why: most new parts have no sourced lifetime or count, so adding them by default would mix known and unknown costs. Proposed by Claude.
- **Size backup power on the chosen pumps and aeration, trough walls on the liner geometry, and one meter or kit per system.** Lights use the maker's stated coverage; hours per day are a user setting because no source gives them. Any count or hours a user sets goes in `component_overrides` and is their own assumption. Proposed by Claude.
- **A part role may be missing in one market only with a written reason.** Two are: heating in India (Indian polyhouses are not heated, HEAT_0009) and generators in India (the only listing looked like a placeholder). A test checks this. Proposed by Claude.
- **Telangana's 2025-26 protected-cultivation table stays a gap.** The state site refuses connections from both the cloud and Ajit's PC. It needs a download from an Indian network or VPN. Recorded by Claude.

## 2026-12-02: Growing methods compared to aquaponics

- **Keep aquaponics as the project's direction.** No method found beats it on cost, energy, water and risk together. Vertical farms use the most purchased energy per kg (GM_0006) and most of the large ones failed in 2023-2025 (GM_0007); aeroponics has no consistent yield gain (GM_0008, GM_0009). Proposed by Claude; waiting on Ajit's review.
- **Add a no-fish hydroponic baseline next to every aquaponics build.** Why: published yields are a little higher without fish unless the aquaponic water is supplemented (GM_0001), and the fish side usually loses money (GM_0002, GM_0003), so each market needs to show whether the fish loop pays for itself. Needs a fertiliser price per market first. Proposed by Claude; waiting on Ajit's review.
- **Add decoupled aquaponics as a second configuration, and BSF larvae meal as a candidate feed swap.** Why: decoupling removes the one-pH compromise behind UQ-019 (GM_0004, GM_0005); BSF meal replaced 50-75% of feed without growth loss in small trials (GM_0010). Both wait for local prices. Proposed by Claude; waiting on Ajit's review.
- **Keep the pH swing (one loop, CO2 down for the plants, stripper up for the fish) as a research candidate behind decoupling.** Why: the chemistry is sound and borrows no net acid (GM_0012), but no aquaponics trial was found, it needs about 90% CO2 removal against 40-78% per degasser pass (GM_0011), and nitrification would have to move to the fish side. Screen it report-only first. Asked for by Ajit; proposed by Claude.
- **Add the concept "Growing Methods Compared".** Nine truths share the question "how does aquaponics compare with other ways of growing". Recorded in [[Project/Vault Structure Decisions|Vault Structure Decisions]]. Decided by Claude.

## 2026-11-26: Basil and gravel-bed validation fixes

- **Treat established cut-and-regrow basil as a closed canopy.** Above the UVI density (8 plants/m²), yield per m² stays flat instead of following a baby-leaf density curve. Why: UVI plants are already about 250 g each, and two raft trials at 20 to 23 plants/m² show no per-m² gain. The baby-leaf exponent stays as a sensitivity case. Proposed by Claude; approved by Ajit in Batch 005.
- **Model gravel grow beds as media volume, not raft area.** Range 1.0 to 3.6 kg feed per m³ of gravel per day. The simulator default is the low end, which is conservative. Why: gravel is a different nitrifying surface from a raft, and the published validation case only fits near the upper end. Proposed by Claude; approved by Ajit in Batch 005.
- **Fix the cause, not the result:** the remaining basil miss (young transplants) is a new ticket, UQ-016, not a tuned number. Proposed by Claude.

## 2026-11-26: Multi-market checkpoint

- **Tie every price to a market: region, currency and price year.** Retail listings take the year they were read, sourced documents take the year they state, and anything else is marked "not recorded" and flagged, never guessed. A build refuses a price in another currency. Why: the model has to generalise to many markets without mixing currencies or vintages. Proposed by Claude.
- **A new country is data only.** A test adds a stub third market from data and runs the configurator and the swaps on it with no code change. Proposed by Claude.

## 2026-11-26: Swaps checkpoint

- **Price other architectures from a sourced yield ratio against the raft, and only where a study gives a number.** NFT uses 0.83 to 0.95 of the raft yield. The media bed stays without a yield, because "not significantly different" is not a measured ratio. Batch 003 can accept parity as Ajit's own assumption. Proposed by Claude.
- **Compare swaps as patches on a base build, and show gaps next to each change.** A swap can change the architecture, the heating source or one part. A swap that opens a cost gap is flagged as not like-for-like rather than given a filled-in number. Why: Ajit wants game-like part choices, and an unpriced part must not look free. Proposed by Claude.
- **Model a heat pump as the same heat demand delivered with electricity.** Heat (kWh) is gas m³ × 8.63 to 8.79 kWh per m³, and electricity is heat ÷ a seasonal COP of 3.7 to 4.6. The heat-demand values themselves stay with the heating and climate thread. New values pending Batch 003. Proposed by Claude.

## 2026-11-26

- **Approve Batch 006 as recommended.** Approved: truths PHB_0001, PHB_0002, PHB_0005 and PHB_0009. The carbonate alkalinity buffer model and the other PHB truths stay candidates. Decided by Ajit (23:13 Europe/Amsterdam).

- **Approve Batch 005 as recommended.** Approved: the validation-run choices (pH held at the published mean, Knaus basil scored at mid light, Savidov fish against the report's range, Khater FCR reported but not scored), with the condition that summaries say "0 of 10 scored, 3 reported unscored" and never "validated"; and truths VR3_0003, VR3_0004 and VR3_0006. UQ-017 and UQ-018 stay open. Decided by Ajit (16:21 Europe/Amsterdam).

- **Approve Batch 004 as recommended.** Approved: truths BYR_0005 and NITR_0015, and four corroborated Tier 3 prices for scenario use (Lumatek Zeus 600 and SanLight EVO 4-120 LEDs and the pH tester in the Netherlands, KOH pH base in India). Models and everything else stay candidates. Decided by Ajit (15:57 Europe/Amsterdam).

- **Approve Batch 003 as recommended.** Approved: heat pump COP and gas heat per m³ (NL), the India fan-pad polyhouse price, and truths CD_0011, CD_0012, HEAT_0002, HEAT_0004, HEAT_0005, HEAT_0009, FISH_0001 to FISH_0004, FISH_0006, FISH_0007, FISH_0009, BYR_0001 and BYR_0002. Models and everything else stay candidates. Media-bed yield parity (B8) was not chosen, so it stays a gap. Decided by Ajit (05:54 Europe/Amsterdam).

- **Fix the tilapia temperature curve and add basil density and light responses as candidates, and leave the gravel-bed nitrogen issue open.** Why: these were the two largest validation failures, and both now rest on measured, peer-reviewed curves. Both fixes leave the UVI anchor unchanged. Asked by the coordinator while Ajit was away; waiting on Ajit's review in Batch 003.
- **Validate against Knaus 2018, Savidov 2005 and Khater 2023, logging failures instead of retuning.** Why: no open source outside UVI gives a full coupled basil raft record, so each system checks different metrics. Recalibrating now would hide the failures before Ajit has seen them. Decided by Claude for the validation checkpoint; waiting on Ajit's review.
- **Make the new tilapia growth model opt-in per scenario and keep feed as a direct input.** Why: the MVP baseline is Mode A direct feed input, and the starter fixtures feed the P2a checks, so only the two basil raft crop-cycle scenarios switch to the new model. The SRAC size table is available as an option. Decided by Claude for the Fish growth and feed checkpoint; waiting on Ajit's review.
- **Model greenhouse heat demand with one calibrated loss coefficient, and hold every value for Batch 003.** Why: no source gives the cover-to-floor ratio or a basil heat demand. Calibrating to a published Dutch figure and checking against a second figure keeps the model tied to evidence. Solar utilisation can't be pinned down, so results are given as a range across its physical bounds (0 to 1). Decided by Claude for the Heating and climate checkpoint; waiting on Ajit's review.
- **Shelve the farm go/no-go; build the strongest simulation for the Netherlands and India in parallel.** Why: if the simulation is strong, moving to a real farm is straightforward, and the engine should work across many markets. Decided by Ajit.
- **Run the P1 equipment research and hold the results for Batch 002.** Only values that fit an existing catalog slot are wired in (India polyhouse and shade-net life, India water price, NL basil seed). Everything else waits in `data/catalog/candidates_batch_002_v0.jsonl`. Asked by Ajit.
- **Use the MIDH 2025 Annexure V norms as the India national reference for protected structures, held for Batch 002.** NVPH tubular Rs 1000-1200/m2 and bamboo shade net Rs 450/m2 (plains) supersede the older 650-935 and 200-414 ranges, but the catalog values are not changed until Ajit approves. These are subsidy cost ceilings, not market prices. Telangana's 2025-26 state table could not be downloaded and stays a gap. Ajit supplied the PDF; Claude extracted it.
- **Approve Batch 002 as recommended.** Approved: nitrate water exchange of 1.5% per day (C1), NITR_0009 and NITR_0010 (D1), 12 corroborated equipment values (E1), and the MIDH 2025 norms as India structure prices: NVPH ₹1,000 to ₹1,200/m², bamboo shade net ₹450/m², labelled as subsidy ceilings (F1). Everything else stays a candidate or a sensitivity case. Approvals are recorded next to each value. Decided by Ajit (2026-11-26 01:33 Europe/Amsterdam).

## 2026-11-25

- **Model nitrate removal as water exchange plus a calibrated residual loss.** Water exchange uses UVI's 1.5 percent a day. Denitrification and solids N have no published rate, so one lumped loss fraction is calibrated to UVI's basil nitrate level and cross-checked against a peer-reviewed N budget. Candidate, pending Batch 002. Proposed by Claude; asked for by Ajit.
- **Approve batch 001 as recommended.** Accepted truths: NITR_0002, 0004, 0006; UE_0002, 0005, 0007, 0009, 0010; CD_0001 to 0003. Accepted the evidenced edges of the basil aquaponic pH scoring; the 6.2 to 6.9 band stays an assumption. Approved for scenario use only (not canon): Netherlands basil price and saleability, Karnataka basil price ₹100 to ₹250/kg, India saleability, Karnataka wage and electricity, and the catalog values except the EPS/XPS raft lives and two conflicting design rules. Everything else stays a candidate. Each approval is recorded next to its value. Decided by Ajit.
- **Apply the equipment inventory cross-check to the catalog.** Upgrade India fingerlings (Rs 4) and Dutch water to corroborated, flag nine shaky catalog values without changing them, and fill the India pump price with a candidate (Crompton 0.5 HP, Rs 13,400). Why: the 2026-11-25 equipment inventory agreed on most design rules but found failure data and rate mismatches. Asked by Ajit.
- **Research the remaining equipment in small batches.** The backlog is in `docs/equipment_research_backlog.md`. Run two or three researchers at a time to stay under the shared page-read limit. Proposed by Claude.
- **Start from cost of production, not market price.** Build a component library and a configurator that report cost per kg by component, with alternatives, before layering on logistics and market costs. Long-term goal: a worldwide database of components, fish and plants to find the configuration with the best output. Decided by Ajit.
- **Keep the component catalog outside canon for now.** It lives in `data/catalog/` as candidate inputs. Approved values move to `data/knowledge/business/` in a separate canon pass. Why: most prices are shop listings (tier 3) and need your approval first. Proposed by Claude; approved by Ajit in Batch 005.
- **Use ₹65-180/kg as the India basil base price in the comparison.** Why: Ajit confirmed basil costs that much in Bangalore, matching ten Bengaluru B2B listings. The ₹600-1,000/kg study band is demoted to a sensitivity case. Formal approval of the value is pending in the approval batch.
- **Find the unit design with workable unit economics before the go/no-go.** Compare system type, scale, crop, labour model and location, then decide on the farm. Decided by Ajit.
- **Compare two locations side by side: the Netherlands and India.** For India, cover Karnataka, Tamil Nadu, Andhra Pradesh and Telangana. Decided by Ajit.
- **Use the raft surface as the nitrification capacity, and plant growth for nitrate uptake.** Replaces two placeholders (PR #6 and its follow-up). Values are candidates pending Ajit's review. Proposed by Claude.
- **Check reliability for every new learning.** Each new truth or manual input records its source tier, source gate, confidence with a reason, and corroboration, in canon and in the vault. Tier 3 or single-source items stay candidate. Why: we need to know how far each piece of knowledge can be trusted. Decided by Ajit.
- **Run work as parallel threads with a Gatekeeper.** One workstream per thread. The Gatekeeper reviews every PR and tags save points on main once Ajit merges. Decided by Ajit.
- **Accept the UVI basil crop-cycle values.** 8 plants/m², 28-day growing period, 2.0 kg/m² per harvest and related context, plus truths CROP_0001 to CROP_0007, are now accepted. Decided by Ajit.
- **Capture all learnings in Obsidian, split by trust level.** Truths (evidence-backed, one note each), simulation findings, decisions, inbox. Why: you use Obsidian as your local knowledge base. Decided by Ajit.
- **Fix the simulator, not a manual harvest value.** Basil harvest mass comes from a simulation calibrated to the UVI yield anchor, not from a hand-entered number. Why: the farm decision and the game both need a real prediction engine. Decided by Ajit.
- **Add a scenario-estimate mode to the rules.** Revenue and viability can be discussed only as labelled, sourced ranges. Why: the old rules blocked the farm go/no-go entirely. Proposed by Claude, approved by Ajit.
- **Move to a Claude-based repo.** `ajiteur/Aquaponics-Claude` is now the main repo, and the old `Aquaponics` repo is kept as upstream. A full copy is at `Documents\Aquaponics-Claude`. Canonical data is now tracked in git; before this it existed only on your PC. Decided by Ajit.
- **Restart the project with a goal.** Use the engine to decide on a real farm, with an original simulation game as the fallback. Decided by Ajit.

## Related Notes

- [[Project/Project|Project]]
