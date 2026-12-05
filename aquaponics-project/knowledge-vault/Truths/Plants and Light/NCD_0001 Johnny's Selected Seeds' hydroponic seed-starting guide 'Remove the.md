---
fact_id: "NCD_0001"
domain: "plants"
topic: "Plants and Light"
type: "range"
confidence: "low"
status: "provisional"
source_id: "johnnys_hydroponic_seed_starting_variables"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/nursery_condition_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - plants
  - candidate
  - topic/plants-light
  - concept/seedling-nursery
  - species/lettuce
  - species/basil
---

# NCD_0001

> Johnny's Selected Seeds' hydroponic seed-starting guide: 'Remove the humidity dome as soon as seeds germinate'; keep seeds moist with plain water ('We do not recommend full-strength hydroponic nutrients be used during the germination period'); 'Once the plants have emerged, water with a dilute hydroponic nutrient solution'; for seedlings 'an ideal temperature range for many crops is 75°F (24°C) in the daytime and 60–65°F (16–18°C) at night'; a photoperiod of at least 14 hours and a DLI of at least 12 mol/m2/d; pH 5.8-6.2 (slightly higher in aquaponics); air movement gives thicker stems and stockier seedlings; mature-crop EC 0.8-1.4 mS/cm for lettuce and 1.0-1.4 for basil.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: hydroponic seed starting

## Source

- Source ID: `johnnys_hydroponic_seed_starting_variables`
- Section: `unknown`
- Source type: `seed_company_guide`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Seed company grower guide (grey literature); practical, not peer-reviewed.)
- Confidence: low. Reason: Tier 3 grey literature; the day temperature matches Rutgers (24 C, NCD_0003) and Cornell (75/66 F, NUR_0004); the DLI floor is below Cornell's 22 for lettuce (NUR_0004).
- Corroboration: corroborated; `johnnys_hydroponic_seed_starting_variables`, `both_rutgers_lettuce_research`, `cornell_mattson_2016_gpn_leafy_greens`
- Certainty (GRADE): low; downgraded for risk_of_bias (seed company guide)
- Rank: not recorded
- Qualifiers: system type hydroponic propagation

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
- [[Species/Lettuce|Lettuce]]
- [[Species/Basil|Basil]]
