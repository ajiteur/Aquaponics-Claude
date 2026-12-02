---
fact_id: "OWQ_0028"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "srac_452"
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
  - topic/oxygen-water-quality
  - concept/nitrite-nitrate-limits
  - species/tilapia
---

# OWQ_0028

> Working nitrite limits are under 0.5 ppm NO2-N for recirculating fish culture (tilapia show little stress below 5 ppm) and under 1 mg/L in aquaponics guides.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS and aquaponics guidance

## Source

- Source ID: `srac_452`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official extension and FAO sources (Tier 1).)
- Confidence: medium. Reason: Three guidance sources in the same range; system-type context split (RAS vs aquaponics); aquaponics values do not state NO2-N or NO2-.
- Corroboration: corroborated; `srac_452`, `fao_tp_589`, `nmsu_cr_680`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Species/Tilapia|Tilapia]]
