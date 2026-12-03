---
fact_id: "WAT_0006"
domain: "operations"
topic: "System Basics"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "kysu_2021_aquaponics_manual"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/system-basics
  - concept/water-use
  - concept/aquaponics-principles
---

# WAT_0006

> An extension aquaponics manual says typically 1-3% of total system water is replaced per day depending on climate, time of year and the crops produced, with water lost through evaporation, transpiration, splashing, cleaning and harvesting.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small and commercial coupled aquaponics, general guidance

## Source

- Source ID: `kysu_2021_aquaponics_manual`
- Section: `unknown`
- Source type: `extension_manual`

## Reliability

- Source tier: tier_2
- Source gate: conditional (University extension manual (Tier 2).)
- Confidence: low. Reason: Read from an extracted summary of the manual, not word for word. The range agrees with UVI (1-1.5%) and Zhu 2024 (1.1-2.8%). It says the rate depends on climate and crop, which a fixed percentage of volume does not capture.
- Corroboration: corroborated; `kysu_2021_aquaponics_manual`, `zhu_2024_rcr_208_107716`, `food_water_watch_2009_ras_water`
- Certainty (GRADE): low; downgraded for indirectness (general guidance, read from a summary)
- Rank: not recorded
- Qualifiers: system type coupled_aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Aquaponics Principles|Aquaponics Principles]]
