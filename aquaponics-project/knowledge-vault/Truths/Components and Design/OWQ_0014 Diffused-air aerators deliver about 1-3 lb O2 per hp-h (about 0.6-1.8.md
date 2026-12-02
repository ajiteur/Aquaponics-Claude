---
fact_id: "OWQ_0014"
domain: "water_quality"
topic: "Components and Design"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "srac_3700_tucker_2005"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/components-design
  - topic/oxygen-water-quality
  - topic/energy-climate
  - concept/pumps-aeration
  - concept/energy-use
---

# OWQ_0014

> Diffused-air aerators deliver about 1-3 lb O2 per hp-h (about 0.6-1.8 kg O2/kWh) with diffusers 3-4 ft (0.9-1.2 m) deep under standard test conditions; pond tests (Boyd 1998) average 1.5 lb O2/hp-h for diffused air against 3.6 for paddlewheels.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: ponds and deep tanks, clean water 20 C, DO 0

## Source

- Source ID: `srac_3700_tucker_2005`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official extension sources (Tier 1).)
- Confidence: medium. Reason: Two extension sources agree (0.6-1.8 and 0.67-1.22 kg O2/kWh), but both are pond or 0.9-1.2 m tests; shallow airstones in aquaponics tanks are less efficient and unmeasured.
- Corroboration: corroborated; `srac_3700_tucker_2005`, `usda_nrcs_aen_3_pond_aeration`, `watten_ista7_co2_control_slides`
- Certainty (GRADE): moderate; downgraded for indirectness (other species, system, scale or water than coupled tilapia aquaponics), imprecision (wide range or few data points)
- Rank: not recorded
- Qualifiers: system type pond

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/Energy Use|Energy Use]]
