# AGENTS.md

This file defines safe operating rules for Claude Code, Codex and future agents
working inside `aquaponics-project/`. Claude Code loads it through the repo-root
`CLAUDE.md`.

## 0. North star

Build a thorough, evidence-first aquaponics knowledge and simulation engine, then
use it to make predictions and to decide whether a real farm is worth building.

- The near-term decision is a farm go/no-go, made with scenario estimates (see 1C).
- If a real farm is not viable, the same engine becomes the base for an original
  aquaponics simulation game.
- Keep the engine reusable for both paths. Prefer work that produces a runnable
  end-to-end result over new planning documents.

## 0A. Start of every work session

- Read `knowledge-vault/Project/Lessons for Agents.md` before you start. It
  lists process mistakes that happened before and the fix for each.
- At the end of the session, add any new process mistake and its fix to that
  note (see 6A).

## 1. Repo contract

- `data/knowledge/**` is canonical.
- `data/simulation/**` is derived runtime output.
- `docs/**` contains human-readable contracts, plans, and implementation notes.
- `knowledge-vault/**` is the human-readable navigation and note layer, not canonical machine truth.
- Do not modify `src/build_runtime_from_knowledge.py` unless explicitly instructed.
- Do not commit unless explicitly instructed.

## 1A. Decision-rule reference

- Use `docs/decision_rule_research_simulation_business_audit.md` when deciding whether a task should be handled as:
  - deep research / evidence review
  - simulation
  - business calculation
  - repo audit / compatibility check
- Use `docs/mvp_operating_manual_decision_playbook.md`,
  `docs/mvp_goal_drift_checklist.md`,
  `docs/mvp_current_truths_terminology_and_loophole_audit.md`, and
  `docs/mvp_prompt_library.md` for current MVP guardrails and prompt shaping.

## 1B. Current MVP house rules

Current MVP baseline:

- Mode A direct feed input.
- P1 TAN-N/NH3 context.
- P1.5 aeration/solids context.
- P2a selected feed + electricity operating-cost pressure.

Benchmark and seed-demo framing:

- Treat benchmark/seed-demo artifacts as public-evidence-inspired, scaled,
  scenario-augmented, and pre-customer unless a later approved source says
  otherwise.
- Do not treat benchmark scenarios as direct full-UVI reproduction, canon,
  customer validation, commercial proof, or real-world operating proof.
- If benchmark/seed-demo package artifacts are present, use them as current
  context only; do not make AGENTS.md depend on phase-specific report,
  prototype, fixture, or commit paths.

Non-negotiable blocked claims:

- Do not claim fish safety, system safety, aeration adequacy, oxygen-transfer
  capacity, total oxygen demand, solids-removal capacity, total operating cost,
  revenue, profitability, margin, ROI, payback, break-even, economic viability,
  commercial operability, customer validation, real-world operating proof, or
  known basil saleable harvest mass.

`saleable_harvest_mass_kg` rule:

- Do not infer, estimate, backfill, or populate `saleable_harvest_mass_kg`
  unless observed runtime output or explicitly reviewed manual input is
  approved for that scope.
- Do not infer it from standing biomass, daily gain, plant count,
  harvest-readiness labels, saleability labels, feed, water quality, solids,
  cost pressure, or benchmark basil context.

P2a cost-pressure boundary:

- P2a is selected feed + electricity operating-cost pressure only.
- It is not total operating cost, revenue, profitability, margin, economic
  viability, commercial operability, or commercial proof.

Terminology boundaries:

- TAN-N load is not concentration.
- TAN-N/NH3 chemistry context is not fish safety.
- Measured DO context is not aeration adequacy.
- Nitrification oxygen demand is not total oxygen demand or oxygen-transfer
  capacity.
- Dry-solids potential is not wet sludge, TSS, or solids-removal capacity.
- Fish-tank concentration scope is not whole-system average concentration.
- `crop_system_type` is context only; it must not activate saleability, pricing,
  buyer acceptance, product-form, or revenue logic by itself.

## 1C. Scenario-estimate mode

The blocked claims above stay blocked as claims of fact or proof. A scenario
estimate is the one allowed way to talk about revenue, cost, margin, payback,
break-even or viability, and only when all of these hold:

- The user has explicitly asked for a scenario estimate for that scope.
- Every input is either canonical, an explicitly reviewed manual input, or a
  user-supplied assumption, and each one is labelled with its origin.
- No price, wage, financing, utilization or market value is invented by the
  agent. Missing inputs stay missing and are reported as gaps.
- Results are given as ranges or sensitivity cases, never as a single
  authoritative number.
- Outputs carry `estimate_status: "scenario_estimate"` (or an equivalent visible
  label) and the wording "scenario estimate, not validated".
- Scenario estimates are never written into `data/knowledge/**` as canon.

