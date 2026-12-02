# MVP Operating Manual and Decision Playbook

## 1. Purpose

This manual is the stable starting point for current Aquaponics MVP planning,
repo work, review sessions, and prompt handoffs.

Use it to answer:

- what the current MVP can and cannot claim
- which docs to read first
- which integrity check to run
- which tool or workflow to use next
- when to stop because a claim is blocked

This manual intentionally references current source-of-truth docs instead of
duplicating their full tables, demo output, source registry, or policies. It
holds no model values on purpose: current numbers live in canon, in the run
outputs, and in the vault notes named below, so this manual cannot go stale on
a number.

Last reviewed: 2026-12-02, against `main` after Approval Batch 010.

## 2. What This Manual Is And Is Not

This manual is:

- a compact operating and decision playbook
- a current-state starting point for Claude project threads, Claude Code
  sessions, deep research, and Ajit's own planning
- workflow guidance for using existing docs, demo commands, and integrity
  checks
- a guardrail summary for avoiding unsafe MVP claims

This manual is not:

- canon
- a config policy file
- a product spec
- an implementation design spec
- a source registry
- a replacement for `AGENTS.md`
- permission to edit runtime, canon, ontology, scripts, source, tests, or
  configs

If this manual conflicts with current source docs, re-check the source docs and
update this manual only in a separate docs-only pass.

## 3. How To Use This Manual

Start here before any MVP roadmap, demo, prompt-library, validation, or
implementation discussion.

Use this order:

1. Run or review the integrity snapshot if current repo state matters.
2. Read the current MVP state and guardrails in this manual.
3. Follow links to the source-of-truth docs for detail.
4. Use the decision gates to choose review, research, design, implementation,
   validation, or stop.
5. Keep stale docs as history unless the inventory says they are current.

Do not use this manual to justify new calculations, revenue, profitability,
safety, total operating cost, or basil saleable harvest claims. Revenue, cost,
margin or viability may only appear as a labelled scenario estimate under
`AGENTS.md` section 1C.

## 4. Current MVP State

Current project focus (Ajit, 2026-11-26): the farm go/no-go is shelved. The
priority is making the simulation as strong as possible, including component
swaps and trade-offs, for the Netherlands and India in parallel, with a model
that generalises to other markets. The approach is cost-first: cost of
production per kg as a component tree, then logistics and market on top. The
fallback, if a real farm is not viable, is an original aquaponics simulation
game on the same engine.

Current status, weak spots and open questions live in:

- `knowledge-vault/Project/Status and Roadmap.md`
- `knowledge-vault/Project/Simulation Progress Tracker.md`
- `knowledge-vault/Learnings/contradictions_log.md` (open questions, UQ tickets)
- `knowledge-vault/Project/Save Points.md`

Read those for current numbers instead of copying them here.

MVP spine (the guarded report path, unchanged):

- Mode A direct feed input
- P1 TAN-N concentration and NH3 chemistry context
- P1.5 aeration and solids context
- P2a selected feed and electricity operating-cost pressure

Current implemented helpers:

- `src/feed_waste_tan_loads.py`
- `src/mvp_tan_nh3_risk.py`
- `src/mvp_aeration_solids_context.py`
- `src/mvp_operating_cost_pressure.py`
- `src/mvp_mode_a_feed_load_report.py`

Current demo runner:

- `scripts/build_mvp_mode_a_feed_load_report.py`

Simulation engine beyond the MVP spine (all model values are candidates until
approved in an approval batch; outputs are scenario estimates, not validated):

- daily simulation: `src/simulate_day.py`, `src/simulate_n_days.py`,
  `src/simulate_crop_cycle.py`
- nitrogen: `src/nitrification_model.py`, `src/nitrate_sinks.py`
- fish growth (feed, FCR and temperature, opt-in): `src/fish_growth.py`
- pH and alkalinity buffer (opt-in): `src/ph_buffer.py`
- greenhouse heat demand and cooling: `src/heat_demand.py`
- component configurator, swaps, cost sensitivity and grow lights:
  `scripts/configure_system.py`, `scripts/compare_swaps.py`,
  `scripts/cost_sensitivity.py`, `scripts/lighting_sweep.py`
