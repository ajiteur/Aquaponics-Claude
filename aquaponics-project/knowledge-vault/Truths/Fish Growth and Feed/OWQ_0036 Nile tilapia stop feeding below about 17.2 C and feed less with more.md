---
fact_id: "OWQ_0036"
domain: "water_quality"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "srac_283"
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

# OWQ_0036

> Nile tilapia stop feeding below about 17.2 C and feed less with more disease at 10-16 C; the FAO bioenergetic model puts feeding at about 1 percent of maximum at 18.7 C, and tilapia do not spawn below 20 C.

## Context

- system: extension and bioenergetic model

## Source

- Source ID: `srac_283`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Extension and FAO (Tier 1).)
- Confidence: medium. Reason: Extension sheet and FAO model agree within about 1.5 C on where feeding stops.
- Corroboration: corroborated; `srac_283`, `fao_w5268e_bioenergetic_model`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 014 B1: accepted as a truth
- Record: Approval Batch 014, approved as recommended (project chat 2026-12-02 17:28 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Species/Tilapia|Tilapia]]
