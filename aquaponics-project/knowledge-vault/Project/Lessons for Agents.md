# Lessons for Agents

Process mistakes that happened in this project, and the fix for each. Written by hand. Newest first.

**Every thread reads this note at the start of a session.** At the end of a session, add each new process mistake and its fix. This rule is in `AGENTS.md` sections 0A and 6A.

## 2026-12-08: Ask the user for one merge and one approval a day

- **Mistake:** PRs and approval lists reached Ajit several times a day (PRs #140, #142, #150 and their lists on 2026-12-06 to 2026-12-08). Approval lists also changed after he saw them (Batch 054 A7-A9 came after his reply).
- **Fix:** Ajit's rule (2026-12-08): one combined PR a day and one fixed approval list a day. Threads report ready PRs to the Gatekeeper. The Gatekeeper folds them and sends one list at 17:00 Europe/Amsterdam. Items that arrive after the list wait for the next day. See `AGENTS.md` section 8.

This note is for process mistakes: git, PRs, naming, approvals and vault workflow. Model and evidence findings go in the [[Learnings/Simulation Findings Log|Simulation Findings Log]]. Choices go in the [[Project/Decisions Log|Decisions Log]].

## Format

Each lesson has four lines:

- **What happened:** the mistake, in one or two sentences.
- **Why:** the cause.
- **Fix:** what to do from now on. Write it as instructions.
- **Check:** how to confirm the fix worked.

---

## 2026-12-10: Ask the web-fetch tool for the title line before you cite a PDF

- **What happened:** a web-fetch summary of a ULiège PDF named Goddek et al. (2018) but quoted aerobic-reactor results (47 % TS, 78 % COD) that seem to come from a different Delaide paper. A second fetch for the title and abstract showed the mismatch, and the numbers were dropped.
- **Why:** repository file names and the tool's summary can belong to different papers; the small model fills gaps from other text.
- **Fix:** before you cite a PDF, ask the tool to print the title, author and journal lines verbatim. Use only numbers that the abstract or a quoted sentence of that paper gives.
- **Check:** each truth's `source_id` matches the title line, and its confidence reason names the read method.

## 2026-12-10: Check what CI installs before you pick a file format

- **What happened:** the ontology files are `.yaml`, and the first plan was to read them with PyYAML. CI (`.github/workflows/tests.yml`) installs no packages, and the MVP path uses the standard library only. The check was made before any code was written.
- **Why:** the file extension suggested the parser; the CI setup was not read first.
- **Fix:** before you add a file format or a parser, read the CI workflow and `requirements.txt`. If a package is not installed in CI, use a standard-library format (the ontology uses a JSON body, which is valid YAML 1.2).
- **Check:** `python -m unittest tests.test_ontology` passes in a fresh Python with no packages.

## 2026-12-09: Search for an existing card before you add one

- **What happened:** a new problem card `stocking_shock` was added to `data/game/problem_guide_v0.json`. A card with the same id and subject already existed. The guide tests did not check for unique ids, so the duplicate passed and was pushed in PR #155. It was found and merged into the old card in the next commit.
- **Why:** the new card was written from the research, without a search of the guide by id and subject first.
- **Fix:** before you add a card, search the guide for the id and for key words of its title. Extend the existing card when the subject is the same.
- **Check:** `tests/test_harvest_rhythm.py` fails on a duplicate `problem_id`.

## 2026-12-09: Do not rewrite a hand-formatted JSON file with json.dumps

- **What happened:** two cards were added to `data/game/problem_guide_v0.json` by loading and dumping the whole file. The dump reformatted many untouched lines (inline `{"feed": 0.5}` became 3 lines), so the diff touched unrelated cards. It was caught in the diff and redone before the commit.
- **Why:** the file keeps some short objects on one line; `json.dumps` with an indent cannot keep that.
- **Fix:** add entries by text insertion at the end of the list, then check that the file still parses. Do not dump the whole file again.
- **Check:** `git diff --stat` on the file shows only added lines.

## 2026-12-08: Look for a newer version of a rule before you record it

- **What happened:** the first copy of the India tilapia guidelines that was read set a 1.0 acre minimum farm size. A second copy on the same site was the April 2020 revision, which says "Farms of any size are allowed".
- **Why:** search returned two versions of one guideline, and the first had no date.
- **Fix:** for every legal or official rule, find the issue date and look for a later revision before you record it. Record the version you use and name the one it replaces.
- **Check:** each register row names a dated source; superseded versions are listed as such in `sources`.

## 2026-12-08: Read the full text before you describe a lead

- **What happened:** the quick leads list was written from abstracts. The full-text reads found five wrong points: a wrong year, trials called side by side that ran in different seasons, a figure credit taken as a source, and a crop that was not in the trial.
- **Why:** a leads list was treated as a summary, and abstract wording was copied as fact.
- **Fix:** label every abstract-only value "abstract only". Before a lead becomes a truth or a recommendation, read the full text and record the read method.
- **Check:** each truth's confidence reason names the read method.

## 2026-12-08: Check which thread owns each item in a cited message

- **What happened:** a cited message from Ajit had two asks. Item 1 ("make sure there is sequencing") belonged to the timeline thread. The scan thread read it as its own ask and called its follow-up order "sequencing".
- **Why:** the thread brief cited the whole message and did not say which item went to which thread.
- **Fix:** when a cited message has more than one ask, check project memory or ask the coordinator which thread owns each item. Work only on your own item.
- **Check:** the reply names only the asks that the thread owns.

## 2026-12-08: The session URL mix-up happened again

- **What happened:** the first cycle timeline commit carried the coordinator's session id, not this thread's. The check from the 2026-12-05 lesson caught it before the push, and the commit was amended.
- **Why:** the attribution lines were typed from memory again. The coordinator's session id also appears in the thread brief, so it is easy to pick up.
- **Fix:** write the commit message in a file. Copy the two attribution lines into it from the attribution note, not from the brief.
- **Check:** `git log -1 --format=%B | tail -2` shows the session URL from the attribution note.

## 2026-12-08: Claim the approval batch number with the coordinator at the start

- **What happened:** two threads started on the same morning (cycle timeline, Asia and Africa scan). Both could take the next free number, Batch 054.
- **Why:** each thread finds the next number by reading the Approvals folder on its own branch. Open PRs on other branches hold numbers that the folder on main does not show.
- **Fix:** list the batch numbers on all open branches (`git ls-tree` per branch). Tell the coordinator the number you take before you write files.
- **Check:** no two open PRs add the same `Approval Batch NNN.md`.

## 2026-12-07: Re-ask the web-fetch tool for a quote before you use a number from its summary

- **What happened:** the first web-fetch summary of the Hawaii farm PDF gave a 0.4 lb lettuce head weight inside its own arithmetic, not as a quote. A second fetch was needed to confirm that the paper states it.
- **Why:** the web-fetch tool answers through a small model. It can mix the source's numbers with its own sums.
- **Fix:** before a number from a web-fetch summary goes into a truth, ask the tool for the exact sentence. Label every sum you make "our arithmetic".
- **Check:** each truth statement quotes the source; derived values in the model `basis` say "our arithmetic".

## 2026-12-07: Use only real source ids in corroboration lists

- **What happened:** the first draft of the disease truths listed made-up corroboration ids such as `owq_0038_sources` and `fao_tilapia_fact_sheet`. They were replaced with the real ids (`rodkhum_2011_thai_j_vet_med_41`, `fao_nile_tilapia_fact_sheet_rakocy`) before the commit.
- **Why:** the ids were typed from memory of the truth, not read from the truth's `source_metadata.source_id`.
- **Fix:** when an existing truth corroborates a new truth, copy that truth's `source_id` from canon. Look it up first (`grep -rn '"fact_id": "OWQ_0038"' -A30 data/knowledge/atomic_facts`).
- **Check:** every id in `review_metadata.corroboration.source_ids` is the `source_id` of a truth in canon, or of a source named in the research report.

## 2026-12-06: Search the candidate catalog files for parts, not only components_v0.json

- **What happened:** the power cut thread first found only four backup parts in `data/catalog/components_v0.json`, with no battery. The priced LiFePO4 batteries, the Victron inverter and the Luminous combos were in `data/catalog/candidates_batch_002_v0.jsonl`.
- **Why:** only part of each candidate batch is promoted to `components_v0.json`. The rest stays in the batch file with its price and source.
- **Fix:** before you call a part a gap, search `data/catalog/*.jsonl` and `components_v0.json` by category or name (`grep -il battery data/catalog/*`). Read prices from the file that holds them; do not copy them.
- **Check:** the model names the catalog file and component id for every price it uses (`power_cut_models.json` backup options).

## 2026-12-06: Ask the user to save a blocked PDF in an approved folder

- **What happened:** the FAO TP 589 PDF was blocked from the cloud container. In the browser pane it opened, but the pane gave no text, did not change pages by URL, and would not take clicks. Loading pdf.js from a CDN into the page was refused by the safety classifier.
- **Why:** the browser pane shows PDFs in a built-in viewer with no text layer for the tools. Running remote code in a page is treated as a risk.
- **Fix:** ask the user to save the PDF in an approved folder (for example `data/sources/research_reports/raw/`). Then stage it with the device file tools and read it with `pdftotext`. Do not commit a large PDF; cite its link and page numbers.
- **Check:** each checked truth has a `pdf_check` block with the pages, and the report names the method.

## 2026-12-06: Merge main before you open a PR when another PR merged

- **What happened:** PR #137 merged Batches 043-047 while this branch was open. The merge gave conflicts in 10 files, mostly generated vault notes and one canon file.
- **Why:** both branches edited the same truth files and regenerated the same notes.
- **Fix:** keep your canon edits as a script. When main moves, restart the branch from main, run the script again, re-apply the hand-written note edits, and run the exporters. Do not hand-merge generated notes.
- **Check:** `git diff origin/main --stat` shows only your own changes after the exporters run.

## 2026-12-06: Quote a file path with spaces in a shell redirect

- **What happened:** `cat > /mnt/project-files/raft-beds/Raft bed plan.md` wrote an empty file named `Raft` in the shared folder. The shell split the path at the spaces.
- **Why:** the path in the redirect was not in quotes.
- **Fix:** put every path that has spaces in double quotes. For a new file in the shared folder, use the Write tool instead of a heredoc.
- **Check:** `ls` the folder after the write. Only the file you meant to write is there.


## 2026-12-07: Run the mature state through a new pass rule before you fit to it

- **What happened:** the first "ready" rule for the biofilter start-up asked for TAN at 1 mg/L or less at the full feed. The fit never converged: the mature starter unit itself runs near 1.5 mg/L TAN in the existing model, so no growth rate could pass the rule.
- **Why:** the rule came from a guide's action level, and was not checked against the model's own mature steady state.
- **Fix:** before you fit or bisect on a new pass/fail rule, run the mature (fully grown) case through it. If the mature case fails, change the rule or say why the model differs from the source.
- **Check:** the model file states the mature value next to the rule (`biofilter_startup_models.json`, action_levels.tan_mg_l).

## 2026-12-06: Try the web-fetch tool when curl is blocked

- **What happened:** `curl` could not download the Huisman carp thesis from `edepot.wur.nl`: the proxy refused the host. The web-fetch tool read the same PDF.
- **Why:** the container proxy and the web-fetch tool use different network paths.
- **Fix:** when the proxy refuses a host, read the page with the web-fetch tool before you call the source a gap. Record the method in the research report.
- **Check:** the source table in the report names the method for each source.

## 2026-12-06: Probe a model's response before you define a search rule on it

- **What happened:** the plan defined the nitrogen check as "the largest area where the mean nitrate score stays at 0.9". The first run found no such area. The raft is also the biofilter, so a small area made ammonia build up, and the score did not rise as the area fell.
- **Why:** the search rule was written from the plan, before the score was run over a range of areas.
- **Fix:** before you build a solver or a bisection on a model output, run the output over 5-7 input values. Check that it moves in one direction. If it does not, search for a window between two limits.
- **Check:** the run file or test shows the probe values next to the rule (planting schedule thread: areas 4-30 m², nitrate score and TAN).

## 2026-12-06: Use the browser pane for J-Stage and KoreaScience PDFs

- **What happened:** the full texts of two tilapia oxygen papers could not be read. J-Stage blocked the web-fetch tool (robots.txt), and the proxy refused koreascience.or.kr. The day and night oxygen values stayed a gap.
- **Why:** these hosts block automated readers.
- **Fix:** read `jstage.jst.go.jp` and `koreascience.or.kr` PDFs through the user's built-in browser pane. Until then, use the abstract and label the truth "read from abstract only".
- **Check:** the truth's `source_gate_reason` names how the source was read.

## 2026-12-05: Paste the commit attribution lines, do not retype them

- **What happened:** the first fish deaths commit carried a wrong Claude-Session URL. The id was retyped from memory and mixed with the coordinator's session id. It was amended before the push.
- **Why:** the attribution lines were typed by hand, not copied from the system note.
- **Fix:** copy the Co-Authored-By and Claude-Session lines exactly from the attribution note. Check the commit message before you push.
- **Check:** `git log -1 --format=%B | tail -2` shows the session URL from the note.

## 2026-12-05: Check which end of a range the code reads before you sweep it

- **What happened:** the first sensitivity run showed the density limit (10-20 kg/m³) as a 104 % cost swing. The year run reads the high end (20) and the stocking size reads the low end (50 g), so the base sat at one end and the whole swing went one way.
- **Why:** a `{low, high}` block in canon is not always used at its middle. Each reader picks the end it needs.
- **Fix:** before you sweep a `{low, high}` block, find the line that reads it (`grep -rn "<key>" src scripts`). Say in the result which end the base case uses.
- **Check:** the Sensitivity Ranking note states the base end for each top value that is a `{low, high}` block.

## 2026-12-05: Read official GST rates from the GST Council press release

- **What happened:** the West Bengal consolidated GST rate chart could not be read. The web-fetch tool hit a robots.txt error, and curl got a proxy 403.
- **Why:** the state tax site blocks automated access.
- **Fix:** for India GST rates, read the GST Council or PIB press release first (gstcouncil.gov.in). Use a Tier 3 rate list only for rates the press release does not change, and label it Tier 3.
- **Check:** each GST rate in the catalog names its source id and tier.

## 2026-12-05: Use the browser pane for NFDB and Vikaspedia pages

- **What happened:** the web-fetch tool could not read the NFDB carp Package of Practices PDF (robots.txt error) or the Vikaspedia carp page (it returned only the page metadata, not the body). The carp tank practice stayed a gap.
- **Why:** these sites block or script-load content for automated fetchers.
- **Fix:** read `nfdb.gov.in` and `vikaspedia.in` pages through the user's built-in browser pane, as for the NFDB price PDFs. Do not report a page as empty when only its metadata came back.
- **Check:** the source entry in the research report names the method used to read it.

## 2026-12-05: Edit hand-formatted JSON as text, not with json.dumps

- **What happened:** a script loaded `data/game/farm_game_v0.json`, added one option and one card, and wrote the file back with `json.dumps`. The diff showed 465 changed lines for an 11-line change.
- **Why:** the file is formatted by hand (one item per line). `json.dumps` rewrites every line in its own layout.
- **Fix:** for a hand-formatted JSON file, insert the new text with a string replace at a unique anchor. Then load the file with `json.loads` to check that it still parses.
- **Check:** `git diff --stat` shows only the lines you meant to add.

## 2026-12-04: Drive the farm game test through its buttons

- **What happened:** a Playwright check of the farm game set `tab` and `pending` with `page.evaluate`. Nothing changed, and then `pending` was "not defined".
- **Why:** the page keeps its game state inside a `{ ... }` block, so `page.evaluate` cannot reach it. A plain assignment only made a new global.
- **Fix:** in a browser check of the game, click the real controls (`button[data-tab=...]`, `button[data-act=...]`, `#next`). Read results from the page text.
- **Check:** the motors check (2026-12-04) set "Off at night", stepped two days and read the do_low card from `#toast`.
## 2026-12-04: Run the vault exporters before the full test run

- **What happened:** the full test run failed in `tests/test_export_hubs_to_vault.py` after new truths were added. The hub notes linked to truth notes that the exporter had not written yet.
- **Why:** the new truths were tagged, but `src/export_truths_to_vault.py` had not run.
- **Fix:** after you add truths, run `src/truth_tags.py --fill` and the five exporters (AGENTS.md 6A). Then run the full test suite.
- **Check:** `python -m unittest tests.test_export_hubs_to_vault` passes.

## 2026-12-04: Copy source ids from the truths you cite

- **What happened:** two new truths listed corroboration source ids typed from memory (`kvafsu_hebbal_rate_list_2020`, `uvi_aquaponic_system_design`). The truths they meant use `kvafsu_fric_hebbal_2020` and `uvi_ista6_rakocy_2004`. No test caught it.
- **Why:** the ids were guessed from the source name, not read from the cited truth.
- **Fix:** when a corroboration names another truth's source, read that truth's `source_metadata.source_id` and copy it.
- **Check:** every id in `review_metadata.corroboration.source_ids` of the new truths appears as a `source_id` in `data/knowledge/atomic_facts/` or in `data/catalog/`.

## 2026-12-04: Check a new artifact in the real viewer before you call it ready

- **What happened:** the farm game page loaded Pyodide from the web. In Ajit's viewer the engine never started, although the headless test passed.
- **Why:** the artifact viewer lets a page load scripts from the CDN, but its `connect-src` allows fetches only from the page's own files. Pyodide fetches its wasm and standard library, so the fetch was blocked. The headless test had no such policy.
- **Fix:** check every new artifact with the artifact-emulator skill before you report it. Ship large libraries that fetch their own files as artifact files. The host refuses `.zip` files, so send an archive as base64 text and decode it to a blob URL in the page.
- **Check:** the emulator run shows "Engine ready" and no console errors (bot run 2026-12-04: 216 picks, 3 starts, 30-day run).

## 2026-12-04: Read the game design note before you plan a UI

- **What happened:** the first configurator plan was a static picker with a results table. Ajit rejected it twice: he wanted a farm that grows over time, then a character who moves and decides, with a day/night clock.
- **Why:** the plan came from the thread brief only. The vault already had the idea in `Project/Game Design Proposal.md` (core play loop, day stepper, problems with countermeasures).
- **Fix:** before you plan any configurator, dashboard or game work, read `Project/Game Design Proposal.md` and the Decisions Log. Build the plan on the play loop there.
- **Check:** the plan names the play-loop steps it covers and the ones it leaves for later.

## 2026-12-04: Test Pyodide pages with the npm package when the CDN is blocked

- **What happened:** the cloud container could not reach `cdn.jsdelivr.net`, so the game page could not load Python in a headless browser test.
- **Why:** the container's network policy blocks the CDN. The npm registry is open.
- **Fix:** run `npm pack pyodide@<version>` and unpack it. In Playwright, route the CDN URLs to those files. Compare the browser run with a Python run of the same days.
- **Check:** the browser and Python results are identical (3 starts x 30 days in the farm game check).

## 2026-12-04: Check every reader of a value when a decision "keeps the default"

- **What happened:** the UQ-019 brief said the decision kept the current default (returns 0). The daily model did use 0, but the configurator took the midpoint of 11-210 g, which credits about half the returns.
- **Why:** the default lives in two places: the daily model's return terms and the catalog range the configurator reads.
- **Fix:** before you record a decision on a parameter, search for every reader (`grep -rn "<parameter or ticket id>" scripts src runs`). Make each reader follow the decision, or say why not.
- **Check:** the low, mid and high cases of each reader match the decision; `tests/test_configure_system.py` checks the pH base mid.

## 2026-12-04: Read blocked Indian government PDFs through the browser pane

- **What happened:** the NFDB fish price PDFs (`nfdb.gov.in`, `fmpisnfdb.in`) and several Indian price sites failed from the cloud container (proxy 403) and from the web-fetch tool. An earlier price thread left the official tilapia series unread for this reason.
- **Why:** the container's network policy blocks these hosts. The PDFs hold charts, so a plain text fetch also loses the labels.
- **Fix:** open the site in the user's built-in browser pane. Load pdf.js from a CDN in the page and read the PDF text there. Record chart values as "read by order" when bars and labels are only paired by position.
- **Check:** the source entry notes how it was read (see `nfdb_fmpis_weekly_2025_03_24` in `data/catalog/components_v0.json`).

## 2026-12-04: Add a new run block to the run-file test

- **What happened:** a new run file with a `break_even_view` block failed `tests/test_run_local.py`. The test lists every known block by name.
- **Why:** `run.py` got the new block, but the test's list did not.
- **Fix:** when you add a block to `run.py`, search the tests for the block list (`grep -n "decoupled_daily_check" tests/`) and add the new block there.
- **Check:** `python -m unittest tests.test_run_local` passes with the new run file.

## 2026-12-04: Check that each new wikilink opens a note

- **What happened:** a new Simulation Findings Log entry linked `[[Project/Approval Batch 034]]`. The note is in `Project/Approvals/`, so the link was broken. A manual check found it before the commit.
- **Why:** the path was typed by hand. No test reads the links in hand-written notes.
- **Fix:** after you edit hand-written notes, check that every `[[path]]` in them names an existing `.md` file under `knowledge-vault/`.
- **Check:** a short script that lists links with no matching file prints nothing.

## 2026-12-04: Write the current batch number in a new truth's certainty basis

- **What happened:** the water-balance PR (#101, Batch 030) and the climate PR (#104, Batch 031) gave their new truths the certainty basis "(candidate, Batch 029)". The Gatekeeper corrected both labels when it recorded the approvals.
- **Why:** the new truths were copied from a Batch 029 truth, and the basis text was not changed.
- **Fix:** when you copy a truth as a template, change every batch reference in it: `approval_batch` and the text in `certainty.basis`.
- **Check:** `grep -n "Batch 0" data/knowledge/atomic_facts/<file>.json` shows only the new batch number on the new truths.

## 2026-12-03: Commit canon before you read the integrity check

- **What happened:** `check_mvp_integrity.py --quick` failed with "protected path diff is non-empty" after a canon fact file was edited. The code and tests were correct.
- **Why:** the check fails on any uncommitted change under `data/knowledge/**`. A new, untracked file does not trigger it, so the first run on the same work passed.
- **Fix:** commit the canon change on its branch first. Then run the integrity check. Do not treat this failure as a model problem.
- **Check:** the check shows PASS on the committed branch head.

## 2026-12-03: Re-run the generated result after you edit its input

- **What happened:** `data/simulation/results/published_system_validation.json` on `main` still had the old UQ-023 text. An earlier PR changed the observations file but did not re-run the validation script. The base-dose PR picked up the change as an unrelated diff.
- **Why:** the observations file is the input, and the results file is generated from it. Only the input was edited.
- **Fix:** after you edit `data/knowledge/validation/published_system_observations.json`, run `python scripts/validate_published_systems.py` and commit the results file in the same PR.
- **Check:** a fresh run of the script on `main` gives no diff in the results file.

## 2026-12-03: Do not use a real species as the "missing data" case in a test

- **What happened:** two tests used lettuce as the example of a species with no coupled pH scoring and no N uptake model. When lettuce got both, the tests failed, although the code was correct.
- **Why:** the tests depended on a gap in real canon. Filling the gap is normal work, so the tests were bound to break.
- **Fix:** in a test for "no data", copy a real profile and remove the field, or build a small fake profile. Do not rely on a gap in a real species.
- **Check:** `tests/test_nitrification_model.py` removes the field from a copy of the lettuce profile and passes with the new lettuce canon.

## 2026-12-03: Check what a trust mark says when a model is missing

- **What happened:** the farm snapshot marked the lettuce density and light factors as "modelled", but lettuce has no density or light model. The engine returned a fixed 1.0.
- **Why:** the snapshot marks a reading "modelled" unless its basis text contains "placeholder". The no-model basis did not.
- **Fix:** when a model returns a fixed stand-in value, put "placeholder" in its basis text. Check the snapshot of a crop that lacks the model, not only of basil.
- **Check:** the lettuce snapshot shows the density and light factors as placeholders (`tests/test_lettuce_crop_cycle.py`).

## 2026-12-03: Test a new output with every optional model switched on

- **What happened:** the farm day snapshot schema rejected the `base_dose_g_total` reading, which is an object. The snapshot tests passed anyway, and the bug showed only when the pH swing work ran a scenario with the pH buffer on.
- **Why:** the tests ran only scenarios with the optional models off. No tracked scenario used the pH buffer.
- **Fix:** when you add an output or a schema, run it on at least one scenario that turns on every optional model. Add that scenario to the test.
- **Check:** the schema test validates the output of a scenario with the optional models on.

## 2026-12-03: Run `git ls-tree` with `--full-tree` from a subfolder

- **What happened:** a script read an old tag with `git ls-tree <ref>:<folder>` and found no files. The first change list showed every model and module as new.
- **Why:** the script ran from `aquaponics-project/`. `git ls-tree` filters its output by the current folder, so the listing was empty.
- **Fix:** add `--full-tree` to `git ls-tree` in scripts. Check a diff result against a known change before you trust it.
- **Check:** the save-point-014 to 015 diff lists only the new pH swing and decoupled-loop files.

## 2026-12-03: Keep the JSON indent when a script rewrites a canon file

- **What happened:** a script added four truths to `ph_buffer_facts.json` with a different indent. The diff showed about 1,700 changed lines for 200 new ones.
- **Why:** the script wrote the file with `indent=1`, but the file uses `indent=2`.
- **Fix:** before you write a JSON file from a script, read its indent from the first lines. Write with the same indent and `ensure_ascii=False`.
- **Check:** `git diff --stat` shows only added lines for an append.

## 2026-12-03: Check the result, not only the change

- **What happened:** the Operational Guidance note stayed empty after a fix. The fix added an explanation of the gap, but no truths. Ajit read the note and found it still empty.
- **Why:** only accepted truths showed in the note, and the fix did not add any truths. The agent checked that the change was made, not that the note had content.
- **Fix:** when you promise that a note will be filled, open the generated note after the export. Count the facts in it.
- **Check:** the note shows the expected number of facts on the PR head. Remind Ajit to close Obsidian and run `git pull`, because a local copy can be older than `main`.

## 2026-12-03: Close folded PRs as soon as they are bundled

- **What happened:** PR #78 was folded into PR #79, but #78 stayed open. Ajit merged #78 on its own, and #79 then needed an extra merge of `main`.
- **Why:** the folded PR was not closed, so it still looked ready to merge.
- **Fix:** when you fold a PR into a combined PR, close the folded PR at once. Add a comment that names the combined PR.
- **Check:** only the combined PR is open for that work.

## 2026-12-09: Insert into hand-formatted JSON; do not dump the whole file again

- **What happened:** adding rows to the legal register with `json.dump(indent=2)` rewrote the whole file. The diff showed about 1,000 changed lines for 10 new rows.
- **Why:** the register keeps short objects on one line by hand. A full dump changes that layout.
- **Fix:** read the file as text and insert the new items before the closing bracket of their section. Then load the file with `json.loads` to check it.
- **Check:** `git diff --stat` shows only added lines for the new items.

## 2026-12-03: Confirm a PR is open before you push to it

- **What happened:** approvals were pushed to a PR branch seconds after Ajit merged that PR. The new commits were not in the merge.
- **Why:** the agent did not check the PR state just before the push.
- **Fix:** read the PR state (`gh api repos/ajiteur/Aquaponics-Claude/pulls/<n>`) just before each push. If `merged` is true, restart the branch from the latest `main` and open a new PR.
- **Check:** the pushed commits show on an open PR or on `main`.

## 2026-12-02: Check the latest batch number on `main` before you name a batch

- **What happened:** two PRs both used "Approval Batch 016". One PR had to rename its batch to 017.
- **Why:** two threads picked the next number at the same time, from their own branch.
- **Fix:** before you name a batch, read `knowledge-vault/Project/Approvals/` on the latest `main` and on every open PR. Take the next free number. If another thread may use the same number, ask the coordinator.
- **Check:** no other open PR or `main` has a batch with the same number.

## 2026-12-02: Search for conflict markers before every merge

- **What happened:** PR #51 merged with conflict markers in the Decisions Log. PR #53 removed them.
- **Why:** a merge of `main` into the PR branch left the markers. The review skipped the marker search, and the tests do not read hand-written notes.
- **Fix:** before you ask for a merge, search the PR head for conflict markers: `git grep -nE '^(<<<<<<<|=======|>>>>>>>)( |$)'`. Remove each one and keep the correct text.
- **Check:** the search finds no lines.

## Reported 2026-12-03: Verify the commit before you tag a save point

- **What happened:** a save-point tag landed on an old commit. Ajit's local `main` had not updated.
- **Why:** local vault edits (from Obsidian) blocked `git pull`, so the pull failed and local `main` stayed old. The tag was made on that old commit.
- **Fix:** run `git stash`, then `git pull`. Then compare the local `main` commit with the `main` commit on GitHub before you tag. After the tag, run `git stash pop` if the local edits are still needed.
- **Check:** `git rev-parse save-point-NNN^{commit}` gives the same commit as `main` on GitHub.

## 2026-12-08: Install Better BibTeX before a BibTeX import into Zotero

- **What happened:** the first Zotero import lost the repo source ids. Better BibTeX, installed after the import, made new keys such as `AlabamaCooperativeExtension`.
- **Why:** only the Better BibTeX importer keeps the keys from a `.bib` file.
- **Fix:** install Better BibTeX first. If the keys are already wrong, delete the collection and its items, empty the trash, and import again.
- **Check:** an item's Citation Key is its repo `source_id`.

## 2026-12-09: Check a new model against data it was not fitted on

- **Mistake:** the first carp growth model used the FAO pond parameters as they were. It grew carp about twice as fast as tank trials (2 % a day against 0.8-1.5 %).
- **Fix:** fit any free factor to one data set, then check the model against a second, held-out data set. Record both errors with the model.
- **Mistake:** the year run stopped with a KeyError when a crop had no uptake-shape entry.
- **Fix:** when you add a species, run every run file unit that names it, not only the unit tests.

## 2026-12-09: Script and module with the same name; group shares

- **Mistake:** a new script put `scripts/` on `sys.path` to import `scripts/biofilter_startup.py`. That file has the same name as `src/biofilter_startup.py`, so one import hid the other.
- **Fix:** load another script with `importlib.util.spec_from_file_location` under a new module name, as `run.py` does. Keep `src/` alone on `sys.path`.
- **Mistake:** the first likelihood pass gave a card the class of a wider survey group (for example "fish disease" 69.5 % for Streptococcus alone).
- **Fix:** label a group share as an upper bound (`up_to_...`). Give a plain class only when the survey names the problem itself.

## Related Notes

- [[Project/Project|Project]]
- [[Project/Save Points|Save Points]]
- [[Project/Decisions Log|Decisions Log]]
