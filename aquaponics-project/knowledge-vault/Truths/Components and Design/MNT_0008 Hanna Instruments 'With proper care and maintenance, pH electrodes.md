---
fact_id: "MNT_0008"
domain: "operations"
topic: "Components and Design"
type: "guidance"
confidence: "medium"
status: "provisional"
source_id: "hanna_ph_electrode_life_kb"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/maintenance_materials_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/components-design
  - concept/maintenance-materials
  - concept/farm-routines-records
---

# MNT_0008

> Hanna Instruments: 'With proper care and maintenance, pH electrodes typically last 1 to 2 years'; high temperatures shorten electrode life; rinse with deionised or distilled water before and after readings. Bluelab: pH 'Calibration is recommended once a month, or more frequently if the instrument is used heavily'; 'Store in KCl when not in use', with fresh KCl 'once per week'; 'Don't let the pH probe tip dry out'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: water testing

## Source

- Source ID: `hanna_ph_electrode_life_kb`
- Section: `unknown`
- Source type: `manufacturer_knowledge_base`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Two meter makers (Tier 3); they sell replacement probes.)
- Confidence: medium. Reason: Two independent makers agree on the care routine; probe life 1-2 yr is one maker's statement. A Bluelab customer review reports 3 years (anecdote).
- Corroboration: corroborated; `hanna_ph_electrode_life_kb`, `bluelab_care_calibration_maintenance`
- Certainty (GRADE): low; downgraded for risk_of_bias (makers sell the probes)
- Rank: not recorded
- Qualifiers: system type water testing

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
