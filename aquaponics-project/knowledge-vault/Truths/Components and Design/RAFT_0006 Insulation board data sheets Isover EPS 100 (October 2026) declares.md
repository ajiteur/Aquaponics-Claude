---
fact_id: "RAFT_0006"
domain: "operations"
topic: "Components and Design"
type: "material_property"
confidence: "medium"
status: "provisional"
source_id: "isover_eps_100_datasheet"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/raft_bed_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/components-design
  - concept/maintenance-materials
---

# RAFT_0006

> Insulation board data sheets: Isover EPS 100 (October 2026) declares density '18-20' kg/m3 (indicative), long-term water absorption by total immersion 'WL(T)5', reaction to fire class E with 'a polymer-based flame retardant' (no HBCDD), maximum use temperature 80 C, and 'Do not store for prolonged periods in direct sunlight'. Dow STYROFOAM LBH-X-P (XPS, July 2015) declares typical density 33 kg/m3, long-term water absorption by total immersion EN 12087 'Class 1,5 WL(T)', Euroclass E, compressive strength 300 kPa at 10 % deformation, and temperature limits -50/+75 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: building insulation boards used as rafts

## Source

- Source ID: `isover_eps_100_datasheet`
- Section: `unknown`
- Source type: `manufacturer_datasheet`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Manufacturer CE data sheets (Tier 3, commercial) declared under EN standards; values are for building use, not for rafts in moving water.)
- Confidence: medium. Reason: Two makers agree on the order: XPS takes up far less water than EPS, matching the USDA-NIFA raft test (RAFT_0005). WL(T)5 means at most 5 % by volume after 28 days' immersion; rafts sit in water for years, so real uptake can be higher (USDA-NIFA saw +300 % weight in home-cut EPS).
- Corroboration: corroborated; `isover_eps_100_datasheet`, `dow_styrofoam_lbh_x_datasheet`, `usda_nifa_1012572_rafts`
- Certainty (GRADE): moderate; downgraded for indirectness (building insulation test, not raft use)
- Rank: not recorded
- Qualifiers: system type insulation board, scale any

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
