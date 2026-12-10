# Vault Structure Decisions

The record of every structural change to this vault and its exporters: what was done, why, what was rejected, what went wrong, and what to change later and when. Written by hand. Newest first.

**Before any structural change** (new folders, new note types, new tags or fields, exporter changes, graph settings), read this note and the [[Project/Decisions Log|Decisions Log]] first, so an old mistake or a rejected option isn't repeated. **After the change**, add an entry here in the same format. This rule is in `AGENTS.md` section 6A.

Value decisions (approvals, model choices) go in the [[Project/Decisions Log|Decisions Log]], not here.

## How the vault is built today

| Layer | Where | Made by | Holds |
|---|---|---|---|
| Canon | `data/knowledge/atomic_facts/*.json` | Hand, through reviewed PRs | The master copy. Every truth has a stable `fact_id` and a `contributes_to` field. |
| Topics | `Truths/<Topic>/<Topic>.md` | `src/export_truths_to_vault.py` | 10 topic hubs; each truth sits in the folder of its main topic. |
| Concepts | `Concepts/<Concept>.md` | `src/export_hubs_to_vault.py` | One note per question, with a table of its truths. |
| Truths | `Truths/<Topic>/<id> <title>.md` | `src/export_truths_to_vault.py` | One note per truth, with reliability fields and links to its topics, concepts, species and markets. |
| Cross-cuts | `Species/`, `Markets/` | `src/export_hubs_to_vault.py` | One hub per species and per market. |
| Ontology | `Ontology/`, `Ontology/Types/` | `src/export_ontology.py` | A hub with diagrams, one note per type, and the Species Template. Source: `data/knowledge/ontology/*.yaml`. |
| Catalog | `Components/` | `src/export_catalog_to_vault.py` | Parts and running prices per market. |
| Registers | `Sources/Source Register.md`, `Learnings/contradictions_log.md` | `src/export_registers_to_vault.py` | Sources and open questions. |
| Hand-written | `Home.md`, `Project/**`, `Inbox/**`, the Findings Log | People and Claude | Decisions, status, approvals, findings. |

Tags (from canon): `#topic/...`, `#concept/...`, `#species/...`, `#market/...`. Vocabularies live in `src/truth_tags.py`; `tests/test_truth_tags.py` fails on an unknown or missing tag.

---

## 2026-12-10: Ontology layer (types, links, species template, OWL copy)

**What was done**

- Filled the 7 empty files in `data/knowledge/ontology/` and added `knowledge.yaml`: 95 types and 87 relations. Each type names where its records live and which concepts it maps to.
- Added a species template (card and run fields) and GBIF ids for 17 species.
- `src/ontology.py` checks the ontology against the data. `src/export_ontology.py` writes an OWL (Turtle) copy and the `Ontology/` notes. `tests/test_ontology.py` fails on a stale note, an unknown concept or type, a missing record field, or a catalog species without its card fields.

**Why:** Ajit asked for an ontology before many species go in (2026-12-10). He chose option C: Obsidian as the readable front end, YAML and OWL as the back end for agents, fewer tokens per decision.

**Alternatives rejected:** B (one note, not enforced). A without OWL was the recommendation; Ajit chose C.

**Mistakes avoided:** CI installs no packages, so PyYAML is not there. The files hold a JSON body (valid YAML 1.2) instead of free YAML. `harvest_saleability.yaml` stays full YAML and is not read by the ontology code.

**Future suggestions and their triggers**

| Suggestion | Do it when | Why not now |
|---|---|---|
| Load the OWL copy into a triple store or reasoner | A tool needs queries across types (tool trigger T-database) | No tool reads it yet. |
| AGROVOC links for the remaining types | A type is shared with an outside dataset | 16 core types are linked; the rest have no outside user. |
| Split `Ontology/Types/` by file | The folder passes about 150 notes | 95 notes today. |

**Sources consulted:** GBIF species/match API and AGROVOC REST search (read 2026-12-10); W3C OWL 2 and SKOS vocabularies (general knowledge).

## 2026-12-08: Species Legal Status concept and a regulatory canon folder

**What was done:** one new concept in `src/truth_tags.py`: `species-legal-status` (Species Legal Status by Market, home topic System Basics), for LEG_0001-0011. A new canon folder `data/knowledge/regulatory/` holds the register `species_legal_status_v0.json`. The hand-written answer note is `Learnings/Species Legal Status.md`.

**Why:** eleven truths answer one question ("may this species be farmed in this market, and on which conditions?"). The register is canon that the break-even view and the configurator read, so it sits under `data/knowledge/`, not in `docs/`.

