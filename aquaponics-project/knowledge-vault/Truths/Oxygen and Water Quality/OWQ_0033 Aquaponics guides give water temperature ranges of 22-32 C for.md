---
fact_id: "OWQ_0033"
domain: "water_quality"
topic: "Oxygen and Water Quality"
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
  - topic/oxygen-water-quality
  - topic/plants-light
  - concept/water-temperature-limits
  - species/lettuce
  - species/basil
---

# OWQ_0033

> Aquaponics guides give water temperature ranges of 22-32 C for warm-water fish, 16-30 C for hydroponic plants and 14-34 C for nitrifying bacteria, with 18-30 C as the compromise (NMSU: vegetables 21-24 C); no peer-reviewed root-zone optimum for lettuce or basil was found.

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
- Confidence: low. Reason: Two guides roughly agree; neither cites trials; crop root-zone, Pythium and bolting thresholds are a gap that matters most for warm water in South India.
- Corroboration: corroborated; `fao_tp_589`, `nmsu_cr_680`
- Certainty (GRADE): low; downgraded for indirectness (other species, system, scale or water than coupled tilapia aquaponics), imprecision (wide range or few data points)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Species/Lettuce|Lettuce]]
- [[Species/Basil|Basil]]
