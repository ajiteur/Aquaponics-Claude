---
fact_id: "OWQ_0021"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "watten_ista7_co2_control_slides"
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
  - topic/fish-growth-feed
  - concept/dissolved-co2
  - species/tilapia
---

# OWQ_0021

> Fish respiration releases about 1.38 g CO2 per g O2 consumed; the 60 mg/L CO2 operational level often quoted for tilapia rests on unpublished data.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS

## Source

- Source ID: `watten_ista7_co2_control_slides`
- Section: `unknown`
- Source type: `course_material`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Course slides citing unpublished data, Tier 2.)
- Confidence: low. Reason: The 1.38 ratio is stoichiometry (44/32); the 60 mg/L level is a context split with Hamad 2024 (metabolic effects from 10 mg/L, PHB_0012) and SRAC's under-20 guidance.
- Corroboration: conflicting; `watten_ista7_co2_control_slides`, `hamad_2024_aquaculture_590_741038`, `srac_452`
- Certainty (GRADE): low; downgraded for inconsistency (sources disagree or use different bases), risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Dissolved CO2|Dissolved CO2]]
- [[Species/Tilapia|Tilapia]]