**Alternatives rejected:** a new topic "Regulation" (one concept does not justify a topic yet); putting legal rows in `species_sizing_v0.json` (that catalog is biology and sizing; legal status is per market and changes on a different clock); a vault-only list (the filter must read it).

**Mistakes made:** the first truth draft put `jurisdiction` and `activity` under `qualifiers`, which the tag test refuses; they moved to `context`.

**Future suggestions:** make "Regulation" a topic when a second legal concept appears (permits, food safety, water discharge). Trigger: three or more legal truths outside species status. Generate a register note in the vault from the JSON if the register passes about 30 rows.

**Sources consulted:** this note, the Decisions Log, `src/truth_tags.py`, `tests/test_truth_tags.py`.

## 2026-12-08: Zotero note and a Truths Table base

**What was done:** hand-written [[Project/Zotero|Zotero]] note, and `Project/Truths Table.base`, an Obsidian Bases table of every note tagged `truth` (status, confidence, tier, gate, `source_id`). The base reads the properties the truth exporter already writes, so no exporter changed.

**Why:** tool trigger T1 was met. Ajit wanted to cite Zotero items from Obsidian, and the truth `source_id` is the Zotero key.

**Alternatives rejected:** Dataview (a community plugin; Bases is built in and does the same here); an exporter that writes Zotero links into truth notes (more code; the `source_id` property is already enough).

**Mistakes made:** the first Zotero import lost the keys (see Lessons for Agents, 2026-12-08).

**Future suggestions:** show a Zotero link in truth notes. Trigger: Ajit cites from Zotero often. Fill the 172 sources with no citation text. Trigger: a source-cleanup pass.