For `saleable_harvest_mass_kg`, a scenario estimate may use a reviewed manual
value only after the user has approved that value for that scope. The approval
must be recorded next to the value (who, date, scope).

## 2. Global safety rules

- Prefer minimal diffs over broad rewrites.
- Do not touch unrelated files.
- Show diffs before any commit.
- If a file already satisfies the goal, report `no change needed`.
- Do not invent numeric values.
- Preserve meaningful context splits instead of flattening differences.
- Do not treat `data/simulation/**` as source-of-truth.
- Ignore `.obsidian/**` unless explicitly asked.
- Default mode is review-only or bounded edit with no commit.
- Commit only after explicit user instruction to commit.
- Staging must remain scoped; do not stage unrelated files.

## 2A. Path and shell discipline

- Assume the current working directory is the git repo root unless explicitly told otherwise.
- Use repo-relative paths only.
- Do not prepend `aquaponics-project/` when already operating from the repo root.
- Prefer exact file paths over guessed paths.
- If a referenced path is uncertain, stop and report the uncertainty instead of inventing one.
- On the user's Windows machine, `python` in PowerShell may be the Windows Store
  stub. Use `C:\Users\ajith\AppData\Local\Python\bin\python.exe` if `python`
  fails or opens the Store.
- If `rg` is unavailable, fall back to native shell search tools for the current environment rather than changing scope.

## 2B. Non-authoritative sources inside the repo

Unless explicitly asked, do not use these as proof of canonical requirements:

- `data/simulation/day_logs/**`
- `data/simulation/_sync_backups/**`
- temporary files
- debug logs
- generated patch files
- exported chat summaries
- copied temp review bundles
- `.obsidian/**`

These may be useful for diagnostics, but they are not canonical evidence.

## 2C. Cleanup-pass discipline

- In cleanup passes, prefer minimal edits over structural redesign.
- If a file or field already satisfies the goal, report `no change needed`.
- Do not broaden a cleanup pass into integration, migration, or schema redesign unless explicitly instructed.

## 3. Branching rules

- For branch-based experiments or risky automation, create a fresh branch first.
- Do not create a new branch for a simple review-only or bounded single-file edit unless explicitly asked.
- Use a separate branch for:
  - vault-linking experiments
  - business-layer cleanup passes
  - evidence/canon promotion passes
- Keep commits small and scoped.
- Do not mix:
  - vault note changes
  - business-layer schema changes
  - species/runtime/canonical knowledge changes
  in the same commit.

## 4. Evidence / canon agent rules

Use when reviewing corroboration PDFs, distilled packs, trust-policy files, and canonical repo files.

### Required workflow
1. Read current canonical files first.
2. Read the new evidence.
3. Normalize units and variable identity before comparing facts.
4. Preserve context tags such as:
   - system type
   - coupling mode
   - species
   - temperature regime
   - scale
   - architecture
5. Prefer `context_split` over contradiction when context differs.
6. If overlap still conflicts, draft a contradiction ticket rather than silently overwriting canon.
7. Stop before editing unless explicitly told `apply`.

### Do not
- Do not flatten context-dependent facts into one universal number.
- Do not promote derived runtime values back into canon.
- Do not change `src/build_runtime_from_knowledge.py` unless explicitly instructed.

## 5. Business-layer agent rules

Use for:
- `docs/business_layer_contract.md`
- `docs/business_layer_plan.md`
- `data/knowledge/business/**`

### Required workflow
1. Treat business files as canonical scaffolding, not live integration code.
2. Keep schemas simple and business-readable.
3. Prefer placeholder structures over invented numbers.
4. Keep deferred paths explicit and consistent.
5. Keep provenance repo-addressable where possible.
6. Keep `risk_penalty_models.json` draft until vocabularies are normalized.
7. If a field or file already satisfies the goal, report `no change needed`.
8. When a business field has an unresolved basis, mark it as a schema-choice TODO rather than hiding uncertainty inside a mixed field name or unit string.
9. Keep optional or deferred business paths explicit with a consistent activation pattern.
10. Reconcile contract-level required inputs against rule-level optional fields; do not silently promote optional fields to required.

### Do not
- Do not add runtime sync logic.
- Do not add migration code.
- Do not add consumer updates.
- Do not infer prices, wages, financing assumptions, or utilization from general knowledge.

## 6. Vault-linking agent rules

Use for `knowledge-vault/**/*.md` only.

### Required workflow
1. Touch markdown notes only.
2. Ignore `.obsidian/**`.
3. Find:
   - orphan notes
   - zero-outbound-link notes
   - obvious plain-text mentions of existing note titles
   - weak hub notes
4. Apply only minimal wikilink improvements.
5. Prefer hub-note links over many low-value cross-links.
6. Add at most 1 to 3 links per note in a single pass.
7. Show diffs only and stop without commit.

