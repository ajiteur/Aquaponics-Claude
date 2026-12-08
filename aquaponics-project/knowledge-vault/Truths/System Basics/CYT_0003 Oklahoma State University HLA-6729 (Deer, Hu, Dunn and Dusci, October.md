---
fact_id: "CYT_0003"
domain: "operations"
topic: "System Basics"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "okstate_nitrification_media_bed"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/cycle_timeline_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - operations
  - accepted
  - topic/system-basics
  - topic/nitrogen-cycle
  - concept/nitrification
  - concept/seedling-nursery
---

# CYT_0003

> Oklahoma State University HLA-6729 (Deer, Hu, Dunn and Dusci, October 2021), media-bed aquaponics start-up steps: with fish, 'Dechlorinate water for two to three days by letting water sit with consistent aeration' and 'Add seedlings when ammonia reaches >= 4 parts per million'; without fish, after nitrates reach 40 to 50 ppm and ammonia and nitrite are 0 to 0.25 ppm, 'Add fish and plants to the system'; 'at least four weeks is needed to experience [[Reference/Explainers/Nitrification|nitrification]] before growing anything'.

## Context

- system: media-bed aquaponics
- phase: start-up

## Source

- Source ID: `okstate_nitrification_media_bed`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University extension fact sheet; read in the PDF text through the web-fetch tool. BFS_0006 already cites its cycling times; this truth adds the dechlorination and planting order.)
- Confidence: medium. Reason: The 2-3 day dechlorination matches FAO TP 589 (PRB_0004, at least two days); UMD says 24 h of circulation (CYT_0005). Plants with the fish after a fishless cycle matches FAO (CYT_0006) and Stellenbosch (CYT_0004). Media bed, not raft.
- Corroboration: corroborated; `okstate_nitrification_media_bed`, `fao_tp589_somerville_2014`, `umd_em_2023_0698_low_cost_aquaponics`
- Certainty (GRADE): moderate; downgraded for indirectness (media-bed unit, not raft)
- Rank: not recorded
- Qualifiers: system type media-bed aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 054 A3: accept CYT_0003
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
