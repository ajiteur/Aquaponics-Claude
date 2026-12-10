---
fact_id: "ADJ_0007"
domain: "chemistry"
topic: "pH and Alkalinity"
type: "process_relation"
confidence: "medium"
status: "provisional"
source_id: "brune_2018_world_aquaculture_alkalinity"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/adjacent_field_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - chemistry
  - candidate
  - topic/ph-alkalinity
  - concept/base-dosing
  - concept/nitrification-acidity
---

# ADJ_0007

> Brune (2018, World Aquaculture): [[Reference/Explainers/Nitrification|nitrification]] theory gives 'an alkalinity demand of 500 g of NaHCO3 per kg of 35-percent protein feed', but 'observed alkalinity demand in recirculating aquaculture systems is only 250 g/kg feed'; denitrification returns alkalinity, which 'can represent a 5-10 percent savings on the cost of feed' by cutting lime or water use.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system type: recirculating aquaculture with denitrification
- adjacent field: recirculating aquaculture

## Source

- Source ID: `brune_2018_world_aquaculture_alkalinity`
- Section: `article text`
- Source type: `trade_magazine_by_researchers`

## Reliability

- Source tier: tier_2
- Source gate: conditional (World Aquaculture Society magazine article by a university researcher.)
- Confidence: medium. Reason: Matches the repo's finding that real base use is far below stoichiometry (PHB_0003); denitrification removes nitrate that the plants need, so it fits a fish-only loop, not a coupled unit.
- Corroboration: corroborated; `brune_2018_world_aquaculture_alkalinity`, `rakocy_ista6_uvi_update`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/Alkalinity and Base Dosing|Alkalinity and Base Dosing]]
- [[Concepts/Acid from Nitrification|Acid from Nitrification]]
