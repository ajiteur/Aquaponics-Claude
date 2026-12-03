---
fact_id: "WAT_0025"
domain: "environment"
topic: "Energy and Climate"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "iima_2009_11_04_sharan"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - environment
  - candidate
  - topic/energy-climate
  - concept/water-use
  - concept/greenhouse-cooling
  - market/india
---

# WAT_0025

> For a 120 m2 greenhouse in hot semi-arid Kutch (June), fan-pad cooling was computed to need about 5-7 mm of water per day (about 600-840 L/day), while measured fogging used 100-108 L over the day, one third to one fifth of the fan-pad need.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: 120 m2 greenhouse, fan-pad (computed) and fogging (measured)
- location: Kothara, Kutch, Gujarat, India (hot semi-arid)

## Source

- Source ID: `iima_2009_11_04_sharan`
- Section: `unknown`
- Source type: `business_school_working_paper`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Working paper, not peer reviewed (Tier 3); wrong climate region for Karnataka.)
- Confidence: low. Reason: The fan-pad figure is a calculation, not a measurement; the fogging figure is measured. Same author's 2007 paper gives 350-500 L/day for a fan-pad (computed) and 18 L/h fogging. The order agrees with Sabeh 2011 (peak 11 L/m2/day).
- Corroboration: corroborated; `iima_2009_11_04_sharan`, `iima_2007_09_04_sharan`, `sabeh_2011_tasabe_54_1069`
- Certainty (GRADE): low; downgraded for risk_of_bias (working paper), indirectness (computed fan-pad need, arid site)
- Rank: not recorded
- Qualifiers: system type greenhouse, location India (Gujarat)

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
- [[Markets/India|India]]
