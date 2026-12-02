---
fact_id: "OWQ_0043"
domain: "water_quality"
topic: "Plants and Light"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "fao_tp_589"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/plants-light
  - topic/oxygen-water-quality
  - concept/water-temperature-limits
  - concept/warm-water-lettuce
  - species/lettuce
---

# OWQ_0043

> Leafy greens bolt at 26 C and above and grow best at 14-20 C (FAO aquaponics manual); bolting resistance varies widely by lettuce variety, from 0 percent to more than 50 percent in one field trial.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: aquaponics guide; field trial

## Source

- Source ID: `fao_tp_589`
- Section: `unknown`
- Source type: `technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO manual and peer-reviewed trial (Tier 1).)
- Confidence: low. Reason: Guide value without a cited trial; the field trial shows the threshold depends on variety; no day-length trigger found.
- Corroboration: single_source; `fao_tp_589`, `sandoya_2024_hortscience_17368`
- Certainty (GRADE): low; downgraded for inconsistency (single source, consistency not checkable), imprecision (wide range or few data points)
- Rank: not recorded
- Qualifiers: species Lactuca sativa

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Concepts/Lettuce in Warm Water|Lettuce in Warm Water]]
- [[Species/Lettuce|Lettuce]]