- unit economics across configurations and locations:
  `scripts/compare_unit_configurations.py`
- validation against published systems:
  `scripts/validate_published_systems.py`

Current integrity runner:

- `scripts/check_mvp_integrity.py`

Current basil boundary:

- `saleable_harvest_mass_kg` remains unresolved/null unless observed runtime
  output or explicit reviewed manual input exists.
- Basil harvest mass in the engine comes from the crop-cycle simulation
  calibrated to the UVI yield anchor, not from a hand-entered value (Ajit,
  2026-11-25). That is a scenario estimate of harvestable mass, not a
  saleable harvest claim.
- No MVP feed, water-quality, aeration, solids, or cost-pressure output may
  infer basil saleable harvest mass.

## 5. Four-Level Demo Path

Run the four demo levels in this order when demonstrating the current MVP:

1. Mode A load-only:
   `python scripts/build_mvp_mode_a_feed_load_report.py --input scripts/example_mvp_mode_a_feed_load_inputs.json`
2. P1 TAN-N/NH3 context:
   `python scripts/build_mvp_mode_a_feed_load_report.py --input scripts/example_mvp_mode_a_p1_water_quality_inputs.json`
3. P1.5 aeration/solids context:
   `python scripts/build_mvp_mode_a_feed_load_report.py --input scripts/example_mvp_mode_a_p1_5_aeration_solids_inputs.json`
4. P2a selected feed + electricity operating-cost pressure:
   `python scripts/build_mvp_mode_a_feed_load_report.py --input scripts/example_mvp_mode_a_p2a_operating_cost_inputs.json`

Use `docs/mvp_mode_a_p1_p1_5_p2a_customer_demo_walkthrough.md` for the current
script, output values, and customer/advisor wording.

### 5A. Engine runs (local)

Ajit runs the engine on his own PC with `run.bat` from `aquaponics-project`
(`.\run.bat` lists the runs; each run is a JSON file in `runs/`). Commands,
outputs and how to change inputs are in
`knowledge-vault/Project/How to Run Locally.md`. Every run output is a scenario
estimate, not validated. Run outputs go to
`data/simulation/results/local_runs/` and are ignored by git.

Current runs cover the basil crop cycle with Netherlands vs India economics,
the four southern Indian states, the configurator (NL and Karnataka), part and
architecture swaps, cost sensitivity, and grow lights (NL).

## 6. Integrity Snapshot Runner Workflow

Use quick mode when:

- checking before a short discussion or prompt handoff
- confirming demo values and guardrails quickly
- deciding whether a planning session can rely on current repo state

Command:

```powershell
python scripts/check_mvp_integrity.py --quick
```

Use full mode when:

- before customer/advisor validation
- before roadmap or Pro review
- before or after implementation work
- before treating demo output as current in external-facing material
- whenever quick mode fails or looks surprising

Command:

```powershell
python scripts/check_mvp_integrity.py --full
```

`PASS` means the runner found the expected current MVP state for its configured
checks. It does not prove field validation, fish safety, system safety,
profitability, revenue, total operating cost, or basil saleable output.

`FAIL` means stop and inspect the failing section before using the repo for a
roadmap, demo, prompt-library, or validation decision. Do not work around a
failure by weakening guardrails.

The full health check also runs the unit tests:
`python -m unittest discover -s tests`. All tests and the integrity check must
pass before asking for a merge.

After running the snapshot, report:

- title line and mode
- commit
- compile/test/demo/expected-values result
- forbidden-key result
- protected-path result
- git status block
- latest demo values
- full failure text if any section fails

## 7. Current Terminology

