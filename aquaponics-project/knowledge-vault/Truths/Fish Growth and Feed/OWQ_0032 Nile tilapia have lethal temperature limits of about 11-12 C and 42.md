---
fact_id: "OWQ_0032"
domain: "water_quality"
topic: "Fish Growth and Feed"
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
  - topic/fish-growth-feed
  - topic/oxygen-water-quality
  - concept/fish-temperature-response
  - concept/water-temperature-limits
  - species/tilapia
---

# OWQ_0032

> Nile tilapia have lethal temperature limits of about 11-12 C and 42 C, a preferred range of 31-36 C and a growth optimum of 27-29 C in culture.

## Context

- system: species fact sheets

## Source

- Source ID: `fao_nile_tilapia_fact_sheet_rakocy`
- Section: `unknown`
- Source type: `official_species_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO and extension (Tier 1).)
- Confidence: medium. Reason: Growth optimum agrees across SRAC 282 and NMSU; lethal and preferred ranges from one FAO sheet; preference vs culture optimum is a context split.
- Corroboration: corroborated; `fao_nile_tilapia_fact_sheet_rakocy`, `srac_282`, `nmsu_cr_680`
- Certainty (GRADE): moderate; downgraded for imprecision (wide range or few data points)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 013 C1: accepted as a truth
- Record: Approval Batch 013, approved as recommended (project chat 2026-12-02 16:53 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Species/Tilapia|Tilapia]]
