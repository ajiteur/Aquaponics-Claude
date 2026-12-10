---
fact_id: "ADJ_0002"
domain: "engineering"
topic: "Components and Design"
type: "design_rule"
confidence: "medium"
status: "provisional"
source_id: "doe_wastewater_tipsheet1_fine_bubble_2021"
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
  - concept/pumps-aeration
---

# ADJ_0002

> US DOE Wastewater Tipsheet #1 (Dec 2021): fine-bubble diffusers transfer about 6.5 lb O2/hp-hr against about 2.0 for coarse-bubble diffusers and 2.0-3.0 for mechanical aerators; fine-bubble systems 'require diffuser cleaning every two to five years' and membrane change-out every eight to twelve years.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system type: municipal wastewater aeration basins
- scale: treatment plant (deep basins)
- adjacent field: wastewater treatment

## Source

- Source ID: `doe_wastewater_tipsheet1_fine_bubble_2021`
- Section: `whole tipsheet`
- Source type: `government_guidance`

## Reliability

- Source tier: tier_1
- Source gate: trusted (US Department of Energy guidance (official).)
- Confidence: medium. Reason: Rated values in deep wastewater basins; transfer falls in shallow fish tanks (under 1.5 m), so the ratio, not the absolute value, is what carries over.
- Corroboration: single_source; `doe_wastewater_tipsheet1_fine_bubble_2021`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
