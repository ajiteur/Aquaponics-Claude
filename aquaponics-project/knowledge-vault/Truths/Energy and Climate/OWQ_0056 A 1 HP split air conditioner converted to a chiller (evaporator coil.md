---
fact_id: "OWQ_0056"
domain: "water_quality"
topic: "Energy and Climate"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "fatwasauri_2026_jtep_14_162"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/energy-climate
  - topic/oxygen-water-quality
  - concept/water-temperature-control
  - concept/greenhouse-cooling
---

# OWQ_0056

> A 1 HP split air conditioner converted to a chiller (evaporator coil in the tank) cooled 25 L of nutrient solution from 27.6 to 17 C in 18 minutes at about 32 C air in lowland Indonesia, with a measured COP of 4.02 (design 4.46); daily energy use was not reported.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: tropical lowland hydroponic strawberry, 25 L reservoir, on-off control 17-19 C

## Source

- Source ID: `fatwasauri_2026_jtep_14_162`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed national engineering journal (Tier 2).)
- Confidence: medium. Reason: The measured COP sits inside the 3.5-4.5 aquaculture chiller guide (OWQ_0050); one unit and a small tank, no kWh per day and only qualitative plant effects.
- Corroboration: corroborated; `fatwasauri_2026_jtep_14_162`, `nickerson_2010_2011_gsa_chillers`
- Certainty (GRADE): moderate; downgraded for indirectness (strawberry nutrient tank, not an aquaponics loop)
- Rank: not recorded
- Qualifiers: system type hydroponic_reservoir, location Indonesia, temperature c 17-32

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Water Temperature Control and Measurement|Water Temperature Control and Measurement]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
