---
fact_id: "MNT_0005"
domain: "operations"
topic: "Components and Design"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/maintenance_materials_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - operations
  - accepted
  - topic/components-design
  - concept/maintenance-materials
---

# MNT_0005

> FAO TP 589 on pumps: 'High-quality water pumps should preferably be used in order to guarantee a long life span and energy efficiency' (they keep their capacity for at least 1-2 years); 'the internal filter will need cleaning every 2-3 weeks'; place the submersible pump 'in an accessible location because periodic cleaning is necessary' and lift it off the tank bottom 'so that the tank can never be pumped dry'; 'Air pumps generally have a longer life than submersible water pumps'; a combined AC/DC air pump is 'preferable' for power cuts. OASE (Aquamax Eco Twin manual): 'Clean the pump as required but at least twice a year' (housing, impeller and seal, with a brush); 'Never use aggressive cleaning agents or chemical solutions'.

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; the FAO quotes checked word for word on pp. 44, 50.)
- Confidence: medium. Reason: Two sources give two different intervals for two different tasks (inlet filter every 2-3 weeks; full clean at least twice a year). Kept as a context split by task. 'Never run dry' is already PRB_0003.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `oase_aquamax_eco_twin_manual`
- Certainty (GRADE): moderate; downgraded for imprecision (pump life 1-2 yr is a quality statement, not a test)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 044: accept MNT_0005
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
