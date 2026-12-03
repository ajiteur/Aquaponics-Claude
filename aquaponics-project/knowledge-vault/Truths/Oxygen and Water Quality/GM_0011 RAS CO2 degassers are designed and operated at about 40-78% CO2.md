---
fact_id: "GM_0011"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "karimi_2020_aquaeng_88_102042"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/growing_methods_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - water_quality
  - accepted
  - topic/oxygen-water-quality
  - topic/components-design
  - concept/dissolved-co2
  - concept/growing-methods
---

# GM_0011

> RAS CO2 degassers are designed and operated at about 40-78% CO2 removal per pass, gas-to-liquid ratios above 5 add little further removal, and in a forced-ventilated trickling filter each gram of CO2 removed at a gas-to-liquid ratio of 5 cost about 26.0 kJ of heat, 91% of it latent (evaporation).

## Context

- system: RAS trickling filter / degasser

## Source

- Source ID: `karimi_2020_aquaeng_88_102042`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal, Tier 1.)
- Confidence: medium. Reason: The 40-78% range is the paper's literature summary; the 66% packed-tower example and 60%/20% figures in Watten's course material (OWQ_0022) fall inside it. Heat figure is one unit at one site.
- Corroboration: corroborated; `karimi_2020_aquaeng_88_102042`, `watten_ista7_co2_control_slides`
- Certainty (GRADE): moderate; downgraded for indirectness (fish-farm degasser, not an aquaponic loop)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 019 A1: accepted as a truth
- Record: Approval Batches 019 and 020, approved as recommended (project chat 2026-12-03 04:20 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Dissolved CO2|Dissolved CO2]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
