# Project

The hub for how this project runs. These notes are written by hand (by you or Claude) and are not generated.

- [[Project/Project Rules|Project Rules]]: the rules every agent follows, in plain language
- [[Project/Status and Roadmap|Status and Roadmap]]: where things stand and what's next
- [[Project/Decisions Log|Decisions Log]]: choices made and why
- [[Project/Lessons for Agents|Lessons for Agents]]: process mistakes and their fixes. Every thread reads it first.
- [[Project/Prompt Template|Prompt Template]]: the form for research prompts and thread briefs, with a worked example
- [[Project/Glados Question Persona|Glados Question Persona]]: Glados, a prompt that asks new questions in Ajit's style and judges them; runs in [[Project/Persona Question Review 2026-12-06|Persona Question Review 2026-12-06]] and [[Project/Glados Review 2026-12-07 Tool Triggers|Glados Review 2026-12-07 Tool Triggers]]
- [[Project/Zotero|Zotero]]: the Zotero copy of all repo sources, how to import new sources, and the Obsidian citation link; [[Project/Truths Table.base|Truths Table]] lists every truth by status, tier and source
- [[Project/Tool Triggers|Tool Triggers]]: when to review a new tool or platform (Zotero, a database, farm records software and more); checked at each save point
- [[Project/Vault Structure Decisions|Vault Structure Decisions]]: why the vault is structured this way, what was rejected, and what to change when. Read before changing the structure.
- [[Inbox/Inbox|Inbox]]: drop anything here and Claude will sort it
- [[Project/How to Run Locally|How to Run Locally]]: run simulations and unit economics on your own PC
- [[Project/How to Add Components|How to Add Components]]: add parts, species and regions to the configurator
- Standard operating procedures: [[Project/SOP Fish Stocking|SOP Fish Stocking]], [[Project/SOP Fish Harvest|SOP Fish Harvest]], [[Project/SOP Plant Transplant|SOP Plant Transplant]], [[Project/SOP Plant Harvest|SOP Plant Harvest]]; parts per restock pattern in [[Project/Restock Patterns and Parts|Restock Patterns and Parts]]; how likely each problem is in [[Project/Problem Likelihood|Problem Likelihood]]; nursery rules in [[Project/Seedling Nursery Guide|Seedling Nursery Guide]]
- [[Learnings/Aquaponics MVP Operating Manual|Operating Manual]]: how work is done and what can be claimed
- [[Project/Feasibility Register|Feasibility Register]]: what the evidence supports building now (kept by the Gatekeeper)
- [[Project/Simulation Progress Tracker|Simulation Progress Tracker]]: which model pieces are built
- [[Project/Save Points|Save Points]]: tagged, known-good states of `main`
- [[Project/Game Design Proposal|Game Design Proposal]]: the direction for our own original game, with the [[Project/Reference Game Study|Reference Game Study]] behind it

## Approvals

- [[Project/Approvals/Approvals|Approvals]]: every approval batch and its outcome. New batches go in `Project/Approvals/`.

## How knowledge is split

| Kind | Where | Trust |
|---|---|---|
| Truths | [[Truths/Truths\|Truths]] | Evidence-backed. Accepted once reviewed; candidate until then. Generated from `data/knowledge/atomic_facts/`. |
| Simulation findings | [[Learnings/Simulation Findings Log\|Simulation Findings Log]] | What the model shows. Not canon, not observed data. |
| Decisions | [[Project/Decisions Log\|Decisions Log]] | Choices and their reasons. |
| Vault structure | [[Project/Vault Structure Decisions\|Vault Structure Decisions]] | How the vault and exporters are built, and why. |
| Inbox | [[Inbox/Inbox\|Inbox]] | Unsorted notes. |

## Related Notes

- [[Home|Home]]
