---
fact_id: "RAFT_0005"
domain: "operations"
topic: "Components and Design"
type: "test_result"
confidence: "medium"
status: "accepted"
source_id: "usda_nifa_1012572_rafts"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/raft_bed_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - operations
  - accepted
  - topic/components-design
  - concept/maintenance-materials
  - species/lettuce
---

# RAFT_0005

> USDA NIFA project 1012572 (Hawaii Fish Company, 2017-2020): 'The homemade rafts fabricated from expanded polystyrene (EPS) insulation boards' had 'the highest water absorption after a single simulated production cycle', 'increasing over 300% in weight and exhibiting a maximum loading rate of only 5.9 kg (13 lbs) before breaking'; 'Homemade extruded polystyrene (XPS) insulation board rafts had a much lower water absorption rate' and 'higher maximum load capacity' but 'due to the mandatory fire retardants, are not suitable for planned aquaponic raft manufacture'; 'Hot wire-cut EPS rafts exhibited decreasing water absorption with increasing density and thickness'; 'Molded EPS rafts of similar or higher density absorbed less water'; 'The linear low-density polyethylene (LLDPE) rafts absorbed no water but were heavier and more costly'; total coliforms and generic E. coli were on top and submerged raft surfaces before sanitation, and trials 'confirmed the effectiveness of a chlorine rinse and 48-hour desiccation for sanitation'; lettuce yield differed significantly with raft colour and with a mulch-covered raft.

## Context

- system: aquaponic raft materials test

## Source

- Source ID: `usda_nifa_1012572_rafts`
- Section: `unknown`
- Source type: `institutional_report`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Government-funded SBIR project report (results summary), not peer reviewed; raft sizes and test method not given on the page.)
- Confidence: medium. Reason: Water uptake ranking agrees with the EPS and XPS data sheets (RAFT_0006: EPS WL(T) 5 %, XPS WL(T) 1.5 %). The 48-hour drying conflicts with FAO's 'do not let rafts dry' (MNT_0012): a context split, food safety versus keeping the nitrifying biofilm.
- Corroboration: corroborated; `usda_nifa_1012572_rafts`, `isover_eps_100_datasheet`, `dow_styrofoam_lbh_x_datasheet`
- Certainty (GRADE): moderate; downgraded for indirectness (summary page only; raft size and load test method not stated)
- Rank: not recorded
- Qualifiers: system type commercial aquaponics rafts, location Hawaii, US

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 049 A5: accept RAFT_0005
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
- [[Species/Lettuce|Lettuce]]
