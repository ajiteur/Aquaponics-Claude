---
fact_id: "OWQ_0037"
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

# OWQ_0037

> Nile tilapia grow best at about 27-32 C: SRAC 283 gives 29.4-31.1 C with growth about three times that at 22 C, the FAO bioenergetic model has its feeding optimum at 32.4 C (lower limit 18.7, upper 39.7 C), and a 26/28/30 C trial grew fish best at 30 C.

## Context

- system: extension, pond model and tank trial

## Source

- Source ID: `srac_283`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Extension, FAO and peer-reviewed (Tier 1).)
- Confidence: medium. Reason: Four sources overlap at about 27-32 C; SRAC 282 tank guidance (27-29 C, OWQ_0032) sits at the low end: context split by source, not a conflict. The FAO model was calibrated on ponds.
- Corroboration: corroborated; `srac_283`, `fao_w5268e_bioenergetic_model`, `hamed_2024_bmc_vet_res`, `srac_282`
- Certainty (GRADE): moderate; downgraded for indirectness (other species, system, scale or water than coupled tilapia aquaponics)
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
