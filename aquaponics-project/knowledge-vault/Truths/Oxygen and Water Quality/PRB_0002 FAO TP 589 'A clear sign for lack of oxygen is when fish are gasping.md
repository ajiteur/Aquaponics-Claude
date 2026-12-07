---
fact_id: "PRB_0002"
domain: "operations"
topic: "Oxygen and Water Quality"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/operating_problem_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - operations
  - accepted
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/dissolved-oxygen-needs
  - concept/fish-feeding-ration
---

# PRB_0002

> FAO TP 589: 'A clear sign for lack of oxygen is when fish are gasping for air at the surface. This behaviour, called piping, ... is an emergency situation that needs immediate attention' (p. 109). Table 8.4, fish piping at the water surface: oxygen is too low; make sure the electricity is on and the pump works, check the bell siphon and air pumps, cover the tanks to reduce temperature, and add supplemental aeration. 'Low DO levels, including accidental leaks, are the number one killer in aquaponic units' (p. 137). Fish not eating: possible causes are low DO, high ammonia or nitrite, pH too high or too low, or disease; test ammonia, pH, nitrite and nitrate, then find and fix the stressor. A pool of water under the system or a low water level means a leak: fix it at once, 'Use standpipe to prevent fish tank from losing water' and replenish water (p. 138).

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; every quote checked word for word on pp. 109 and 137-138.)
- Confidence: medium. Reason: FAO manual, checked in the FAO PDF; the appetite-as-warning sign agrees with NCRAC 114 (FEED_0002) and FAO's own fish management section (FEED_0005).
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `ncrac_114_riche_garling_2003`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 048 A4: accept PRB_0002 (read in the FAO PDF)
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