### Do not
- Do not rewrite prose unless needed to add a link.
- Do not auto-link ambiguous note titles.
- Do not touch business-layer files, code, or simulation files.
- If the exact wikilink already exists, report `no change needed`.
- Do not add duplicate `Related Notes` sections.

## 6A. Knowledge capture (end of every work session)

The user reads the project in Obsidian, so every work session ends with a learning
capture. Keep the five kinds of knowledge separate:

1. **Truths** (evidence-backed): add facts to `data/knowledge/atomic_facts/` with
   `status: "provisional"` and `provisional_reason: "candidate_pending_user_review"`,
   then run `python src/export_truths_to_vault.py`. Only the user promotes a fact to
   `accepted`. Never hand-edit notes under `knowledge-vault/Truths/`.
2. **Simulation findings**: add a dated entry to
   `knowledge-vault/Learnings/Simulation Findings Log.md`, labelled as scenario
   estimates. Never record simulation output as a truth.
3. **Decisions**: add a dated entry to `knowledge-vault/Project/Decisions Log.md`
   with the decision, the reason, and who decided.
4. **Inbox**: sort items in `knowledge-vault/Inbox/` into the three above, answer
   questions, and remove sorted items.
5. **Lessons for agents**: add each new process mistake (git, PR, naming,
   approval or vault workflow) and its fix to
   `knowledge-vault/Project/Lessons for Agents.md`. Model and evidence findings
   do not go there.

**Tag every learning with what it contributes to.** Every truth carries
`contributes_to` in its JSON: `topics` (one or more from the list in
`src/truth_tags.py`; the first is its main topic and picks its vault folder),
`concepts` (one or more from `CONCEPTS` in `src/truth_tags.py`, picked by reading
the truth; the rule never fills them), `species` and `markets` (empty when not
specific), and `tag_basis`
(`keyword_rule` or `reviewed`). Run `python src/truth_tags.py --fill` to tag new
truths by rule, then correct the tags and set `tag_basis: "reviewed"` where the
rule is wrong. Every dated Simulation Findings Log entry starts with a
`Tags:` line in the same vocabulary (`#topic/...`, `#species/...`,
`#market/...`). `tests/test_truth_tags.py` fails on an untagged truth or entry.
Tags say where a learning is used; they are not evidence and never change a value.
Optional evidence fields, checked by the same test when present: `qualifiers`
(conditions such as `temperature_c`, `ph`, `species`, `life_stage`,
`system_type`), `rank` (`preferred`, `normal`, `deprecated`) and `certainty`
(GRADE `level` plus named `downgrades`). Setting or changing them is a candidate
change for the user's approval, like any value.

**Reliability check for every new learning.** Before a truth or a manual input
(price, rate, cost) is saved, check the source and look for corroboration, then
record the result next to the value:

- `source_metadata.source_tier`: `tier_1`, `tier_2` or `tier_3`, per the Trusted
  Source Map and Source Trust Policy PDF in the repo root.
- `review_metadata.source_gate` (`trusted` or `conditional`) and
  `source_gate_reason`.
- `confidence` (`high`, `medium` or `low`) and `review_metadata.confidence_reason`.
- `review_metadata.corroboration`: `{"status": "corroborated" | "single_source" |
  "conflicting", "source_ids": [...]}`. Conflicts get a contradiction ticket (see 4).

Tier 3 or single-source items stay `provisional` unless Tier 1 or 2 sources
corroborate them. Unknown fields are written as missing, never guessed. The vault
export shows these fields, and shows "not recorded" where one is missing.

Also update `knowledge-vault/Project/Status and Roadmap.md` when status changes.
**Structural changes to the vault.** Before changing how the vault or its
exporters are organised (folders, note types, tags, concepts, canon fields,
graph settings), read `knowledge-vault/Project/Vault Structure Decisions.md` and
the Decisions Log, so a rejected option or past mistake is not repeated. After
the change, add a dated entry to that record: what was done, why, alternatives
rejected, mistakes made, future suggestions with their triggers, and sources
consulted.

`knowledge-vault/.obsidian/` is not tracked, because Obsidian rewrites it. Shared
Obsidian settings (graph colours and filters) are edited in `obsidian-defaults/`
and copied in by `python scripts/setup_obsidian.py`.

Hand-written vault notes: `Home.md`, `Project/**`, `Inbox/**`, `Learnings/Simulation
Findings Log.md`. Generated vault notes: `Truths/**`, `Atomic Truths/**`,
`Components/**`, `Concepts/**`, `Species/**`, `Markets/**`, `Sources/Source Register.md`,
`Learnings/contradictions_log.md`, `Learnings/Swap Trade-offs.md`, `Learnings/Knowledge Coverage.md`, `Ontology/**`. After a canon or
catalog change, run `src/truth_tags.py --fill`, then re-run `src/export_truths_to_vault.py`, `src/export_registers_to_vault.py`,
`src/export_catalog_to_vault.py`, `src/export_hubs_to_vault.py` and
`src/export_coverage_to_vault.py` (a thin node, under 3 truths, needs a written reason there). After an ontology or
species-catalog change, run `src/export_ontology.py` (see `docs/ontology_contract.md`). Approval batches
live in `Project/Approvals/`.
Knowledge-capture commits stay separate from code and canon commits.