| term | current meaning |
|---|---|
| Mode A direct feed input | Scenario supplies `feed_kg_day` directly; no biomass-derived feeding. |
| TAN-N load | Ammonia nitrogen load from feed/protein in kg/day or g/day; not concentration. |
| TAN-N concentration | Estimated mg TAN-N/L only when water volume and time basis are supplied. |
| NH3 fraction | Dimensionless unionized ammonia fraction from pH and temperature. |
| NH3-N | Unionized ammonia expressed as nitrogen, mg NH3-N/L. |
| NH3 | Unionized ammonia molecule concentration, mg NH3/L, converted from NH3-N by `17/14`. |
| nitrification oxygen demand | Oxygen demand associated with nitrifying TAN-N; not total oxygen demand or aeration capacity. |
| measured DO context | Point/context dissolved oxygen measurement; not future safety proof. |
| dry-solids potential | Provisional feed-linked dry-solids estimate; not wet sludge, TSS, or removal capacity. |
| scenario feed cost | Feed cost calculated only from explicit feed price metadata. |
| scenario power cost | Equipment electricity cost calculated only from explicit equipment and tariff metadata. |
| selected operating-cost pressure subtotal | Sum of supplied calculable money categories only when currencies match; not total operating cost. |
| scenario estimate | A labelled range of revenue, cost, margin or viability built only from canonical, reviewed or user-supplied inputs (`AGENTS.md` 1C); never a single authoritative number, never canon. |
| cost per kg (configurator) | Scenario-estimate cost of production per kg by component, location and case; not total operating cost unless every component is present, and still not validated. |
| with / without VAT | Prices are kept and shown both with and without VAT or GST, so tax and subsidy situations can be compared per market (Ajit, 2026-12-01). |
| candidate | A new value or truth not yet approved by Ajit; usable only when labelled and run as a range. |
| in-sample vs held-out validation | In-sample: published systems the model was tuned against. Held-out: systems not used for tuning. Only held-out results say anything about prediction. |

## 8. Guardrails And Forbidden Claims

Do not claim:

- fish safety
- system safety
- aeration adequacy
- total oxygen demand
- solids-removal capacity
- total operating cost
- revenue
- profitability
- margin, ROI, payback, break-even, or economic viability
- basil saleable harvest mass

Do not infer:

- `saleable_harvest_mass_kg` from standing biomass, daily gain, plant count,
  harvest-readiness labels, saleability labels, or feed/water/cost outputs
- product form, pricing path, saleability status, buyer acceptance, or aroma
  pass/fail status from `crop_system_type`
- total cost from P2a selected cost pressure
- safety from TAN-N concentration, NH3 chemistry, or measured DO

Scenario/demo values are explicit inputs or outputs for the demo path. They are
not canon and must not become default business, biology, or model assumptions.

Allowed exception: a scenario estimate under `AGENTS.md` section 1C, when Ajit
asked for it for that scope, every input is labelled with its origin, no price,
wage, financing, utilization or market value is invented, results are ranges,
and the output carries "scenario estimate, not validated".

Validation wording: say "within X% of a published system" and name whether it
is in-sample or held-out. Do not say the model is validated.

## 9. Source-Of-Truth Docs

Read these first for current work:

- `AGENTS.md` (repo rules, blocked claims, scenario-estimate mode,
  knowledge capture)
- `knowledge-vault/Project/Project Rules.md` and
  `knowledge-vault/Project/Status and Roadmap.md`
- `docs/decision_rule_research_simulation_business_audit.md`
- `docs/mvp_goal_drift_checklist.md`
- `docs/mvp_prompt_library.md`

For the MVP report path:

- `docs/mvp_docs_source_of_truth_and_archive_inventory.md`
- `docs/mvp_current_truths_terminology_and_loophole_audit.md`
- `docs/mvp_mode_a_p1_p1_5_p2a_customer_demo_walkthrough.md`
- `docs/mvp_current_progress_map_update_spec.md`
- `docs/business_layer_contract.md`
- `docs/business_layer_plan.md`
- `docs/first_vertical_slice_choice.md`
- `docs/first_slice_adapter_saleable_harvest_null_status_design.md`
- `docs/first_slice_harvest_saleability_runtime_output_alignment.md`

Use the inventory to decide whether another doc is current, supporting,
historical, superseded, an archive candidate, do-not-move, or needs manual
review.

