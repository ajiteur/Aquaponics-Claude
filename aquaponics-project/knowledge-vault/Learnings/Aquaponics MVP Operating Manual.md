# Aquaponics MVP Operating Manual

## Purpose

This note makes the current Aquaponics MVP operating manual visible in the
knowledge vault.

Use it as a pointer into the repo docs, not as the source of truth.

## Source-of-Truth Link

Repo source of truth:

- `docs/mvp_operating_manual_decision_playbook.md`

Supporting current-state references:

- `docs/mvp_current_truths_terminology_and_loophole_audit.md`
- `docs/mvp_docs_source_of_truth_and_archive_inventory.md`
- `scripts/check_mvp_integrity.py`

## Current Focus

- The farm go/no-go is shelved (Ajit, 2026-11-26). The priority is the
  strongest possible simulation for the Netherlands and India in parallel,
  cost-first, with component swaps and trade-offs.
- Current numbers, weak spots and next steps: [[Project/Status and Roadmap|Status and Roadmap]].
- Running the engine locally: [[Project/How to Run Locally|How to Run Locally]].

## Current MVP Spine

- Mode A: direct feed input and load-only outputs.
- P1: TAN-N concentration and NH3 chemistry context.
- P1.5: aeration and solids context.
- P2a: selected feed and electricity operating-cost pressure.

## Integrity Check Commands

Quick check:

```powershell
python scripts/check_mvp_integrity.py --quick
```

Full check:

```powershell
python scripts/check_mvp_integrity.py --full
```

## What PASS Means

`PASS` means the runner found the expected current MVP state for its configured
checks.

It does not prove field validation, fish safety, system safety, profitability,
revenue, total operating cost, or basil saleable output.

## What FAIL Means

`FAIL` means stop and inspect the failing section before using the repo for a
roadmap, demo, prompt-library, validation, or external-facing decision.

Do not weaken guardrails to make a failure pass.

## Current Guardrails

Do not claim:

- fish or system safety
- aeration adequacy
- total operating cost
- revenue or profitability, except as a labelled scenario estimate
  (AGENTS.md 1C: Ajit asked for it, sourced inputs, ranges, "scenario
  estimate, not validated")
- basil saleable harvest
- that the model is validated; name in-sample or held-out results instead

Do not infer or populate `saleable_harvest_mass_kg` unless observed runtime
output or explicit reviewed manual input exists.

## Who Does What

- Ajit: direction, batched approvals, merges, save-point tags, local runs.
- Coordinator: splits work into threads.
- Work threads (Claude): one branch and one PR each.
- Gatekeeper thread (Claude): reviews every PR, compiles approval batches,
  declares save points.
- Deep research: external evidence and per-market prices.

The older ChatGPT / Codex / Pro split is historical.

## Vault structure

Before changing how the vault is organised (folders, tags, concepts, exporters, graph settings), read [[Project/Vault Structure Decisions|Vault Structure Decisions]] and the [[Project/Decisions Log|Decisions Log]], then add an entry to the record afterwards.

## Reminder

This Obsidian note is not the source of truth.

The repo doc is the source of truth:

- `docs/mvp_operating_manual_decision_playbook.md`

Do not update this note instead of updating the repo manual.

