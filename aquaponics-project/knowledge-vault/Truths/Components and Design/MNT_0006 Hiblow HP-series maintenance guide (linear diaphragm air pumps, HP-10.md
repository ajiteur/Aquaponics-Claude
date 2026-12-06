---
fact_id: "MNT_0006"
domain: "operations"
topic: "Components and Design"
type: "guidance"
confidence: "medium"
status: "provisional"
source_id: "hiblow_hp_series_maintenance_guide"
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
  - concept/pumps-aeration
---

# MNT_0006

> Hiblow HP-series maintenance guide (linear diaphragm air pumps, HP-10 to HP-120): 'Replace the diaphragms and the valves with new ones at least once a year or one and a half years' (HP-10/20: 'every one year or one and half years'); 'Parts require repair or maintenance at least once a year'; the air filter is cleaned or replaced when dirty (no fixed interval).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: diaphragm air pumps

## Source

- Source ID: `hiblow_hp_series_maintenance_guide`
- Section: `unknown`
- Source type: `manufacturer_manual`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Maker's own service instruction for its pumps; not an independent life test.)
- Confidence: medium. Reason: Clear interval from the maker for this pump type. The repo's diaphragm air-pump rows used a 10-year blower life (UVI) and flagged that membrane kits are needed sooner; this confirms the flag. Other brands not checked.
- Corroboration: single_source; `hiblow_hp_series_maintenance_guide`
- Certainty (GRADE): low; downgraded for indirectness (one maker; other diaphragm pumps may differ), risk_of_bias (maker sells the kits)
- Rank: not recorded
- Qualifiers: system type diaphragm air pumps

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
