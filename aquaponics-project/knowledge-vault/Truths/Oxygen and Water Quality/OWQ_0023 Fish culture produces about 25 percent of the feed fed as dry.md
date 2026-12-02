---
fact_id: "OWQ_0023"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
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
---

# OWQ_0023

> Fish culture produces about 25 percent of the feed fed as dry suspended solids (SRAC 453 says about half of eaten feed is excreted as solids, on a different basis).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS

## Source

- Source ID: `ebeling_vinci_ista7_solids_control_slides`
- Section: `unknown`
- Source type: `course_material`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Course slides, Tier 2.)
- Confidence: medium. Reason: Two sources on different bases (feed fed vs feed eaten, dry mass); recorded as a context split.
- Corroboration: conflicting; `ebeling_vinci_ista7_solids_control_slides`, `srac_453`
- Certainty (GRADE): moderate; downgraded for inconsistency (sources disagree or use different bases)
- Rank: not recorded
- Qualifiers: system type ras

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Suspended Solids|Suspended Solids]]