**Sources consulted:** this note, the Decisions Log, [Obsidian Bases syntax](https://obsidian.md/help/bases/syntax).

## 2026-12-07: Fish Diseases and Parasites, and Plant Pests and Diseases concepts

**What was done:** two new concepts in `src/truth_tags.py`: `fish-diseases` (Fish Diseases and Parasites, home topic Fish Growth and Feed) and `plant-pests-diseases` (Plant Pests and Diseases, home topic Plants and Light). Truths DIS_0001-0018 in `data/knowledge/atomic_facts/disease_facts.json`; no fact-id prefix rule, because DIS truths are fish or plant and each truth's first topic picks its folder. The concepts were also added to older truths that answer the same question (OWQ_0038, OWQ_0042, OWQ_0046, OWQ_0055, NPRB_0001-0003, NCD_0008). Hand-written [[Learnings/Fish and Plant Diseases|Fish and Plant Diseases]].

**Why:** the trigger from the Fish Survival entry (three or more disease truths) is met: ten fish and eight plant truths, each side answering one question ("how do I spot it and what is a fish-safe fix").

**Alternatives rejected:** one shared "diseases" concept (fish and plant questions have different fixes and home topics); folding fish disease into Fish Survival and Deaths (that concept is about death rates, and no disease rate is sourced); a prefix rule for DIS (it would put plant truths in the fish folder).

**Mistakes made:** none found. FFP_0009 (quarantine) was not re-tagged, because its file does not round-trip through `json.dumps` and a hand edit was not worth a full-file diff.

**Future suggestions:** tag FFP_0009 with `fish-diseases` when that file is next edited. Trigger: the next fish farm practice pass. If a disease-loss rate is sourced, link it from Fish Survival and Deaths too.

**Sources consulted:** this note, the Decisions Log, `src/truth_tags.py`.

## 2026-12-04: Seedling Nursery concept and a hand-written guide

**What was done:** new concept `seedling-nursery` (Seedling Nursery and Transplant Readiness, home topic Plants and Light) and fact-id prefix `NUR` → Plants and Light, in `src/truth_tags.py`. Truths NUR_0001-0009 in `data/knowledge/atomic_facts/nursery_facts.json`. Hand-written [[Project/Seedling Nursery Guide|Seedling Nursery Guide]] with the days and the checks as a procedure.

**Why:** nine truths answer one question ("when is a seedling ready to transplant, and how do I check it"), which is the concept rule.

**Alternatives rejected:** folding them into Planting Density (that concept is about plants per m² in the bed, not the stage before it); one truth per crop with all values (the sources each cover one or two crops, so atomic truths stay per source).

**Mistakes made:** none found.

**Future suggestions:** link the coriander truths CORI_0001-0003 to this concept when their tags are next reviewed (they give the coriander sowing days). Trigger: the next coriander pass. Add a nursery component (trays, light, heat mat) to the catalog when nursery cost is built.

**Sources consulted:** this note, the Decisions Log, `src/truth_tags.py`.

## 2026-12-05: Fish Survival and Deaths concept

**What was done:** new concept `fish-survival` (Fish Survival and Deaths, home topic Fish Growth and Feed) in `src/truth_tags.py`. Truths FMORT_0001-0015 in `data/knowledge/atomic_facts/fish_mortality_facts.json`; the fact-id prefix needs no new folder rule, because each truth's first topic picks its folder. Hand-written [[Learnings/Fish Deaths|Fish Deaths]].

**Why:** fifteen new truths and several older ones (FISH_0006, FST_0008, CARP_0004, FFP_0005) answer one question: how many fish die, and what kills them. That passes the concept rule (three or more truths).

**Alternatives rejected:** folding the truths into Fish Life Stages and Tank Moves (that concept is about sizes and moves); putting the lethal limits only under Water Temperature Limits and Ammonia Toxicity (they stay there too, as second concepts, but the deaths question needs one home).

**Mistakes made:** none found before the commit.

**Future suggestions:** when disease truths arrive, decide whether disease gets its own concept. Trigger: three or more disease outbreak truths.

**Sources consulted:** this note's earlier entries; the Decisions Log.

## 2026-12-05: Farm Routines and Records concept

**What was done:** new concept `farm-routines-records` (Farm Routines and Records, home topic Fish Growth and Feed) in `src/truth_tags.py`, and fact-id prefix `FFP` → Fish Growth and Feed. Truths FFP_0001-0011 in `data/knowledge/atomic_facts/fish_farm_practice_facts.json`. Hand-written [[Learnings/Fish Farm Practice|Fish Farm Practice]] with the routine table, the records checklist and the copy list.

**Why:** eleven truths answer one question: what does a working fish farm check, record and do, and how often. That passes the concept rule (three or more truths).

**Alternatives rejected:** folding them into Fish Life Stages and Tank Moves (that concept is about sizes and moves, not daily routine and records); a new "farm operations" topic (the topic list stays at ten).

**Mistakes made:** none found before the commit.

**Future suggestions:** when plant-side routines (bed checks, harvest records) get truths, decide whether this concept moves to System Basics. Trigger: three or more plant routine truths.

## 2026-12-05: Maintenance and Safe Materials concept

**What was done:** new concept `maintenance-materials` (Maintenance and Safe Materials, home topic Components and Design) in `src/truth_tags.py`, and fact-id prefix `MNT` → Components and Design. Truths MNT_0001-0015 in `data/knowledge/atomic_facts/maintenance_materials_facts.json`. Hand-written [[Learnings/Setup and Maintenance Guide|Setup and Maintenance Guide]] with set-up parts, the maintenance schedule, spares and the avoid list.

**Why:** fifteen truths answer one question: which materials are safe, and when and how is each part cleaned or replaced. That passes the concept rule (three or more truths).

**Alternatives rejected:** folding them into Pumps and Aeration (only three of the fifteen are about pumps or air); folding them into Farm Routines and Records (that concept is about fish checks and records, not parts); a new topic (the topic list stays at ten).

**Mistakes made:** none found before the commit.

**Future suggestions:** if the concept passes about 25 truths, split it into "safe materials" and "maintenance intervals". Trigger: the next maintenance research pass. Wire the yearly spares into the catalog as running inputs when Batch 044 C3 is built.

**Sources consulted:** this note, the Decisions Log, `src/truth_tags.py`.

**Sources consulted:** this note's earlier entries; the Decisions Log.

## 2026-12-04: Fish Life Stages and Tank Moves concept and a hand-written answer note

**What was done:** new concept `fish-life-stages` (Fish Life Stages and Tank Moves, home topic Fish Growth and Feed) in `src/truth_tags.py`, and fact-id prefix `FST` → Fish Growth and Feed. Truths FST_0001-0015 in `data/knowledge/atomic_facts/fish_stage_facts.json`. Hand-written [[Learnings/Fish Life Stages|Fish Life Stages]] with the stage, density and oxygen tables.

**Why:** Ajit asked when to move fish, how big they must be, and how much tank and oxygen each stage needs. Twelve truths answer this one question, which is the concept rule.

**Alternatives rejected:** folding the truths into Fish Production per Tank Volume (that concept is about yearly output per m³, not stage sizes and moves); a "fish stages" topic (the topic list stays at ten).

**Mistakes made:** two corroboration source ids were first typed from memory (`kvafsu_hebbal_rate_list_2020`, `uvi_aquaponic_system_design`) instead of the ids the cited truths use. Both were corrected before the commit. See [[Project/Lessons for Agents|Lessons for Agents]].

**Future suggestions:** when a carp growth model or a carp oxygen table exists, link it from the concept note. Trigger: a carp daily growth thread starts.

**Sources consulted:** this note's earlier entries; the Decisions Log.

## 2026-12-04: Species tags and hub notes come from the species catalog

**What was done:** `src/truth_tags.py` and `src/export_hubs_to_vault.py` read the species list from `data/catalog/species_sizing_v0.json` (new fields `vault_name` and `tag_keywords`; schema updated). New species `coriander` and `common_carp`, with hub notes `Species/Coriander.md` and `Species/Common Carp.md`. New fact-id prefixes `CARP` (Fish Growth and Feed) and `CORI` (Plants and Light).

**Why:** Ajit's model principle is plug-and-play: a new crop or fish must be data only. Two scripts had the species typed in, so each new species needed a code change.

**Alternatives rejected:** keep the lists in code and add two entries (works once, but the next species needs code again); derive names from `common_name` (it would rename the existing hub notes, for example "Nile tilapia").

**Mistakes made:** none found.

**Future suggestions:** the topic keyword rules in `truth_tags.py` still name basil, lettuce and tilapia; read them from the catalog too if rule tags for new species miss their topic. Trigger: a `--fill` run gives a new species' truth the wrong main topic.

**Sources consulted:** this note, the Decisions Log, `src/truth_tags.py`, `src/export_hubs_to_vault.py`, `tests/test_truth_tags.py`.

## 2026-12-03: Water Use per kg concept and a hand-written comparison note

**What was done:** new concept `water-use` (Water Use per kg, home topic System Basics) in `src/truth_tags.py`, and fact-id prefix `WAT` → System Basics. Truths WAT_0001-0014 in `data/knowledge/atomic_facts/water_use_facts.json`. Hand-written [[Learnings/Water Use Compared|Water Use Compared]] with one comparison table across growing methods.

**Why:** Ajit wants water use as a key metric to compare growing methods. 14 truths answer one question ("how much water per kg, and why"), which is the concept rule.

**Alternatives rejected:** folding the truths into Growing Methods Compared (too broad: that concept is about which method to use, not about one metric); a "water" topic (the topic list stays at ten; water use cuts across fish, plants and components); a generated comparison note (choosing like-for-like rows needs judgement, such as blue water only).

**Mistakes made:** none found.

**Future suggestions:** when the water balance is built, link its model from the concept note. Trigger: Ajit approves steps 2-6 in [[Project/Approvals/Approval Batch 029|Approval Batch 029]].

**Sources consulted:** this note, the Decisions Log, `src/truth_tags.py`.

## 2026-12-03: Operational Guidance holds candidates; guidance from topic files listed

**Asked by:** Ajit ("why is there nothing still written in this after you had mentioned that it would be filled").

**What was found:** `operational_guidance.json` had never held a truth. The April merge pipeline (`src/merge_facts.py`) put every sentence with guidance wording ("should", "may", "recommended") into `provisional_operational_guidance.json`, and the accepted file only fills when a candidate is promoted. None was. All guidance found since April went into topic files (pH, oxygen, fish growth), so the April file stayed at 0. The 2026-12-02 fix only explained the gap; it did not fill it. Ajit's local copy was also older than that fix (generated 02:46 UTC on 2026-12-02), so it still said "No facts found". No other atomic-fact file is empty.

**What was done**

- `operational_guidance.json` now holds candidates and accepted truths together, like every topic file. Nine candidates OPG_0001-0009 were drawn from research reports already in the repo (no new web reads).
- The Atomic Truths notes link each fact to its truth note and show its tier and citation.
- The Operational Guidance note also lists guidance-type truths kept in other files (CROP_0005, CUT_0004, HEAT_0009, UE_0007, PROV_GUIDE_0001-0002).
- The coverage reason for the empty file was removed, since it is no longer empty.

**Alternatives rejected**

- *Put new guidance in `provisional_operational_guidance.json`.* Rejected: the note Ajit opens would still say 0, which is what he asked to fix.
- *Move all guidance-type truths into this file.* Rejected: it would split their topic files and break links; listing them is enough.

**Mistakes to avoid:** an explanation note is not a fill. When Ajit is told a note "will be filled", check the fact count after the PR, and remind him to `git pull` (with Obsidian closed) to see it.

## 2026-12-02: Location Factors hub (hand-written)

**What was done:** added `Learnings/Location Factors.md`, a hand-written cross-cut note with one row per site factor: why it matters, the equipment it forces, how it reaches cost per kg, and its gaps. It links the truths and concepts and does not copy their values. Linked from Home and the Learnings hub.

**Why:** Ajit asked whether the location factors are stored anywhere. The evidence existed but was spread across Energy and Climate, Plants and Light, pH and Alkalinity, Oxygen and Water Quality, and the location inputs, and no note joined it to equipment and cost.

**Alternatives rejected:** a new generated "Locations" hub type, or a `location_factor` tag in `src/truth_tags.py`. The Markets hubs already group truths by market, and a factor-by-factor view needs reasoning (equipment, cost path) that an exporter can't write. Also rejected: a new concept per factor, because most factors already have one (Site Climate Data, Source Water Alkalinity, Greenhouse Heat Demand, Daylight and DLI).

**Mistakes to avoid:** the note quotes run results, so it goes stale when the runs change. It says which run each number came from; rerun and update it after a site-model or price change.

**Future suggestions:** if a third market is added, turn the per-location inputs into one site-profile file and generate the factor table from it (trigger: a third location, or the hub table going stale twice).

---

## 2026-12-02: Lettuce in Warm Water concept and a hand-written plan note

**Asked by:** Ajit (problems and fixes for warm-water lettuce instead of a yield penalty).

**What was done:** concept Lettuce in Warm Water (home topic Plants and Light) on OWQ_0039, 0040, 0042, 0043 and the new OWQ_0053-0055; hand-written [[Project/Warm Water Lettuce Plan|Warm Water Lettuce Plan]] that groups the fixes by time frame and cost; three temperature-logger parts in the component catalog (role `temperature_logger`).

**Why:** seven truths now answer one question ("what goes wrong with lettuce in warm water, and what fixes it"), which is the concept rule.

**Alternatives rejected:** a lettuce growth penalty in the simulation (Ajit asked for problems and fixes instead); folding these truths into Water Temperature Limits (that concept is about limits per species, not one crop's problems and fixes).

**Mistakes made:** none found.

**Future suggestions:** if a crop calendar (lettuce or basil by month) is added to the simulation, link it from this concept. Trigger: Ajit says yes to the Batch 015 question.

**Sources consulted:** this note, the Decisions Log, `src/truth_tags.py`.

---

## 2026-12-02: Water temperature control concept and a hand-written targets note

**Asked by:** Ajit (best growth and survival temperatures, how to reach and measure them).

**What was done:** 19 truths OWQ_0034-0052 in the same OWQ file; new concept Water Temperature Control and Measurement; hand-written [[Project/Water Temperature Targets|Water Temperature Targets]] as a one-page answer; Water Temperature Limits, Greenhouse Cooling and Greenhouse Structures are no longer thin, so their coverage reasons were removed.

**Alternatives rejected:** a new TEMP prefix and file (rejected: the OWQ file already holds the temperature limits, so one place is easier to find); putting the targets table in a generated note (rejected: it is a synthesis with judgement, which belongs in a hand-written note).

**Mistakes made:** none found.

**Future suggestions and triggers:** if a lettuce warm-water growth penalty is added to the simulation, link it from the targets note. If basil root-zone data turns up, fill the gap row.

## 2026-12-02: Five water-quality concepts (oxygen and water quality research)

**Asked by:** Ajit approved the oxygen and water quality research step (the Knowledge Coverage note showed Oxygen and Water Quality as the thinnest topic).

**What was done**

- Added 33 candidate truths (`OWQ_0001`-`OWQ_0033`, file `oxygen_water_quality_facts.json`, prefix `OWQ` mapped to the oxygen topic in `src/truth_tags.py`).
- Added five concepts: Dissolved Oxygen Needs, Oxygen Demand and Saturation, Suspended Solids, Water Temperature Limits (oxygen topic) and Nitrite and Nitrate Limits (nitrogen topic). Aeration truths use the existing Pumps and Aeration concept; CO2 uses Dissolved CO2.
- Knowledge Coverage: the oxygen topic, Dissolved CO2 and Pumps and Aeration are no longer thin, so their reasons were removed; Water Temperature Limits (2 truths) has a written reason.
- Truths whose main topic is elsewhere (aeration in Components and Design, nitrite in Nitrogen Cycle, the Baltimore energy study in Energy and Climate) are filed there, as the main-topic rule says.

**Alternatives rejected**

- *One "Water Quality" concept for all 33 truths.* Rejected: too broad to answer a question; the concept layer is meant to group truths by the question they answer.
- *A separate Aeration concept.* Rejected: Pumps and Aeration already exists and was thin.
- *A CO2 or pH concept for OWQ_0022.* Not needed: Dissolved CO2 covers it, with a second topic tag for pH.

**Mistakes made:** none found. One near miss: re-saving a run file with a JSON library reformatted the whole file; reverted and edited in place.

**Future suggestions and triggers:** when lettuce or basil root-zone temperature evidence is found, it goes into Water Temperature Limits (thin until then). If a plant-root oxygen source turns up, add it to Dissolved Oxygen Needs and to the oxygen model.

**Sources consulted:** Knowledge Coverage, this record, Decisions Log, `src/truth_tags.py`.

## 2026-12-02: Explain empty and thin nodes (Knowledge Coverage)

**Asked by:** Ajit ("Why are operational guidance atomic truths empty? ... Are there other nodes that are empty or not traversed?").

**What was found**

- *Operational Guidance Atomic Truths* was empty because `operational_guidance.json` holds accepted guidance only and none is accepted yet. Its two candidates are in `provisional_operational_guidance.json`. The note said only "No facts found", and it had no links out, so it was a dead end in the graph.
- No note is orphaned (every note has a link in). The thin nodes are Oxygen and Water Quality (1 truth) and seven concepts with 1 or 2 truths. Oxygen is thin because the dissolved oxygen thresholds live in the species evidence profiles, not in truths, and there is no aeration model (UQ-006).

**What was done**

- An empty April file now explains why it is empty and links its candidates (`src/export_obsidian_vault.py`). The Atomic Truths index says that it covers only the four April files and that Truths is the main view.
- New generated note [[Learnings/Knowledge Coverage|Knowledge Coverage]] (`src/export_coverage_to_vault.py`): truths per topic, concept, species and market, accepted and single-source counts, and every thin or empty node with its reason. A test fails when a node falls under 3 truths without a written reason, or when a reason is left on a node that has grown.

**Alternatives rejected**

- *Delete the empty file or the Atomic Truths view.* Rejected: the view is kept for history, and an empty file with a reason is more useful than a missing one.
- *Write the reasons into each concept note now.* Deferred: PR #59 was editing every concept note at the time, so the reasons sit in one note instead. Linking each thin concept note to its reason can follow once #59 merges.
- *Re-map GRADE certainty in this PR.* Dropped: the Gatekeeper had already mapped certainty and rank for every truth in PR #59.

**Future suggestion:** turn the oxygen gap into research (DO, CO2 and solids thresholds as truths, and an aeration model for UQ-006) when water-quality work is next on the roadmap.

## 2026-12-02: Obsidian settings no longer tracked by git (after #58)

**What happened (mistake):** PR #58 changed the tracked `.obsidian/graph.json`. Obsidian had already rewritten that file on Ajit's PC, so `git pull` refused to run ("Your local changes ... would be overwritten"). PR #56 had untracked only `workspace.json`, but Obsidian rewrites every settings file in `.obsidian/` while it is open.

**What was done**

- `knowledge-vault/.obsidian/` is now ignored as a whole folder.
- The shared settings (`app.json`, `appearance.json`, `core-plugins.json`, `graph.json`) moved to `obsidian-defaults/` in the project folder.
- `python scripts/setup_obsidian.py` copies each one into the vault only when it is missing (`--force` overwrites). `run.bat` runs it, so a normal run sets the vault up.
- How to Run Locally and How to Read the Graph explain this.

**Alternatives rejected**

- *Keep tracking `graph.json` and tell Ajit to close Obsidian before pulling.* Rejected: it relies on remembering every time, and it still fails after any local graph tweak.
- *`git update-index --skip-worktree`.* Rejected: it has to be set on each PC, it is invisible, and it breaks quietly when the file changes upstream.
- *Put the defaults inside the vault (`knowledge-vault/.obsidian-defaults/`).* Rejected: a project folder is easier to find than a hidden one inside the vault.

**Lesson:** never track a file the app rewrites. Ship a template plus a copy step instead. A new shared setting goes in `obsidian-defaults/`, and people who already have the file run the script with `--force` to pick it up.

## 2026-12-02: Concept "Growing Methods Compared"

- **What was done:** added the concept `growing-methods` ("Growing Methods Compared", home topic System Basics) to `src/truth_tags.py`, and the fact-id prefix `GM` with main topic System Basics. Ten candidate truths (GM_0001 to GM_0010) were added; nine carry the concept. A hand-written summary is in [[Learnings/Growing Methods Compared|Growing Methods Compared]], linked from the Learnings hub.
- **Why:** the comparison truths (aquaponics vs hydroponics, decoupled, vertical farms, aeroponics, substrate, insect feed) share one question no existing concept covers, which meets the "Add a concept" trigger (three or more truths) in the table below.
- **Alternatives rejected:** a new topic (too broad for nine truths; the topic list is the vault's top level); spreading the truths over existing concepts only (Farm Economics Evidence, Energy Use) would hide the comparison.
- **Mistakes made:** none found.
- **Future suggestion:** split the concept into "hydroponic and decoupled options" and "other methods" if it passes about 25 truths.
- **Sources consulted:** this record and the Decisions Log.

## 2026-12-02: Concept layer, hidden truths, evidence fields (this PR, after #57)

**Asked by:** Ajit, after seeing the graph still too busy to navigate, and asking for a record of structural reasoning.

**What was done**

- Added a **concept layer** between topics and truths: 33 concepts (for example "pH Operating Range", "Fish Growth and Temperature"), listed in `CONCEPTS` in `src/truth_tags.py`. Every truth now has at least one concept in `contributes_to.concepts`, picked by reading the truth, not by keyword. Each concept note shows its truths as a table: statement, conditions, tier, confidence, GRADE certainty and status.
- **Truths are hidden in the global graph** by default (`graph.json` filter `-tag:#truth`, now shipped in `obsidian-defaults/`). The global graph shows topics, concepts, species, markets and project notes; the local graph of a concept or topic shows its truths. Concepts got their own colour (gold).
- **Merged the duplicate pH hub.** The pH explainer is now linked from the pH and Alkalinity topic hub instead of from every truth mentioning pH, so there is one pH centre in the graph.
- **Added optional evidence fields to the canon schema** (checked by `evidence_field_problems` in `src/truth_tags.py`; no truth uses them yet):
  - `qualifiers`: the conditions a value holds under (temperature, pH, species, life stage, system type, location, scale), after the Wikidata claim model.
  - `rank`: preferred, normal or deprecated, so a superseded value stays visible but marked.
  - `certainty`: GRADE level (high, moderate, low, very low) with named downgrade reasons (risk of bias, inconsistency, indirectness, imprecision, publication bias).
  - Several references were already possible through `review_metadata.corroboration.source_ids`.
- Started this record.

**Why**

- 140+ truths each linked straight to a topic hub gave ten large flat stars. A middle layer (Maps of Content style) groups truths by the question they answer, which is how people look things up ("what pH should I run?").
- Hiding truths keeps the global graph readable as the vault grows; nothing is lost, because each concept's table and local graph show them.
- Truth notes said "medium confidence" with no reason type. GRADE names why certainty is lower, which tells you what research would raise it. Qualifiers stop a value measured at 28 °C being reused at 20 °C.

**Alternatives rejected**

- *Concepts made by keyword rule.* Rejected: keyword tagging was about a third wrong in PR #56 (see below).
- *Many small concepts (one per two truths).* Rejected: about 20 to 40 concepts keep each note useful; a concept is added only when several truths share a question.
- *Live Dataview tables.* Rejected for now: they need a plugin on every reader's Obsidian and break on GitHub. Tables are written as static markdown at export.
- *Mapping current confidence to GRADE automatically and writing it to canon.* Rejected: a GRADE level is a judgement. The proposed mapping goes to Ajit as a batch item (see Pending).
- *A database now.* Rejected by Ajit (2026-12-02): not needed at 138 truths. See Future suggestions.

**Pending (for an approval batch)**

- Proposed GRADE mapping: high → high, medium → moderate, low → low, with downgrade reasons read from each `confidence_reason` (for example "one study" → imprecision, "different system" → indirectness). Applied only after Ajit approves.
- Ranks: none set. Candidates for `deprecated` would be values replaced by a later approval (for example the Batch 001 Karnataka tariff); proposed truth by truth, not in bulk.

## 2026-12-02: Hand review of every truth's tags (PR #57)

**What was done:** read all 138 truths and corrected their topic, species and market tags by hand; `tag_basis` set to `reviewed` with the reviewer recorded.

**Why:** the Gatekeeper sampled 12 keyword-rule tags and found 4 wrong (for example a heating truth tagged as nitrogen cycle because it mentioned "ammonia" once).

**Mistake to avoid:** PR #56 was merged before this review could be added to it, so the review needed a second PR. When a known follow-up is due, say so on the PR before it is merged.

## 2026-12-02: Tag every learning, file truths by topic, fix the graph hairball (PR #56)

**What was done**

- Every truth got `contributes_to` (topics, species, markets, tag basis) in canon; vocabularies and the `--fill` rule in `src/truth_tags.py`; `tests/test_truth_tags.py` enforces it.
- Truths moved from source-file folders into 10 topic folders; graph colours by topic path.
- The Source Register lists truth ids as plain text, not links.
- Every Findings Log entry starts with a `Tags:` line.
- `.obsidian/workspace.json` is no longer tracked. (Not enough: see the later entry on Obsidian settings.)

**Why:** Ajit's graph screenshot showed one hairball. Two causes: generic links (every truth linked the Source Register and explainers such as pH), which pulled everything to the centre; and folders by source file, which say nothing about meaning.

**Alternatives rejected:** folders by `domain` field (too coarse, "biology" held half the truths); deleting the Source Register links entirely (ids as plain text keep it searchable).

**Mistakes to avoid**

- A link that every note carries is noise in the graph. Link to hubs that mean something.
- Keyword rules are a first pass only; check them by hand (done in #57).
- `workspace.json` changes every time Obsidian opens; tracking it caused pull conflicts.

## 2026-12-02: Manual refresh, catalog in the vault, restructure (PR #55)

**What was done**

- Refreshed the MVP operating manual; it now has no numbers and points to Status and Roadmap.
- `src/export_catalog_to_vault.py` writes the Component Catalog and Running Inputs notes; a test fails if they are stale.
- Ajit chose all four restructure changes: retired the April 2026 component notes and Simulation Learnings; Components became the catalog hub; Species and Markets hubs were added; approval batches moved to `Project/Approvals/`; a Learnings hub was added.

**Why:** the April notes held placeholder values with no currency, and nothing in the vault showed prices or per-species knowledge.

**Alternatives rejected:** keeping the April notes alongside the catalog (two sources for the same part).

**Deferred:** renaming `contradictions_log.md` to a readable name. Other notes link it by file name, so rename it in a pass that updates every link at once.

**Mistakes to avoid:** Ajit had an old April vault copy open (`aquaponics-project\Claude`) instead of `knowledge-vault`, and had Obsidian open during `git pull`, which looked like `.obsidian` had been deleted. Close Obsidian before pulling, and open `knowledge-vault` only.

## 2026-12-01: Approvals in truth notes, generated registers (PR #50)

**What was done:** truth notes show their approval; `src/export_registers_to_vault.py` generates the Source Register and the open-questions log from canon; source tier, confidence reason and cross-check were recorded for the 47 oldest truths (accepted by Ajit in Batch 009).

**Why:** approved values showed "Not yet approved", the Source Register was an empty placeholder, and the vault listed 6 of 20 open questions. Hand-kept registers go stale; generated ones can't.

**Rule that came out of it:** anything that mirrors canon is generated, never hand-edited.

---

## Future suggestions and their triggers

| Suggestion | Do it when | Why not now |
|---|---|---|
| Move canon to SQLite and browse it with Datasette, with the vault still generated from it | About 5,000 to 10,000 truths, or when questions need joins across fields (for example "all tier 1 truths about tilapia below 24 °C") | 138 truths in JSON are easy to review in PRs; a database adds tooling Ajit would have to run (Ajit, 2026-12-02). |
| Split a concept in two | It passes about 25 truths, or its table mixes two questions | Largest concept today has 15. |
| Add a concept | Three or more truths share a question no concept covers | Concepts with one or two truths add a layer without grouping anything. |
| Rename `contradictions_log.md` | In a pass that also updates every link and the exporter | Partial renames break links. |
| Fill `qualifiers`, `rank` and GRADE `certainty` | After Ajit approves the mapping batch; new truths can carry them from then on | They are judgements and need his review. |
| Drop the Atomic Truths view | When nobody uses it for history | It still shows the old source-file grouping. |
| Colour concepts by their topic | If gold for all concepts becomes hard to read | Obsidian colours by path or tag; concepts share one folder. |

## Sources consulted

Read from general knowledge of these methods, not re-checked online in this pass:

- Wikidata data model: statements with qualifiers, several references and a rank (preferred, normal, deprecated).
- GRADE (Grading of Recommendations, Assessment, Development and Evaluation): certainty levels and the downgrade domains.
- Maps of Content (Linking Your Thinking, Nick Milo): hub notes between topics and atomic notes.
- Obsidian graph view: filters, colour groups by path or tag, local graph.

## Related Notes

- [[Project/Decisions Log|Decisions Log]]
- [[Reference/How to Read the Graph|How to Read the Graph]]
- [[Concepts/Concepts|Concepts]]
- [[Home|Home]]
