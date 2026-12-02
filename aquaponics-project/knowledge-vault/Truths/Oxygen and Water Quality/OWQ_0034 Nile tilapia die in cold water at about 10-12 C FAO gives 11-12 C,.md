---
fact_id: "OWQ_0034"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "fao_nile_tilapia_fact_sheet_rakocy"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-02"
tags:
  - truth
  - water_quality
  - accepted
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/water-temperature-limits
  - concept/fish-temperature-response
  - species/tilapia
---

# OWQ_0034

> Nile tilapia die in cold water at about 10-12 C: FAO gives 11-12 C, SRAC 282 about 10 C, and a cold-tolerance trial found mean temperature at death of 10.1 and 9.0 C (range 13.6 down to 7.5 C), with fish under 5 g dying first.

## Context

- system: species fact sheets and a cold-tolerance trial

## Source

- Source ID: `fao_nile_tilapia_fact_sheet_rakocy`
- Section: `unknown`
- Source type: `official_species_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO and extension (Tier 1) plus a conference trial.)
- Confidence: medium. Reason: Three independent sources agree on about 10-12 C; the limit depends on size and prior acclimation. A point where fish died, not an operating range or fish safety.
- Corroboration: corroborated; `fao_nile_tilapia_fact_sheet_rakocy`, `srac_282`, `charo_karisa_ista6_cold_tolerance`
- Certainty (GRADE): moderate; downgraded for imprecision (wide range or few data points)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 014 B1: accepted as a truth
- Record: Approval Batch 014, approved as recommended (project chat 2026-12-02 17:28 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Tilapia|Tilapia]]
