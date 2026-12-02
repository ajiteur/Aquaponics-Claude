---
fact_id: "PHB_0005"
domain: "operations"
topic: "pH and Alkalinity"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "srac_454"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/ph_buffer_facts.json"
approved_by: "Ajit"
approved_date: "2026-11-26"
tags:
  - truth
  - operations
  - accepted
  - topic/ph-alkalinity
  - concept/base-dosing
---

# PHB_0005

> Aquaponics guidance keeps alkalinity at or above about 100 mg/L as CaCO3 (SRAC 454, NMSU; Texas A&M gives 50 to 150, preferably above 100) and never uses sodium bicarbonate, to keep sodium below about 50 mg/L.

## Context

- system: coupled aquaponics, general extension guidance

## Source

- Source ID: `srac_454`
- Section: `water quality, pH`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (USDA-SRAC extension, corroborated by university extension and FAO 589.)
- Confidence: medium. Reason: Stated targets, not tested in trials.
- Corroboration: corroborated; `srac_454`, `nmsu_cr_680`, `texas_am_masabni_sink`, `fao_tp_589`
- Certainty (GRADE): moderate; downgraded for imprecision (reason not classified; see confidence reason)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-11-26.
- Scope: truth PHB_0005 (C1: Tier 1, medium or high, corroborated)
- Record: Approval Batch 006, approved as recommended (thread message 2026-11-26 23:13 Europe/Amsterdam)

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/Alkalinity and Base Dosing|Alkalinity and Base Dosing]]
