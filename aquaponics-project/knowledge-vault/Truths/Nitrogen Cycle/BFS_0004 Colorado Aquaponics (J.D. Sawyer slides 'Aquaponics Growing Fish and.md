---
fact_id: "BFS_0004"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "range"
confidence: "low"
status: "provisional"
source_id: "colorado_aquaponics_sawyer_slides"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
  - concept/fish-production-density
  - species/tilapia
---

# BFS_0004

> Colorado Aquaponics (J.D. Sawyer slides 'Aquaponics: Growing Fish and Plants Together'): 'Rising Ammonia for 10 days', then nitrite rises and ammonia falls, 'Another 10 days, Nitrate levels rise, Nitrite levels fall', 'Total 20-30 days to stabilize'; with fish: 'Add fish at 20% of stocking density', 'Keep fish food to a minimum for the first 10 days', 'Add 20% more fish every 4-6 weeks for best outcome'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: aquaponics
- phase: start-up

## Source

- Source ID: `colorado_aquaponics_sawyer_slides`
- Section: `unknown`
- Source type: `commercial_training_slides`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Commercial trainer's slides, no data or method behind the numbers.)
- Confidence: low. Reason: The 20-30 days and the 10 + 10 day phases agree with FAO (BFS_0001) and Tyson and Simonne (BFS_0003). The 20 % start stocking is higher than the FAO 1 kg/m3 (BFS_0010) for a 20 kg/m3 design.
- Corroboration: corroborated; `colorado_aquaponics_sawyer_slides`, `fao_tp589_aquaponicsdiyer_reproduction`, `tyson_simonne_2014_hs1252`
- Certainty (GRADE): low
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
