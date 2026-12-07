---
fact_id: "BFS_0001"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_aquaponicsdiyer_reproduction"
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
---

# BFS_0001

> FAO TP 589 (read through a grower guide that quotes it): biofilter cycling takes '3 to 5 weeks in normal conditions and up to two months in cool water', 'about 25 to 40 days in good conditions'; ammonia-oxidising bacteria start within 5 to 7 days of the first ammonia dose, and nitrite rises after another 5 to 7 days; the bacteria range is 17 to 34 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics
- phase: start-up

## Source

- Source ID: `fao_tp589_aquaponicsdiyer_reproduction`
- Section: `unknown`
- Source type: `grower_guide_quoting_fao`

## Reliability

- Source tier: tier_3
- Source gate: conditional (FAO TP 589 is Tier 1, but the PDF is blocked from the cloud container and Ajit's computer was offline; read through a grower guide's quotes, not the PDF.)
- Confidence: medium. Reason: The 3-6 week span agrees with PRB_0004 (FAO TP 589 management chapter, also read through a reproduction), Tyson and Simonne 3-4 weeks (BFS_0003) and Colorado Aquaponics 20-30 days (BFS_0004). The 5-7 + 5-7 day phases match Colorado's 10 + 10 days.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `tyson_simonne_2014_hs1252`, `colorado_aquaponics_sawyer_slides`
- Certainty (GRADE): moderate; downgraded for indirectness (read through a reproduction)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics, temperature c 17-34

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
