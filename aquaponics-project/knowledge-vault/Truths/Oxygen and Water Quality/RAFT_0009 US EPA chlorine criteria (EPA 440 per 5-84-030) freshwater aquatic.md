---
fact_id: "RAFT_0009"
domain: "operations"
topic: "Oxygen and Water Quality"
type: "threshold"
confidence: "high"
status: "accepted"
source_id: "epa_440_5_84_030_chlorine"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/raft_bed_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - operations
  - accepted
  - topic/oxygen-water-quality
  - topic/components-design
  - concept/maintenance-materials
---

# RAFT_0009

> US EPA chlorine criteria (EPA 440/5-84-030): freshwater aquatic life 'should not be unacceptably affected' if the 'four-day average concentration of total residual chlorine does not exceed 11 ug/L' and the 'one-hour average concentration does not exceed 19 ug/L' more than once every three years on average.

## Context

- system: freshwater aquatic life

## Source

- Source ID: `epa_440_5_84_030_chlorine`
- Section: `unknown`
- Source type: `official_reference_table`

## Reliability

- Source tier: tier_1
- Source gate: trusted (National water quality criteria document.)
- Confidence: high. Reason: A protective criterion for all freshwater life, not a tilapia LC50; no tilapia chlorine LC50 was read in this pass (gap). FAO TP 589 also asks for chlorine to dissipate before fish go in (PRB_0004).
- Corroboration: corroborated; `epa_440_5_84_030_chlorine`, `fao_tp589_dwc_reproduction`
- Certainty (GRADE): high; downgraded for indirectness (general freshwater criterion, not tilapia-specific)
- Rank: not recorded
- Qualifiers: system type ambient freshwater, species all freshwater aquatic life

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 049 A9: accept RAFT_0009
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
