---
fact_id: "WAT_0002"
domain: "system_comparison"
topic: "Components and Design"
type: "measurement"
confidence: "medium"
status: "provisional"
source_id: "zhu_2024_rcr_208_107716"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_comparison
  - candidate
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/water-use
  - concept/suspended-solids
---

# WAT_0002

> In the same comparison, fish sludge was the largest single water loss: 48% of the refill water in coupled aquaponics and 40% in decoupled aquaponics (where wastewater discharge was another 21%); the drum filter discharged 56-64 L/day of sludge water, 3-4.5% of the RAS-unit volume per day. With sludge water returned through an anaerobic digester, plant evapotranspiration became the main loss (77%).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: pilot CAP, DAP and CAP-AD aquaponics with drum filters

## Source

- Source ID: `zhu_2024_rcr_208_107716`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1); measured water balance terms.)
- Confidence: medium. Reason: Only source found that measures a full water split for aquaponics. The sludge share depends on the solids filter and how often it is flushed, so it is design-specific. The KSU manual names inefficient clarifier discharge as a water loss but gives no number.
- Corroboration: single_source; `zhu_2024_rcr_208_107716`
- Certainty (GRADE): low; downgraded for imprecision (one pilot per type), indirectness (share depends on the solids filter design)
- Rank: not recorded
- Qualifiers: system type coupled_and_decoupled_aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Suspended Solids|Suspended Solids]]
