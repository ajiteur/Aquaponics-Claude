---
fact_id: "LAB_0005"
domain: "operations"
topic: "Costs and Economics"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "courtens_2022_organic_harvest_manual"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/labour_task_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/costs-economics
  - concept/labour
  - species/basil
  - species/coriander
  - species/lettuce
---

# LAB_0005

> Courtens, The Northeast Organic Vegetable Grower Harvest Manual (2022), harvest rates from participating growers: basil 'Cut individual stems with scissors', '60 bunches per hour @ approximately 150-400 hrs. per acre', 24 bunches per box; cilantro '3 - 4 bins per hour per person depending on quality of the crop'; head lettuce washing '150 - 240 heads per person per hour'; salad mix harvest '4-5 bins (8 lbs. per bin) per person per hour'. No bunch or bin mass is given for basil or cilantro.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: Field organic vegetables
- location: US Northeast

## Source

- Source ID: `courtens_2022_organic_harvest_manual`
- Section: `unknown`
- Source type: `grower_manual`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Grower-reported rates in a SARE-funded manual; field crops, not rafts.)
- Confidence: low. Reason: Field context and no bunch mass, so the basil and cilantro rates cannot be turned into hours per kg. Kept as a context check.
- Corroboration: single_source; `courtens_2022_organic_harvest_manual`
- Certainty (GRADE): low; downgraded for indirectness (field crops, not aquaponic rafts)
- Rank: not recorded
- Qualifiers: system type field, organic, scale commercial vegetable farms, location US Northeast

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Labour|Labour]]
- [[Species/Basil|Basil]]
- [[Species/Coriander|Coriander]]
- [[Species/Lettuce|Lettuce]]
