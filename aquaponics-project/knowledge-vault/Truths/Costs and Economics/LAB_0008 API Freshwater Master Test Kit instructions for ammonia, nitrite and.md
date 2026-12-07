---
fact_id: "LAB_0008"
domain: "operations"
topic: "Costs and Economics"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "api_freshwater_master_test_kit"
source_tier: "tier_3"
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
---

# LAB_0008

> API Freshwater Master Test Kit instructions: for ammonia, nitrite and nitrate, 'Wait 5 minutes for the color to develop.'

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: Colour test kit (aquarium and aquaponics)

## Source

- Source ID: `api_freshwater_master_test_kit`
- Section: `unknown`
- Source type: `product_instructions`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Maker's instructions; sets the minimum wait, not the work time.)
- Confidence: medium. Reason: The 5 min wait per colour test agrees with about 15 min for a weekly test set (LAB_0003) when the tests run side by side.
- Corroboration: corroborated; `api_freshwater_master_test_kit`, `central_baltic_2023_aquaponics_compendium`
- Certainty (GRADE): moderate; downgraded for indirectness (wait time, not hands-on time)
- Rank: not recorded
- Qualifiers: system type any, scale any

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Labour|Labour]]
