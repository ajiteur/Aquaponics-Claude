---
fact_id: "ADJ_0001"
domain: "engineering"
topic: "Components and Design"
type: "design_rule"
confidence: "medium"
status: "provisional"
source_id: "doe_wastewater_tipsheet3_do_2021"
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

# ADJ_0001

> US DOE Wastewater Tipsheet #3 (Dec 2021): aeration is 'often accounting for more than half of the plant's energy'; recommended DO 'typically range from 1.0 to 2.0 milligrams per liter'; its worked example of automatic DO control falls from 1,065,482 to 892,479 kWh/yr (about 16 %, our arithmetic).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system type: municipal wastewater activated sludge
- scale: treatment plant
- adjacent field: wastewater treatment

## Source

- Source ID: `doe_wastewater_tipsheet3_do_2021`
- Section: `whole tipsheet`
- Source type: `government_guidance`

## Reliability

- Source tier: tier_1
- Source gate: trusted (US Department of Energy guidance (official).)
- Confidence: medium. Reason: Official source, but a wastewater plant at DO 1-2 mg/L, not fish water held near 5 mg/L; the 16 % is one worked example.
- Corroboration: corroborated; `doe_wastewater_tipsheet3_do_2021`, `boyd_2014_advocate_aeration_automation`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Boyd (2014) reports 'considerable' energy saved by DO-switched pond aerators, with no figure.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/Energy Use|Energy Use]]
