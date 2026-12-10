---
fact_id: "ADJ_0005"
domain: "engineering"
topic: "Components and Design"
type: "design_rule"
confidence: "medium"
status: "provisional"
source_id: "energy_star_pool_pumps"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/adjacent_field_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - engineering
  - candidate
  - topic/components-design
  - topic/energy-climate
  - concept/pumps-aeration
  - concept/energy-use
---

# ADJ_0005

> ENERGY STAR (US EPA) pool pumps page: 'reducing pump speed by one-half allows the pump to use just one-eighth as much energy'; single-speed pumps run at the speed the pool cleaner needs, while filtration 'only requires half the flow rate'; certified variable-speed pumps are said to use '70 percent less energy'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system type: residential swimming pool filtration
- adjacent field: pool and spa equipment

## Source

- Source ID: `energy_star_pool_pumps`
- Section: `product page`
- Source type: `government_programme_page`

## Reliability

- Source tier: tier_1
- Source gate: trusted (US EPA ENERGY STAR programme page.)
- Confidence: medium. Reason: The cube rule holds only for friction-dominated loops; a pump that must lift water (static head) saves less when slowed.
- Corroboration: corroborated; `energy_star_pool_pumps`, `neff_ufifas_fa247_vfd`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/Energy Use|Energy Use]]
