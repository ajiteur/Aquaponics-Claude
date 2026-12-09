# Save Points

A save point is a known-good state of `main` that we can always go back to. The Gatekeeper declares it and tags it on `main` as `save-point-NNN`. Only Ajit merges PRs.

## Checklist

Every line must hold on `main` before a save point is tagged.

1. **Merged:** every PR meant for this save point is merged by Ajit, and the Gatekeeper reviewed each one.
2. **Tests green:** `python -m unittest discover -s tests` passes.
3. **Integrity:** `python scripts/check_mvp_integrity.py --quick` passes with protected paths clean. Use `--full` before a farm go/no-go or anything shown outside the project.
4. **Canon synced:** `python src/build_runtime_from_knowledge.py --dry-run` proposes no changes.
5. **Vault synced:** `python src/export_truths_to_vault.py --dry-run` shows 0 notes to write and 0 stale notes.
6. **Evidence:** no invented numbers. New values are `candidate` unless Ajit approved them, and each approval records who, date and scope.
7. **Reliability:** every truth or manual input added since the last save point records its source tier, source gate, confidence with a reason, and corroboration (AGENTS.md 6A). Tier 3 or single-source items are still `provisional`.
8. **Labels:** every business output says "scenario estimate, not validated". No blocked claim is stated as fact.
9. **Vault updated:** Status and Roadmap, Decisions Log, Simulation Findings Log, the [[Project/Feasibility Register|Feasibility Register]] and the [[Project/Simulation Progress Tracker|Simulation Progress Tracker]] reflect the merged work.
10. **Logged and tagged:** an entry is added below, then an annotated tag `save-point-NNN` is pushed on the `main` commit.
11. **Dashboard republished:** the [farm snapshot dashboard](https://claude.ai/artifact/9winETFYvRuTSquZjkkDxh) shows this save point. Follow the steps in "Republish the dashboard" below.
12. **Tool triggers:** run `python scripts/check_tool_triggers.py` and answer its questions. Report met or near triggers to Ajit. See [[Project/Tool Triggers|Tool Triggers]].

## Republish the dashboard

The [farm snapshot dashboard](https://claude.ai/artifact/9winETFYvRuTSquZjkkDxh) shows each simulated day with a trust mark on every value, and what changed since the last save point. It is private to Ajit. It does not update by itself. The Gatekeeper republishes it after each tag.

1. Check out the tagged `main` commit. Fetch the tags (`git fetch --tags`).
2. From `aquaponics-project`, run `python src/export_dashboard_data.py --label save-point-NNN --compare save-point-MMM`. MMM is the last save point before NNN.
3. Read the artifact with the Artifact tool (`action: "read"`, `url`: the dashboard link).
4. Publish `dashboard/farm_snapshot_dashboard.html` to the same `url`. Pass `files`: `{"farm_dashboard.json": "data/simulation/results/local_runs/dashboard/farm_dashboard.json"}`.
5. Open the link. Check that the header names save-point-NNN and that the changes panel names save-point-MMM.

Warning: publish with the dashboard `url`. A publish without it makes a second dashboard with a new link.

## Republish the farm game

The [farm game](https://claude.ai/artifact/6cZEHgsFLmEqiaFK4GNyCu) loads one data file, `game_pack.json`, with the engine source, its data, the game rules and the build-card grid. It does not update by itself. The Gatekeeper republishes it after each tag, together with the dashboard.

1. From `aquaponics-project` on the tagged commit, run `python src/export_game_pack.py`.
2. Publish `dashboard/farm_game.html` as `index.html` and `data/simulation/results/local_runs/game/game_pack.json` as `game_pack.json` to the farm game artifact (slug `2d74964e-a643-4d70-8a00-09a72ce0632a`).
3. Open the link. Check that the header names the tagged commit and that "Play this farm" starts day 1.

The artifact also holds the Pyodide 0.27.2 engine files under `pyodide/`. A republish keeps them, so steps 1-3 do not send them again. Only a new artifact needs them: run `npm pack pyodide@0.27.2`, then publish `pyodide.js`, `pyodide.asm.js`, `pyodide.asm.wasm` and `pyodide-lock.json` under `pyodide/`, and the standard library as base64 text, `pyodide/python_stdlib.zip.b64.txt` (`base64 -w0 python_stdlib.zip`). The artifact host refuses `.zip` files.

Warning: publish to the existing slug. A publish without it makes a second game with a new link.

## PR review checks

The Gatekeeper checks every PR for these before giving a merge verdict:

- Tests and the integrity check pass on the PR head.
- No invented numbers. Each new value is canonical, approved by Ajit (who, date, scope), or marked candidate or pending.
- Each new truth or manual input has a reliability record: source tier, source gate, confidence with a reason, and corroboration.
- Context is kept (species, system type, scale, climate) rather than flattened into one number.
- Business outputs are labelled scenario estimates, and no blocked claim is stated as fact.
- Canon and runtime are in sync, and the vault export matches the JSON.
- The vault capture for the work is done: findings, decisions, status, and any checkpoint ticked in the Simulation Progress Tracker.
- The PR doesn't edit files that another open PR owns.

## Log

### save-point-031 (2026-12-09)

- **Commit:** the merge of PR #156 on `main`, the first daily PR. It carried PRs #151, #153, #154 and #155 and the records of the 2026-12-09 approval list.
- **What it holds:** species legal status register and filter (Batch 056); run gaps fixed before many species: any fish in the year run, carp growth, monthly water temperature, coriander profile, iron dose (057); legal rows and first prices for the many-species shortlist (058); harvest and stocking SOPs, harvest options, parts per restock pattern and problem likelihood (061); lead-time options (054 additions); the one-PR-a-day rule; the weekly Zotero sync. 294 truths accepted, 310 candidates.
- **Checks:** on the PR head: full test suite OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers, CI green.
- **Tool triggers:** T1 sources met (reviewed: Zotero set up 2026-12-08). Crops 3 of 20, fish 2 of 10, markets 2 of 5: not met.
- **Open at this point:** read BFS_0001, BFS_0010, CYT_0006, CYT_0009, RAFT_0004, HSOP_0003 and HSOP_0004 in the FAO PDF; wire the Batch 058 prices; source-id clean-up (one id with spaces, sources without citation text); the open items listed under save-point-030.

### save-point-030 (2026-12-08)

- **Commit:** the merge of PR #150 on `main`, which carried PRs #143-#149, the lead-time follow-up of #148 and the Batch 051-055 records.
- **What it holds:** biofilter start-up weeks (Batch 051); work hours per farm task (052); 13 fish and plant disease cards (053); the full cycle timeline with lead-time options (054); leading countries and Asia-Africa leads (055); tests on every PR (GitHub Actions); the tool-trigger check. 275 truths accepted, 288 candidates.
- **Checks:** on the PR head: 711 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers, CI green.
- **Tool triggers:** T1 sources met (573 of 500): review a reference manager such as Zotero. Crops 3 of 20, fish 2 of 10, markets 2 of 5: not met.
- **Open at this point:** Batch 054 A7-A9, B2 and revised C5; read BFS_0001, BFS_0010, CYT_0006, CYT_0009 and RAFT_0004 in the FAO PDF; the open items listed under save-point-029.

### save-point-029 (2026-12-07)

- **Commit:** the merge of PR #142 on `main` (power cut model, Batch 050, plus the Batch 048-050 records), after PR #140 (which carried PRs #138 and #139).
- **What it holds:** the FAO TP 589 truths checked in the FAO PDF, with four new tilapia feeding truths (Batch 048); a raft bed calculator with 7 raft cards and 4 prices (Batch 049); minutes to each DO limit in a power cut, a backup air supply and a game power-cut countdown (Batch 050). The game pack now also ships the Batch 002 catalog. 250 truths accepted, 245 candidates. 657 tests.
- **Checks:** on the PR head: 657 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** RAFT_0004 needs a read in the FAO PDF; wire the Batch 049 prices and set-up spares into cost per kg (044 C3); liner life 10/15 years (044 C2); water exchange per m² (045 C4).

### save-point-028 (2026-12-06)

- **Commit:** the merge of the Batch 043-047 records PR on `main`, after PR #129 (which carried PRs #127, #128, #130, #131, #132, #133 and #135).
- **What it holds:** staggered fish tanks in the daily engine and the game, with the feeding plan as the game default and a 4,700 L starter tank (Batch 041 build); a sensitivity ranking over the year run; fish deaths per life stage and past lethal limits (Batch 043); set-up parts, maintenance and materials to avoid, with 16 priced items and an India GST rule (Batch 044); planting cycles matched to the fish tanks, with nursery lead times and 5 nursery cards (Batch 045); fish oxygen by size in the aerator model (Batch 046); carp feeding as a context split (Batch 047). 230 truths accepted, 245 candidates. 632 tests.
- **Checks:** on the records PR head: 632 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers. On PR #129: the farm game ran in the artifact viewer with no errors.
- **Open at this point:** Batch 048 (read the FAO TP 589 PDF to firm up the candidates that cite it); build liner life 10/15 years (044 C2), set-up and spares in cost per kg (044 C3) and water exchange per m² (045 C4); and the open items listed under save-point-027.

### save-point-027 (2026-12-05)

- **Commit:** the merge of the Batch 041 records PR on `main`, after PR #125 (nitrogen balance, PR #124 folded in).
- **What it holds:** a year-long nitrogen balance: fish harvest and restock, plant replant, daily TAN, nitrate and plant uptake, one fish batch against staggered tanks, the 1 % feed against the feeding plan (Batch 041, approved for scenario use). Two new problem cards. 204 truths accepted, 224 candidates. 566 tests.
- **Checks:** on the records PR head: 566 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** build the Batch 041 choices: the feeding plan as the game's default feed (C1), staggered fish tanks (C3) and a 4,700 L starter fish tank (C4); and the open items listed under save-point-026.

### save-point-026 (2026-12-05)

- **Commit:** the merge of the Batch 039-040 records PR on `main`, after PR #120.
- **What it holds:** the content of save-point-025, with Batches 039 and 040 approved: the fish feeding plan, the nursery growing conditions and the problem guide are approved for scenario use; the fish farm copy list is the backlog. 203 truths accepted, 222 candidates. 556 tests.
- **Checks:** on the records PR head: 556 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** a sourced daily mortality rate for tilapia and carp (Batch 040 B3); the copy-list backlog; read the FAO TP 589 PDF to firm up the FEED, PRB and OPG candidates that cite it; UQ-025; and the open items listed under save-point-025, except the 039 and 040 approvals.

### save-point-025 (2026-12-05)

- **Commit:** the merge of PR #120 on `main` (Batch 036-038 records, with PRs #121 and #122 folded in), after PR #119.
- **What it holds:** pumps and aerators sized from catalog parts, run 24 h or by a DO band, with an hourly DO balance and motor electricity from rated watts x on-hours (Batch 037); fish life stages with stage sizes, a 20 kg/m³ default density limit, a move rule and tilapia O2 use by size (Batch 036); a seedling nursery with days from sowing to transplant, tray area and readiness checks (Batch 038). Fish farm practice research from working fish farms: sampling, routines, water tests, records, purge, cohorts and quarantine (FFP_0001-0011, candidates in Batch 040, PR #121). A fish feeding plan (ration by size, meals a day, no feed at low DO), nursery growing conditions and a guide to setup and operating problems, in the daily engine and the farm game (candidates in Batch 039, PR #122). The farm game shows the pump and aerator station, the nursery and the fish stage readings. 184 truths accepted, 241 candidates. 556 tests.
- **Checks:** on the records PR head: 542 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers. On PR #119: the farm game started its engine and ran days in the artifact viewer with no errors.
- **Open at this point:** wire tilapia O2 use by size into the motors model; carp O2 use by size; pump curves for the catalog pumps; surface re-aeration in the hourly DO balance; nursery cost (trays, light, heat mat); Ajit's approval of Batches 039 and 040; UQ-025 (carp ration table against a RAS trial); and the open items listed under save-point-024.

### save-point-024 (2026-12-04)

- **Commit:** `aead6fc` on `main`, the merge of PR #115.
- **What it holds:** farm game v1: the daily engine runs in memory (`simulate_day.step_day`) and in the browser through Pyodide, with pick cards, a build card for every site, structure, crop, fish and unit type, a yard with a day/night clock, feed and base-dosing actions, and problem cards with a ranked recommended fix. Playable starts: tilapia with basil (coupled and decoupled) and tilapia with lettuce (coupled). No canon change and no approval batch. 512 tests.
- **Checks:** on the PR #115 head: 512 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers. The dashboard and the farm game were republished from the tag.
- **Open at this point:** the game labels no countermeasure that cites a candidate truth (OPG_0007, OPG_0009) as a candidate; carp, coriander, no-fish and decoupled lettuce are build cards only; water temperature and dissolved oxygen are held in the game; and the open items listed under save-point-023.

### save-point-023 (2026-12-04)

- **Commit:** the merge of the Batch 035 records PR on `main`, after PRs #112 and #113.
- **What it holds:** coriander (leaf) as the third crop and common carp as the second fish, added through data; the break-even view runs every crop with every fish (Batch 035). UQ-019 closed: the base case credits no alkalinity returns from the plants (PR #112). 171 truths accepted, 192 candidates. 493 tests.
- **Checks:** on the records PR head: 493 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** a Dutch carp price and fingerling price; a coriander bunch weight or Dutch price per kg; an aquaponic coriander yield per m² (only hydroponic anchors now); carp production per m³ in warm water (one source, 3 kg fish); the game-like configurator; Netherlands tilapia farm-gate price (UQ-024); and the open items listed under save-point-021.

### save-point-022 (2026-12-04)

- **Commit:** `f5ad52c` on `main`, the merge of PR #111.
- **What it holds:** the Batch 034 sale prices by channel wired into the catalog and the break-even view: India tilapia bulk farm-gate as the base case with live direct sale as the upside, India lettuce B2B as the base case with specialty growers as the upside, and the Dutch lettuce price per head converted to per kg. No approval batch.
- **Checks:** on the PR #111 head: tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** the open items listed under save-point-021, less the channel-price wiring.

### save-point-021 (2026-12-04)

- **Commit:** the merge of the Batch 032 and 034 records PR on `main`, after PR #109.
- **What it holds:** cooling for warm sites: a naturally ventilated polyhouse with a summer shade net by default, and fan-pad as a swap with its water, electricity and structure cost (Batch 032); the break-even view on the dashboard (cost against price per market, crop and unit type; scenario estimate, counted cost only); price drivers research with prices by sales channel, approved but not yet wired into the catalog (Batch 034). 163 truths accepted, 180 candidates. 480 tests.
- **Checks:** on the records PR head: 480 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** wire the Batch 034 sale prices by channel into the catalog and the break-even view (B3, C1); one real tilapia price (NFDB weekly report or a Bengaluru live-tilapia quote); Netherlands tilapia farm-gate price (UQ-024); the game-like configurator; a climate table for the daily scenarios; Hargreaves checked against Penman-Monteith per region; the number of days for "several" in the dose rule, the hydroponic yield gain in the daily model, plant-loop P, K and micronutrients, lettuce light and density response, the 24 °C air cliff in the lettuce profile, warm water lettuce in Karnataka, the nitrate threshold unit, NL KOH price, UQ-023, UQ-017, UQ-019, UQ-020, Dutch salt quotes, re-calibrating the 25 unclassified GRADE downgrades, the phreeqc.dat check, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-020 (2026-12-04)

- **Commit:** the merge of the Batch 031 records PR on `main`, after PR #104.
- **What it holds:** plant water use from site climate: FAO-56 Hargreaves ET0 from latitude and monthly Tmin and Tmax (`src/reference_et.py`), a greenhouse fraction of 0.6-0.7 and crop factors (lettuce 1.00, basil 1.05 with 0.7 as a sensitivity case), used by the configurator when a build has a climate; the per-kg rate stays as a fallback and cross-check (Batch 031). 151 truths accepted, 158 candidates. 459 tests.
- **Checks:** on the records PR head: 459 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** fan-pad cooling water, after research on its cost and on cheaper ways to cool a polyhouse (Batch 031 D1, Ajit's condition); a climate table for the daily scenarios; Hargreaves checked against Penman-Monteith per region; the number of days for "several" in the dose rule, the hydroponic yield gain in the daily model, plant-loop P, K and micronutrients, lettuce light and density response, the 24 °C air cliff in the lettuce profile, warm water lettuce in Karnataka, the nitrate threshold unit, India lettuce seed price, NL KOH price, UQ-024, UQ-023, UQ-017, UQ-019, UQ-020, Dutch salt quotes, re-calibrating the 25 unclassified GRADE downgrades, the phreeqc.dat check, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-019 (2026-12-04)

- **Commit:** the merge of the Batch 030 records PR on `main`, after PR #102.
- **What it holds:** the water balance (`src/water_balance.py`): make-up water by cause (transpiration per kg of crop, fish-side evaporation, sludge water, hydroponic flush, deliberate exchange) in L/day and L/kg, in the configurator and the farm day snapshot; the 1.5 %/day rule kept as a fallback and cross-check (Batch 030). 149 truths accepted, 155 candidates. 454 tests.
- **Checks:** on the records PR head: 454 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** evaporation and transpiration from site climate (next, Batch 030 D1), cooling-pad water in Karnataka, the number of days for "several" in the dose rule, the hydroponic yield gain in the daily model, plant-loop P, K and micronutrients, lettuce light and density response, the 24 °C air cliff in the lettuce profile, warm water lettuce in Karnataka, the nitrate threshold unit, India lettuce seed price, NL KOH price, UQ-024, UQ-023, UQ-017, UQ-019, UQ-020, Dutch salt quotes, re-calibrating the 25 unclassified GRADE downgrades, the phreeqc.dat check, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-018 (2026-12-04)

- **Commit:** the merge of the Batch 028 and 029 records PR on `main`, after PR #99.
- **What it holds:** the sourced base-dose rule in place of the unsourced 30 mg/L/day cap: replace the day's alkalinity loss in full and close a start-of-day gap over 3 days (Batch 028; catalog base high end 210 g per kg feed); water use per kg research with 14 truths, 6 accepted (Batch 029). 149 truths accepted, 153 candidates. 446 tests.
- **Checks:** on the records PR head: 446 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** the water balance (next, Batch 029 B1), the number of days for "several" in the dose rule, the hydroponic yield gain in the daily model, plant-loop P, K and micronutrients, lettuce light and density response, the 24 °C air cliff in the lettuce profile, warm water lettuce in Karnataka, the nitrate threshold unit, India lettuce seed price, NL KOH price, UQ-024, UQ-023, UQ-017, UQ-019, UQ-020, Dutch salt quotes, re-calibrating the 25 unclassified GRADE downgrades, the phreeqc.dat check, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-017 (2026-12-03)

- **Commit:** the merge of the Batch 026 and 027 records PR on `main`, after PR #95.
- **What it holds:** lettuce as the second modelled base crop: yield anchor 30 plants/m², 26 days, 5.07 kg/m² per harvest, N uptake, coupled pH scoring, catalog yield range and heat case (Batch 026; LET_0001, 0002 and 0004 accepted); the decoupled unit run day by day with a second plant loop and no plant alkalinity back to the fish loop (Batch 027); the dashboard now shows basil, lettuce and the decoupled run. 143 truths accepted, 145 candidates. 444 tests.
- **Checks:** on the records PR head: 444 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** the 30 mg/L/day base-dose cap (binds at real feed rates), the hydroponic yield gain in the daily model, plant-loop P, K and micronutrients, lettuce light and density response, the 24 °C air cliff in the lettuce profile, warm water lettuce in Karnataka, the nitrate threshold unit, India lettuce seed price, UQ-024, UQ-023, UQ-017, UQ-019, UQ-020, Dutch salt quotes, re-calibrating the 25 unclassified GRADE downgrades, the phreeqc.dat check, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-016 (2026-12-03)

- **Commit:** the merge of PR #92 on `main` (Batch 025 records), after PR #91.
- **What it holds:** the daily CO2 and pH swing per loop running inside the daily simulation and the farm day snapshot, report-only (Batch 025; example scenario `basil_raft_crop_cycle_ph_swing.json`); the farm snapshot dashboard export (`src/export_dashboard_data.py`) and page, republished after each tag. 426 tests.
- **Checks:** on the records PR head: 426 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** decoupled fish-loop alkalinity in the daily model, plant-loop chemistry, calibrating the swing shape with hourly pH from a real loop, UQ-024 (tilapia farm-gate price), UQ-023, UQ-017, UQ-019, UQ-020, a lettuce crop-cycle scenario, Dutch salt quotes, re-calibrating the 25 unclassified GRADE downgrades, basil unchecked out of sample, the phreeqc.dat check, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-015 (2026-12-03)

- **Commit:** the merge of PR #88 on `main`, after PRs #83 to #88.
- **What it holds:** the agent rules update (STE writing style, plan first, Lessons for Agents, Prompt Template; #83); the farm day snapshot v0, one record per simulated day with a trust mark on every value (#84, game step 0); decoupled aquaponics with the coupled, decoupled and no-fish check (Batch 023: tilapia break-even against no fish falls to about ₹109/kg in Karnataka, scenario estimate, not validated); the daily CO2 and pH swing per loop, report-only (Batch 024). 412 tests.
- **Checks:** on the PR #88 head: 412 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** UQ-024 (tilapia farm-gate price, the deciding number), UQ-023, UQ-017, UQ-019, UQ-020, wiring the pH swing into the daily simulation, a lettuce crop-cycle scenario (the lettuce starter still runs placeholders), Dutch salt quotes, re-calibrating the 25 unclassified GRADE downgrades, basil unchecked out of sample, the phreeqc.dat check, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-014 (2026-12-03)

- **Commit:** the merge of PR #82 on `main`, after PRs #76 to #82.
- **What it holds:** the tilapia ammonia appetite factor with steep and off sensitivity cases (Batch 021, approved for scenario use, still a candidate model; FISH_0023, 0029, 0031 accepted; UQ-023 open and narrowed); the no-fish hydroponic baseline and fish loop check ("do the fish earn their keep?", Batch 022: design rules and fertiliser salt prices approved for scenario use; in Karnataka the fish loop pays only if tilapia sells for about ₹124/kg or more with basil at ₹100, ₹167 with basil at ₹250, scenario estimate, not validated); the CLAUDE.md coding behaviour rules (#78).
- **Checks:** on the PR #82 head: 384 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** UQ-024 (tilapia farm-gate price, now the deciding number), UQ-023, UQ-017, UQ-019, UQ-020, decoupled aquaponics (next after the baseline), Dutch quotes for potassium nitrate, MKP and magnesium sulphate, re-calibrating the 25 unclassified GRADE downgrades, basil unchecked out of sample, the phreeqc.dat check, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-013 (2026-12-03)

- **Commit:** `9539a29` on `main` (merge of PR #75), after PRs #66 to #75.
- **What it holds:** cost levers toward break-even (opt-in fish sales offset, duckweed as a conditional lever, India tilapia price ₹100-250/kg approved for scenario use, low confidence; Batch 016); the low-oxygen appetite factor and cool-water appetite range for tilapia (Batch 017, approved for scenario use, still candidate models; UQ-021 and UQ-022 resolved); growing methods compared to aquaponics (Batch 018) and the pH swing idea kept as a research candidate (Batch 019); the Operational Guidance note filled with 9 guidance truths (Batch 020). 134 truths accepted, 129 candidates. Break-even figures are scenario estimates, not validated.
- **Checks:** on `9539a29`: 366 tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** the no-fish hydroponic baseline (next model step), UQ-017, UQ-019, UQ-020, UQ-023 (small-unit growth loss), UQ-024 (tilapia farm-gate price), re-calibrating the 25 unclassified GRADE downgrades, basil unchecked out of sample, the phreeqc.dat check, India GST rates, NL fingerling and feed quotes, Karnataka fixed electricity charge, and the Telangana rates gap.

### save-point-012 (2026-12-02)

- **Commit:** `38a76b0` on `main` (merge of PR #65), after PRs #62 to #65.
- **What it holds:** oxygen and water quality research with an aeration energy model (Batch 013: 11 OWQ truths accepted, the oxygen model approved for scenario use, still a candidate); water temperature bands for tilapia, lettuce and basil, heating, cooling and measurement (Batch 014); warm-water lettuce counter-measures and temperature-logger prices for NL and India (Batch 015, prices approved for scenario use); and the Location Factors hub (Bengaluru's 920 m altitude adds about 4% to mid basil cost per kg, scenario estimate, not validated).
- **Checks:** on `38a76b0`: tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** basil root-zone temperature (no data found), re-calibrating the 25 unclassified GRADE downgrades, UQ-017 and UQ-019 to UQ-022, basil unchecked out of sample, the phreeqc.dat check, India GST rates, NL fingerling and feed quotes, Karnataka fixed electricity charge, every model still a candidate, and the Telangana rates gap.

### save-point-011 (2026-12-02)

- **Commit:** `198ec23` on `main` (merge of PR #61), after PRs #55 to #61.
- **What it holds:** the Obsidian restructure (approval batches in `Project/Approvals/`, generated Component Catalog, Species and Markets pages, glossary, topic folders, reviewed tags on all 138 truths, 33 concepts, truths hidden in the global graph, Vault Structure Decisions record, Knowledge Coverage note), `.obsidian/` untracked with shared defaults in `obsidian-defaults/`, and Approval Batch 012: a GRADE certainty on every truth (40 high, 74 moderate, 24 low; 25 downgrade reasons still unclassified) and ranks on three duplicate pairs. No simulation values changed.
- **Checks:** on `198ec23`: tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, all five vault exporters nothing to write, no conflict markers.
- **Open at this point:** re-calibrate the GRADE downgrades (25 unclassified), UQ-017, UQ-019 to UQ-022, basil unchecked out of sample, the phreeqc.dat check, India GST rates, NL fingerling and feed quotes, Karnataka fixed electricity charge, every model still a candidate, and the Telangana rates gap.

### save-point-010 (2026-12-02)

- **Commit:** the merge of PR #54 on `main`, after PRs #50 to #54.
- **What it holds:** reliability fields on the 47 oldest truths, generated Source Register and open-questions log (Batch 009; CORE_0012 and WARN_0001 back to candidate); the Batch 010 tilapia growth model (cool water lowers appetite, upkeep first, marginal FCR 1.5, approved for scenario use, still a candidate model; FISH_0012 accepted); held-out farms with Batch 011 scoring choices (held out 3 of 4 within 25%, tuned against 13 of 16, scenario estimate, not validated).
- **Checks:** tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, both vault exports nothing to write, no conflict markers.
- **Open at this point:** UQ-017, UQ-019, UQ-020, UQ-021 (appetite in cool water), UQ-022 (crowding and low oxygen), basil unchecked out of sample, the phreeqc.dat check, India GST rates, NL fingerling and feed quotes, Karnataka fixed electricity charge, every model still a candidate, and the Telangana rates gap.

### save-point-009 (2026-12-01)

- **Commit:** `29f6742` on `main` (merge of PR #48), after PRs #46, #47 and #48.
- **What it holds:** Batch 008 approvals as defaults (Karnataka LT-5 electricity ₹4.40 to ₹5.20/kWh, a Karnataka-only Bengaluru water slot ₹60 to ₹99/kL, the Dutch BTW rate list), a VAT/GST tag on every price with cost per kg shown with and without VAT, and the first held-out validation (Subramanian 2025, UAE: 3 of 6 metrics within 25%, UQ-020). Karnataka cost per kg 134 / 158 / 187 Rs (scenario estimate, not validated).
- **Checks:** on `29f6742`: tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, vault export dry run 0 to write.
- **Open at this point:** UQ-017 and UQ-020 (FCR at high ration and temperature), UQ-019, the phreeqc.dat check, India GST rates not recorded, NL fingerling and feed quotes, Karnataka fixed electricity charge, India fingerlings still a candidate, the truths export wording, every model still a candidate, and the Telangana rates gap.

### save-point-008 (2026-12-01)

- **Commit:** `897df17` on `main` (merge of PR #45), after PRs #43, #44 and #45. Tag verified on GitHub.
- **What it holds:** grow lights in the configurator and `lighting_sweep.py` (lamp photons counted like sunlight, labelled), and the light-loss factor 0.86 to 0.91 (SLM_0005, approved for scenario use, still low confidence and single source).
- **Checks:** tests OK, `check_mvp_integrity.py --quick` PASS, runtime sync dry run no changes, vault export dry run 0 to write.
- **Open at this point:** the truths export labels approved-but-provisional truths "Not yet approved" (wording fix), UQ-017, UQ-019, the phreeqc.dat check, every model still a candidate, and the Telangana rates gap.

### save-point-007 (2026-11-30)

- **Commit:** `a38d036` on `main` (merge of PR #42), after PRs #39 to #42. Tag verified on GitHub.
- **What it holds:** cost sensitivity (top 10 drivers, NL and Karnataka), the site models connected to the configurator, and the Batch 007 record.
- **Checks:** on the PR head: tests, `check_mvp_integrity.py --quick`, the runtime sync dry run and the vault export dry run.
- **Open at this point:** UQ-017, UQ-019 (which also holds the pH base range), the phreeqc.dat check on the carbonate constants, Karnataka light-limited yield (no Bengaluru radiation data), every model still a candidate, and the Telangana rates gap.

### save-point-006 (2026-11-26)

- **Commit:** the merge commit of this PR (Batch 006 record) on `main`, after PRs #36 and #37.
- **What it holds:** the Batch 005 and 006 records, the opt-in carbonate alkalinity buffer (candidate), the pH-free validation run (reported, not scored), and the project files and source PDFs filed in the repo.
- **Checks:** on the PR head: tests, `check_mvp_integrity.py --quick`, the runtime sync dry run and the vault export dry run.
- **Open at this point:** checking the carbonate constants against phreeqc.dat, UQ-017, UQ-019, every model still a candidate, and the Telangana rates gap.

### save-point-005 (2026-11-26)

- **Tag note:** `save-point-005` was pushed on `ee43d55`, before PR #36 brought in the Batch 005 record.

- **Commit:** the merge commit of PR #35 on `main`. PR #35 carries PR #34 and records Approval Batch 005.
- **What it holds:** validation round 3: pH held at the published value in validation runs and the approved scoring choices. 0 of 10 scored metrics fail, and 3 more are reported but not scored. This is not validation.
- **Checks:** on the PR head: tests, `check_mvp_integrity.py --quick`, the runtime sync dry run and the vault export dry run.
- **Open at this point:** UQ-017 (Khater FCR), UQ-018 (no pH buffer in the model), Knaus basil passes narrowly (−24%), every model is still a candidate, and the Telangana rates are a gap.

### save-point-004 (2026-11-26)

- **Commit:** the merge commit of PR #33 on `main`. PR #33 carries PRs #31 and #32 and records Approval Batch 004.
- **What it holds:** the basil density and light fixes, gravel beds counted as media volume, and the three component checkpoints (P1 gaps, the missing categories, NL and India prices on every part). The tracker is at 16 of 16.
- **Checks:** on the PR head: 244 tests, `check_mvp_integrity.py --quick`, the runtime sync dry run and the vault export dry run.
- **Open at this point:** every model is still a candidate. The published-farm validation is not passed. Telangana state rates are a gap, and fish handling has no priced part.

### save-point-003 (2026-11-26)

- **Commit:** the merge commit of PR #28 on `main`. PR #28 carries PRs #29 and #30 and records Approval Batches 002 and 003.
- **What it holds:** heating and climate, fish growth and feed, the published-farm validation check (6 of 12 metrics still more than 25% off), component swaps with a trade-off report, and market tags on every price. The tracker is at 13 of 16.
- **Checks:** on the PR head: tests, `check_mvp_integrity.py --quick`, runtime sync dry run, vault export dry run (see the PR).
- **Open at this point:** UQ-015 (gravel-bed N balance), basil yield vs light at low DLI, 14 market-tag flags, the 3 component checkpoints, and all models are still candidates.

### save-point-002 (2026-11-26)

- **Tag note:** `save-point-002` was pushed on `1e486a8` (main after PR #27), before PR #28 merged. That commit is green, but it doesn't have the Batch 002 approvals.

- **Commit:** the merge commit of PR #28 on `main`, after PRs #20 to #28 and Approval Batch 002.
- **What it holds:**
  - Nitrate sinks: water exchange (approved) and a calibrated residual loss (candidate). Nitrate holds near 43 mg/L at the UVI feed ratio.
  - The P1 equipment research (51 candidates, 12 approved for scenario use) and the MIDH 2025 India structure norms.
  - The Simulation Progress Tracker (6 of 16 checkpoints).
- **Checks:** to be confirmed on the merge commit: tests, `check_mvp_integrity.py --quick`, runtime sync dry run and vault export dry run.
- **Open at this point:** the residual nitrate loss and 39 equipment values stay candidates; heating, fish growth and validation are not modelled; state subsidy top-ups are not read.

### save-point-001 (2026-11-25)

- **Commit:** `07ce825` on `main`, after PRs #1 to #19 and Approval Batch 001.
- **What it holds:**
  - Basil grown to a 28-day harvest, calibrated to UVI.
  - A candidate biofilm nitrification model and growth-based basil nitrate uptake.
  - Basil aquaponic pH scoring (evidenced edges accepted).
  - The basil gross revenue range, now with approved inputs.
  - The unit design comparison for the Netherlands and the Indian states.
  - The component catalog and cost-per-kg configurator.
  - The local runner (`run.bat`).
  - Obsidian truths with reliability fields, and the Gatekeeper rules.
- **Checks:** 189 tests OK. `check_mvp_integrity.py --full` PASS, protected paths clean. Runtime sync dry run: no changes. Vault export dry run: 0 to write, 0 stale.
- **Open at this point:**
  - Batch 002 items: TN, AP and TG basil prices, the all-India band, the sensitivity locations, the NL lettuce price, the EPS/XPS raft lives and two conflicting design rules.
  - 13 older truths have no reliability record yet.
  - The nitrate balance has no sinks besides plant uptake, so it runs to about 161 to 180 mg/L at the UVI feed ratio.
  - Standing biomass is still a placeholder.
  - Fish revenue, heating, CAPEX and logistics are not in the cost lines.

## Related Notes

- [[Project/Feasibility Register|Feasibility Register]]
- [[Project/Decisions Log|Decisions Log]]