## 10. Config/Policy References

Config files are governance and policy references. This manual is workflow and
decision guidance.

Reference these when needed, but do not duplicate or edit them during ordinary
manual or prompt-library work:

- `configs/allowlist.yaml`: trusted-source domain tiers
- `configs/contradiction_policy.yaml`: contradiction normalization and ticket
  rules
- `configs/evidence_policy.yaml`: evidence levels and confidence rules
- `configs/first_slice_bridge_baselines.yaml`: tracked non-canonical bridge
  baseline for `crop_system_type`
- `configs/model_policy.yaml`: model-use policy by workflow stage
- `configs/promotion_policy.yaml`: candidate/provisional/accepted promotion
  gates
- `configs/rejection_rules.yaml`: source rejection and metadata-only rules
- `configs/source_registry.yaml`: citable source registry

Do not treat configs as prose docs to archive or rewrite unless a separate
config-governance pass explicitly approves that work.

## 11. Historical And Stale-Doc Handling

Older docs can be useful history. They should not be used as current truth
unless cross-checked against:

- this manual
- `docs/mvp_docs_source_of_truth_and_archive_inventory.md`
- `docs/mvp_current_truths_terminology_and_loophole_audit.md`

High-risk stale-doc categories:

- older one-level or three-level walkthroughs
- older roadmap or strategic review packets
- first-slice working-input and cost notes
- saleable-harvest planning notes that predate the current null-status boundary

Archive moves require a separate explicit archive pass. Do not move, delete,
rename, or archive files during ordinary MVP planning, manual, prompt-library,
or design passes.

## 12. Decision Gates

Treat a value as usable in a scenario when:

- it is canonical, approved in an approval batch, or a labelled candidate run
  as a range (low-confidence values are fine if labelled; firm them up when
  sensitivity shows they matter, Ajit 2026-12-01)

Put a new value or truth to Ajit when:

- it has a source, a source tier, a confidence with a reason, and a
  cross-check result; it then goes into the next approval batch as a
  candidate, never straight into canon

Validate with customers/advisors when:

- the integrity snapshot passes
- the current four-level walkthrough is enough for structured feedback
- the goal is to learn which outputs, labels, and inputs are credible or useful

Design first when:

- a new layer changes terminology, output shape, source-of-truth boundaries, or
  user-facing claims
- the work touches P2c, Mode B, seed-demo dashboard/report shape, harvest
  output, revenue, profitability, or business-consumer behavior

Implement only when:

- the design surface is narrow
- allowed files are explicit
- helper behavior and report integration boundaries are clear
- relevant tests or integrity checks are identified

Use deep research when:

- external evidence, cost inputs, parameter ranges, source trust, or
  context-dependent distinctions are needed
- a value might be promoted toward canon, provisional business assumptions, or
  reusable model structure
- a cost sensitivity run shows an input moves cost per kg and that input is
  low confidence

Stop when:

- a request needs fish/system safety, total operating cost, or basil saleable
  harvest claims that the current repo cannot support, or revenue or
  profitability outside a labelled scenario estimate
- `saleable_harvest_mass_kg` would be inferred from proxies
- historical docs conflict with current truth
- implementation scope would touch protected files without explicit approval

## 13. Next-Step Decision Rules

Pick the next piece of engine work by what most improves prediction:

- If a held-out validation metric misses, fix the model structure behind it
  before tuning a number, and log the miss as an open question (UQ ticket).
- If a cost sensitivity run ranks an input high and it is low confidence or
  single source, firm it up (research or supplier quote) before adding new
  components.
- If a location lacks a running price (electricity, water, feed, fingerlings,
  labour), source it per market and keep VAT/GST in and out.
- If a new component or species is needed, add it to the catalog as a
  candidate (`knowledge-vault/Project/How to Add Components.md`).
- If an opt-in model (fish growth, pH buffer, heat demand, grow lights)
  conflicts with a published system, raise a contradiction ticket rather than
  overwriting canon.

Still blocked unless Ajit asks for it:

