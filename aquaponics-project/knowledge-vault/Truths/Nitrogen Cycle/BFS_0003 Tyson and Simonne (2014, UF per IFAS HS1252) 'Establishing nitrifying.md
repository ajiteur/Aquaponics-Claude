---
fact_id: "BFS_0003"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "tyson_simonne_2014_hs1252"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - water_quality
  - accepted
  - topic/nitrogen-cycle
  - concept/nitrification
---

# BFS_0003

> Tyson and Simonne (2014, UF/IFAS HS1252): 'Establishing nitrifying bacteria in a biofilter is a 3–4 week process'; sample schedule: day 3 'Add household ammonia to the aquaculture tank for a final concentration of 3–5 ppm total ammonia nitrogen ([[Reference/Explainers/TAN|TAN]])'; weeks 3-4 'When ammonia and nitrite levels have resolved to near zero, add fish'; nitrifier optimum 25-30 C.

## Context

- system: aquaponics
- phase: start-up

## Source

- Source ID: `tyson_simonne_2014_hs1252`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University extension guide; read from a full copy hosted by GoFarm Hawaii.)
- Confidence: medium. Reason: Agrees with FAO 3-5 weeks (BFS_0001) and Colorado 20-30 days (BFS_0004). No water temperature is given for the 3-4 weeks.
- Corroboration: corroborated; `tyson_simonne_2014_hs1252`, `fao_tp589_aquaponicsdiyer_reproduction`, `colorado_aquaponics_sawyer_slides`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: system type aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 051 A3: accept BFS_0003
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
