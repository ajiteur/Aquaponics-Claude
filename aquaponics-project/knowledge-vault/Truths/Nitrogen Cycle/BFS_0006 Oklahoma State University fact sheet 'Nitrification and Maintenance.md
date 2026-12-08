---
fact_id: "BFS_0006"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "okstate_nitrification_media_bed"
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
  - concept/farm-routines-records
---

# BFS_0006

> Oklahoma State University fact sheet 'Nitrification and Maintenance in Media Bed Aquaponics': fishless, 'Check if nitrates are present up to 40 to 50 parts per million after 25 days' and 'at least four weeks is needed'; with fish 'two to six weeks' ('two to four weeks, depending on fish density, location, pH and climate'); 'Do not let the ammonia exceed 4 parts per million because this can crash the entire bacterial colony'; monitor ammonia, nitrite and nitrate 'daily for the next 15 days'.

## Context

- system: media bed aquaponics
- phase: start-up

## Source

- Source ID: `okstate_nitrification_media_bed`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University extension fact sheet; no author or date shown.)
- Confidence: medium. Reason: The 4 ppm ceiling matches FAO's 4 mg/L (PRB_0004); the 25 days and 2-6 weeks agree with BFS_0001 and BFS_0003.
- Corroboration: corroborated; `okstate_nitrification_media_bed`, `fao_tp589_somerville_2014`, `tyson_simonne_2014_hs1252`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: system type media bed aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 051 A6: accept BFS_0006
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