## 7. Automation ladder

Use this progression:

### Level 1 — review only
- audit files
- classify issues
- show diffs only

### Level 2 — bounded edit
- edit scoped files
- show exact diff
- stop without commit

### Level 3 — branch experiment
- create fresh branch
- run bounded automation
- show final diff
- stop without commit

### Level 4 — subagents (future)
Only introduce subagents after rules are stable and repeatable.

Candidate future subagents:
- evidence-canon reviewer
- business-layer cleanup reviewer
- vault-linking/navigation reviewer

## 7A. Plan first

- Make a short plan before you build when:
  - the user asks for the next step or the priority, or
  - the work is large: more than one PR, a new model, a structural vault
    change, or a change to canon or rules.
- The plan gives: the options, the recommended priority with the reason, and
  one check for each step (`1. step -> verify: check`).
- Send the plan to the user for approval. Do not build until the user approves.
- Small tasks (one file, one fix, one answer) skip the plan.

## 8. Commit rules

One merge and one approval a day (user rule, 2026-12-08):

- A thread opens its PR against `main` and reports it ready. It does not ask the user to merge.
- The Gatekeeper folds all ready PRs into one combined PR a day, with one approval list for all new batches.
- The Gatekeeper sends the daily PR and list at 17:00 Europe/Amsterdam (user, 2026-12-08).
- The user merges that PR and answers that list once a day.

Before commit:
- confirm scope
- confirm no unrelated files are staged
- confirm diff is readable
- confirm tests/checks relevant to that change have run
- commit only after explicit instruction

## 8A. Verification rules

- Run only the checks relevant to the scoped change.
- Prefer the smallest useful verification step.
- Do not expand verification scope unless a failure suggests it is necessary.
- If a required tool is unavailable in the environment, report that clearly instead of faking verification.
- For snapshot-based tests, update fixtures only when the approved canonical or generated output has intentionally changed.

## 8B. MVP verification pattern

For MVP tasks, prefer this three-step verification pattern unless the user gives
a narrower or broader validation set:

1. Integrity snapshot: usually `python scripts/check_mvp_integrity.py --quick`;
   use `--full` before major roadmap, external-facing, or implementation
   decisions.
2. Artifact-specific validation: run the focused test, JSON check, section
   audit, value audit, language audit, or static-prototype audit that matches
   the changed artifact.
3. Scope hygiene: show the relevant diff, protected-path diff or name-only
   check, `git status --short`, and `git diff --cached --name-only` before any
   commit.

A passing integrity snapshot means the configured checks passed. It does not
prove safety, validation, revenue, profitability, commercial operability,
real-world operation, or basil saleable harvest output.

## 9. Output style for agents

Unless told otherwise:
- start with a short state summary
- list touched files
- show exact diff
- show any verification run
- stop with `no commit`

## 9A. Writing style (ASD-STE100)

Use the principles of ASD-STE100 Simplified Technical English for:
operating procedures, how-to notes, status updates, PR descriptions, decision
and lessons entries, and all messages to the user.

- Keep sentences short: 20 words or fewer for instructions, 25 words or fewer
  for descriptions.
- Write one instruction in each sentence. Put the action first.
- Use the active voice. Say who or what does the action.
- Use simple, common words. Use each word with one meaning only.
- Use one term for one thing. Use the terms in
  `knowledge-vault/Reference/Glossary and Naming Conventions.md`.
- Technical names (species, chemicals, units, file names) are allowed.
- Keep paragraphs to 6 sentences or fewer. Use lists for steps.
- Put a warning or a limit before the step it applies to.

Do not apply these rules to truth notes, research notes, source quotes or
canonical text. There, keep the exact scientific wording, and quote sources
word for word. Do not rewrite existing notes only to change their style.

## 9B. Prompts for agents

Write research prompts and thread briefs with
`knowledge-vault/Project/Prompt Template.md`: role and goal, rules with a
reason each, data in its own tags apart from instructions, and one example.

## 10. Prompt compression rule

- Future prompts may rely on this AGENTS.md for stable repo guardrails, MVP
  blocked claims, benchmark framing, and standard verification posture.
- Prompts should still specify task-specific goal, allowed files, references,
  validation, stop rules, output format, and commit policy.
- Do not put one-off task instructions, phase percentages, commit hashes, exact
  demo values, exact benchmark values, seed-demo artifact paths, or transient
  milestone details into AGENTS.md.
