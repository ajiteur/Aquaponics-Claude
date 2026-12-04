---
fact_id: "FST_0013"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "fao_x5744e_kepenyes_varadi_aeration"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/oxygen-water-quality
  - concept/oxygen-demand
  - concept/fish-life-stages
  - species/common_carp
---

# FST_0013

> An FAO aeration chapter tabulates common carp oxygen consumption as 1,921 mg O2/kg/day for fed 806 g fish at 12 C (Nakanishi and Itazawa 1974) and 1,200 mg O2/kg/day at 20 C (Houston 1973, size and feeding not given), about 80 and 50 mg O2/kg/h (our arithmetic), and states that in identical conditions smaller fish consume more oxygen per kg.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: literature table in an aquaculture engineering manual

## Source

- Source ID: `fao_x5744e_kepenyes_varadi_aeration`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO manual chapter, but it cites 1970s studies second-hand and gives no size for one value.)
- Confidence: low. Reason: Only carp values by condition found; second-hand, cool water, one size; not enough for a size-by-temperature curve.
- Corroboration: single_source; `fao_x5744e_kepenyes_varadi_aeration`
- Certainty (GRADE): very low; downgraded for risk_of_bias (second-hand values from 1970s studies), imprecision (size missing for one value), indirectness (cool water only)
- Rank: not recorded
- Qualifiers: species common_carp, temperature c 12, 20

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Species/Common Carp|Common Carp]]
