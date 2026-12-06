---
fact_id: "MNT_0011"
domain: "operations"
topic: "Components and Design"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "srac_454_rakocy_masser_losordo_aquaponics"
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
  - topic/costs-economics
  - concept/maintenance-materials
  - concept/capital-costs
---

# MNT_0011

> SRAC 454 on raft-tank liners: a 20-mil polyethylene liner has 'an expected life of 12 to 15 years'; 'Nylon-reinforced, neoprene rubber liners are not recommended either'; with steel-walled tanks 'the steel walls gradually rust'.

## Context

- system: UVI commercial raft aquaponics

## Source

- Source ID: `srac_454_rakocy_masser_losordo_aquaponics`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (SRAC fact sheet by the UVI system designers.)
- Confidence: medium. Reason: The catalog uses UVI Table 7 (Heidemann and Bailey 2015) 10-year depreciation life for liners; 12-15 years is an expected life from the same team, so the two fit as depreciation life vs expected life. No independent liner durability test was read.
- Corroboration: corroborated; `srac_454_rakocy_masser_losordo_aquaponics`, `heidemann_bailey_2015_uvi_economics`
- Certainty (GRADE): moderate; downgraded for indirectness (one material (20-mil PE) in one climate)
- Rank: not recorded
- Qualifiers: system type UVI commercial raft aquaponics, scale commercial

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 044: accept MNT_0011
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
- [[Concepts/Capital Costs and Depreciation|Capital Costs and Depreciation]]
