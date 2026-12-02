---
fact_id: "OWQ_0030"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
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
  - topic/nitrogen-cycle
  - topic/plants-light
  - concept/nitrite-nitrate-limits
  - concept/plant-nitrogen-uptake
---

# OWQ_0030

> Aquaponics guides keep nitrate at 5-150 mg/L as a plant-uptake balance (above 150 means too few plants), separate from fish toxicity limits (SRAC 452 about 300 ppm; FAO under 400 mg/L for warm-water fish).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: aquaponics guidance

## Source

- Source ID: `fao_tp_589`
- Section: `unknown`
- Source type: `technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO technical manual and extension (Tier 1).)
- Confidence: medium. Reason: FAO and NMSU agree on 5-150; N basis (NO3-N or NO3-) not stated.
- Corroboration: corroborated; `fao_tp_589`, `nmsu_cr_680`, `srac_452`
- Certainty (GRADE): moderate; downgraded for imprecision (wide range or few data points)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Concepts/Plant Nitrogen Uptake|Plant Nitrogen Uptake]]
