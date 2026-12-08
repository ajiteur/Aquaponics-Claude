---
fact_id: "LAB_0007"
domain: "operations"
topic: "Costs and Economics"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "uky_ccd_hydroponic_lettuce_2024"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/labour_task_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - operations
  - accepted
  - topic/costs-economics
  - concept/labour
  - species/lettuce
---

# LAB_0007

> University of Kentucky Center for Crop Diversification, Hydroponic Lettuce (2024): 'Labor needs per 3,000-square foot greenhouse with eight turns (harvests) may average about 1,500 hours per year', 'or slightly more than 180 hours per turn'.

## Context

- system: Hydroponic greenhouse lettuce
- location: Kentucky, USA

## Source

- Source ID: `uky_ccd_hydroponic_lettuce_2024`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University extension crop profile.)
- Confidence: medium. Reason: 1,500 h / 279 m2 = 5.4 h/m2/yr (our arithmetic), between the Hawaii (2.0) and UVI (14.6) rates; no fish.
- Corroboration: corroborated; `uky_ccd_hydroponic_lettuce_2024`, `heidemann_bailey_2015_uvi_economics`, `tokunaga_2015_hawaii_aquaponics_economics`
- Certainty (GRADE): moderate; downgraded for imprecision (whole-greenhouse average, no task split)
- Rank: not recorded
- Qualifiers: system type hydroponic greenhouse, scale 3,000 sq ft (279 m2), species lettuce

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 052 A7: accept LAB_0007
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Labour|Labour]]
- [[Species/Lettuce|Lettuce]]
