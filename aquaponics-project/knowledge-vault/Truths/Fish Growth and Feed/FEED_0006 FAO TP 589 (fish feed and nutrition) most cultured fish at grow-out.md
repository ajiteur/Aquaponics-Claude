---
fact_id: "FEED_0006"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_somerville_2014_farmhub"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
---

# FEED_0006

> FAO TP 589 (fish feed and nutrition): most cultured fish at grow-out eat '1-2 percent of their body weight per day'; 'fish eat all they need to eat in a 30 minute period. After this length of time, remove any food'; 'Feed should be stored in dark, dry, cool and secure conditions'; 'Warm wet fish feed can rot'; feed 'should not be stored for too long and should be purchased fresh and used immediately'; 'spoiled feed should never be fed to fish'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014_farmhub`
- Section: `unknown`
- Source type: `official_manual`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO Fisheries and Aquaculture Technical Paper 589 (Somerville et al. 2014), read through the FarmHub reproduction ('reproduced with permission') because the FAO host is blocked from the cloud container; wording not checked line by line against the FAO PDF.)
- Confidence: medium. Reason: Official FAO manual; the 1-2 percent agrees with SRAC 282 for market-size fish ('usually 1.0 to 1.5 percent of the biomass'). No shelf life in days is given.
- Corroboration: corroborated; `fao_tp589_somerville_2014_farmhub`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read through a reproduction, not the FAO PDF)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
