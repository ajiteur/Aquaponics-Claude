---
fact_id: "HYN_0003"
domain: "plant_nutrition"
topic: "Costs and Economics"
type: "derived_value"
confidence: "low"
status: "provisional"
source_id: "psu_two_equations_nutrient_recipe"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/hydroponic_nutrient_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - plant_nutrition
  - candidate
  - topic/costs-economics
  - topic/nitrogen-cycle
  - concept/plant-nitrogen-uptake
  - concept/growing-methods
---

# HYN_0003

> Penn State Extension's worked example for that herb solution uses 895.3 g calcium nitrate (15.5% N, 19% Ca), 885 g potassium nitrate (13-0-44), 262 g monopotassium phosphate (0-52-34), 498.5 g magnesium sulphate (9.1% Mg) and 86.7 g ammonium nitrate; for a 500 US gallon batch (inferred from the Ca dose) that is about 9.25 kg of salts per kg of N delivered (our arithmetic).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: hydroponic herbs
- species: herbs

## Source

- Source ID: `psu_two_equations_nutrient_recipe`
- Section: `unknown`
- Source type: `extension_guide`

## Reliability

- Source tier: tier_1
- Source gate: conditional (University extension (Tier 1), but the gram amounts were read through a web-reader summary and the batch volume is inferred.)
- Confidence: low. Reason: The grams agree with the stated analyses (N sums to 150 mg/L and Ca to 90 mg/L in 1,892.7 L), which supports the reading; other recipes use other salts.
- Corroboration: single_source; `psu_two_equations_nutrient_recipe`
- Certainty (GRADE): low; downgraded for risk_of_bias (read through a page summary; volume inferred)
- Rank: not recorded
- Qualifiers: system type hydroponic

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Plant Nitrogen Uptake|Plant Nitrogen Uptake]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
