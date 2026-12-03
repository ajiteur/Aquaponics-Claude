---
fact_id: "WAT_0001"
domain: "system_comparison"
topic: "System Basics"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "zhu_2024_rcr_208_107716"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - system_comparison
  - accepted
  - topic/system-basics
  - topic/components-design
  - concept/water-use
  - concept/growing-methods
  - species/tilapia
  - species/lettuce
---

# WAT_0001

> In a 3-month comparison of three tilapia-lettuce aquaponic systems, refill water was 30 ± 3 L/kg lettuce (113 L/day, 2.1% of system volume per day) for coupled aquaponics, 38 ± 4 L/kg lettuce (152 ± 13 L/day, 2.8%/day) for decoupled aquaponics, and 14 ± 2 L/kg lettuce (57 ± 5 L/day, 1.1%/day) for coupled aquaponics with an anaerobic digester that returns the sludge water.

## Context

- system: pilot coupled (CAP), decoupled (DAP) and coupled + anaerobic digestion (CAP-AD) aquaponics, tilapia and lettuce, 3 months

## Source

- Source ID: `zhu_2024_rcr_208_107716`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1); measured refill water over a full trial.)
- Confidence: medium. Reason: Measured values from one pilot of each type in one climate (Israel). The 30-38 L/kg range matches the 30-50 L/kg for one-loop systems the same paper cites and is near the 1-3%/day of the KSU manual.
- Corroboration: corroborated; `zhu_2024_rcr_208_107716`, `kysu_2021_aquaponics_manual`, `food_water_watch_2009_ras_water`
- Certainty (GRADE): moderate; downgraded for imprecision (one pilot unit per system type)
- Rank: not recorded
- Qualifiers: system type coupled_and_decoupled_aquaponics, species tilapia; lettuce

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 029 A1: accept WAT_0001
- Record: Approval Batches 028 and 029, approved as recommended (project chat 2026-12-04 00:00 Europe/Amsterdam)

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Tilapia|Tilapia]]
- [[Species/Lettuce|Lettuce]]
