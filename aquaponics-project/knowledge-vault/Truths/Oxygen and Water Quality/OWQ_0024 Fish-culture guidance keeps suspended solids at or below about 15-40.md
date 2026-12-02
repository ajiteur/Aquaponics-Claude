---
fact_id: "OWQ_0024"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "ebeling_vinci_ista7_solids_control_slides"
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
  - concept/suspended-solids
  - species/tilapia
---

# OWQ_0024

> Fish-culture guidance keeps suspended solids at or below about 15-40 mg/L (Alabaster & Lloyd up to 25, FIFAC under 15, Muir 20-40); tilapia reportedly grow well above 100 mg/L, but only anecdotally, and no numeric limit exists for plant roots.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS and aquaponics

## Source

- Source ID: `ebeling_vinci_ista7_solids_control_slides`
- Section: `unknown`
- Source type: `course_material`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Course slides, Tier 2.)
- Confidence: low. Reason: Secondary compilation of older guidance; the tilapia figure is anecdote; SRAC 454 only says solids on roots cause oxygen-free zones.
- Corroboration: conflicting; `ebeling_vinci_ista7_solids_control_slides`, `srac_454`
- Certainty (GRADE): low; downgraded for risk_of_bias (read from abstract, summary or secondary citation, full methods not checked), inconsistency (sources disagree or use different bases)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Suspended Solids|Suspended Solids]]
- [[Species/Tilapia|Tilapia]]
