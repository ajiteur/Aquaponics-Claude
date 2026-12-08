---
fact_id: "LAB_0001"
domain: "operations"
topic: "Costs and Economics"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "tokunaga_2015_hawaii_aquaponics_economics"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/labour_task_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - operations
  - accepted
  - topic/costs-economics
  - concept/labour
  - species/lettuce
  - species/tilapia
---

# LAB_0001

> Tokunaga et al. (Hawaii model aquaponics farm, 4 systems of one 5,000 gal tank and eight 384 sq ft raceways, 12,288 sq ft raceway in total), Table 8 'Weekly Labor Hours': 'Plant seeds' 4.68 h; 'Move plants from nursery bed to raceway' 4.68 h; 'Spraying' 1.66 h; 'Pest control' 1.39 h; 'Harvest' 5.78 h; 'Processing and packaging' 19.86 h; 'Delivering' 4.00 h; 'Stocking fish tank' 0.50 h; 'Feeding fish' 0.50 h; 'Breeding fish' 1.38 h; 'Feeding fingerling' 0.31 h; total 44.74 h/week. Lettuce 'is harvested and delivered twice a week'; 'At each harvesting cycle, 344 lbs. of lettuce and 81 lbs. of tilapia are harvested'; 'each head of lettuce weighs 0.4 lbs'; 89,549 heads per year; fish 'harvested once a week'.

## Context

- system: Coupled DWC raceway model farm
- crop: lettuce plus tilapia
- location: Hawaii, tropical

## Source

- Source ID: `tokunaga_2015_hawaii_aquaponics_economics`
- Section: `unknown`
- Source type: `institutional_report`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University regional aquaculture center report built from visits to operating farms.)
- Confidence: medium. Reason: Itemised task table for a representative farm; the paper does not say whether the hours were measured or assumed. Per-plant rates in the model are our arithmetic (4.68 h / about 1,722 heads a week).
- Corroboration: corroborated; `tokunaga_2015_hawaii_aquaponics_economics`, `zipgrow_basil_chives_labour`, `zappernick_2022_tilapia_lettuce_tea`
- Certainty (GRADE): moderate; downgraded for indirectness (model farm, not one farm's records)
- Rank: not recorded
- Qualifiers: system type coupled DWC raceway, scale commercial, 1,142 m2 raceway, species lettuce, tilapia, location Hawaii

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 052 A1: accept LAB_0001
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Labour|Labour]]
- [[Species/Lettuce|Lettuce]]
- [[Species/Tilapia|Tilapia]]