- the farm go/no-go (shelved 2026-11-26)
- Mode B biomass-derived feeding mixed into Mode A
- revenue or profit claims outside a labelled scenario estimate
- populating `saleable_harvest_mass_kg` from proxies

## 14. Who Does What

- Ajit: sets direction, approves batched values and truths, merges PRs, tags
  save points from his PC, and runs the engine locally with `run.bat`.
- Coordinator (project chat): splits work into threads and summarises results.
- Work threads (Claude): one workstream, one branch and one PR each; do not
  edit files another open PR owns.
- Gatekeeper thread (Claude): reviews every PR for evidence, source
  reliability and feasibility, keeps the feasibility register, compiles the
  batched approval lists, and declares save points.
- Deep research: external evidence, parameters, prices, source discovery and
  source-trust comparisons, per market.

Earlier versions of this manual split work across ChatGPT, Codex and Pro.
That split is historical.

## 15. Work Session Rules

Default to review-first design before broad implementation, and prefer work
that produces a runnable end-to-end result over new planning documents.

Prefer this sequence for new model layers:

1. short design note or open-question ticket
2. isolated helper, opt-in by default
3. helper tests
4. wire into the simulation or configurator behind an option
5. validation against published systems (in-sample and held-out)
6. run note in `How to Run Locally.md` if a new run is added
7. integrity snapshot and full unit tests

Do not modify `src/build_runtime_from_knowledge.py` unless explicitly
instructed. Keep canon (`data/knowledge/**`) changes, code changes and vault
notes in separate commits.

End every session with knowledge capture (`AGENTS.md` section 6A): candidate
truths with reliability fields, a dated Simulation Findings Log entry, a dated
Decisions Log entry, the inbox sorted, and Status and Roadmap updated when
status changes.

Before any structural change to the vault (folders, tags, concepts, exporters,
graph settings), read `knowledge-vault/Project/Vault Structure Decisions.md`
and the Decisions Log, and add an entry to the record afterwards.

Report: touched files, the diff, the integrity snapshot and test result, and
git status. Commit and push only when asked.

## 16. Definitions Of Done

Model change done:

- new values are candidates with source, tier, confidence and cross-check
- the change is opt-in or its effect on existing runs is reported
- focused tests, the full unit tests and the integrity snapshot pass
- validation is re-run when the change touches a validated output
- knowledge capture is done in the vault

Design doc done:

- scope and non-goals are explicit
- source docs and implementation references are named
- allowed and blocked claims are clear
- recommended smallest future surface is stated
- no implementation or protected-file edits occurred

Helper done:

- helper has a narrow responsibility
- inputs and outputs are explicit
- forbidden claims remain excluded
- focused tests pass
- full integrity snapshot passes when relevant

Report integration done:

- helper is called only under approved input conditions
- missing-context labels remain visible
- demo JSON remains deterministic
- focused tests and full integrity snapshot pass

Demo walkthrough done:

- commands are listed
- actual output values are current
- plain-language explanation blocks unsafe claims
- customer/advisor discovery questions are included or referenced

Validation plan done:

- target audience is named
- questions are scoped to feedback, not proof of safety or profit
- current demo path and guardrails are referenced
- capture format for feedback is clear

Archive inventory done:

- current source-of-truth docs are identified
- stale, superseded, historical, do-not-move, and manual-review docs are
  separated
- no move, delete, rename, or archive commands are proposed
- protected paths remain unchanged

## 17. Recommended Immediate Next Actions

The live list is in `knowledge-vault/Project/Status and Roadmap.md` and
`knowledge-vault/Project/Feasibility Register.md`. As of 2026-12-02 the
themes are:

1. More held-out validation (basil, India and Netherlands sites) and fixing
   the structure behind any misses.
2. Firming up the inputs cost sensitivity ranks highest per market, with
   supplier quotes where shop listings are all there is.
3. Settling open questions that block a model choice (for example which
   alkalinity returns to credit in the pH buffer).

Do not start archive moves, Mode B implementation, the farm go/no-go, or
saleable-harvest population from this manual alone.
