---
fact_id: "FFP_0001"
domain: "operations"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "fao_x6709e_ch16"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_farm_practice_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - operations
  - accepted
  - topic/fish-growth-feed
  - concept/farm-routines-records
  - concept/fish-feeding-ration
  - species/tilapia
  - species/common_carp
---

# FFP_0001

> An FAO fish-farm management manual tells farmers to check their fish stock monthly when inputs are low-cost, or every two weeks when feed costs are high, to sample "at least 1 to 2 percent of the total number of fish present", to record total sample weight and count all fish, to examine 10 to 15 fish for disease or parasites, and to weigh each size group or species separately in a mixed stock.

## Context

- system: freshwater fish farms

## Source

- Source ID: `fao_x6709e_ch16`
- Section: `unknown`
- Source type: `training_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO training manual for freshwater fish farms, read in full text.)
- Confidence: medium. Reason: FAO TP 589 also weighs a fish sample and checks it for disease monthly, and NCRAC 114 revises tilapia rations weekly (5-30 g) or every two weeks (above 30 g), so the two-to-four-week cycle is corroborated; the 1-2 percent sample size is from this one source and written for ponds.
- Corroboration: corroborated; `fao_x6709e_ch16`, `fao_tp589_somerville_2014`, `ncrac_114`
- Certainty (GRADE): moderate; downgraded for indirectness (pond-farm manual; tank and aquaponics sampling may differ)
- Rank: not recorded
- Qualifiers: system type pond and tank culture

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 040 A1: accept FFP_0001
- Record: Approval Batches 039 and 040, approved as recommended (project chat 2026-12-05 04:32 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
- [[Species/Common Carp|Common Carp]]
