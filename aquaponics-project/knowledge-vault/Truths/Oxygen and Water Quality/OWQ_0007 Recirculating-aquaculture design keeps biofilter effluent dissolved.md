---
fact_id: "OWQ_0007"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "ebeling_ista7_biofiltration_overview"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/oxygen-water-quality
  - topic/nitrogen-cycle
  - concept/dissolved-oxygen-needs
  - concept/nitrification
---

# OWQ_0007

> Recirculating-aquaculture design keeps biofilter effluent dissolved oxygen at 2 mg/L or more; ammonia oxidisers are barely affected above 2 mg/L while Nitrobacter growth declines below 4 mg/L, so low biofilter oxygen is likely to show first as nitrite build-up.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS biofilter

## Source

- Source ID: `ebeling_ista7_biofiltration_overview`
- Section: `unknown`
- Source type: `course_material`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Short-course material by a recognised RAS author, Tier 2.)
- Confidence: medium. Reason: Course material citing two design originals; agrees with the existing canon nitrifier threshold (<2 mg/L inefficient). The nitrite-first reading is an inference.
- Corroboration: corroborated; `ebeling_ista7_biofiltration_overview`, `pump_aeration_models_do_operational_thresholds`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: system type biofilter

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
