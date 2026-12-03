---
fact_id: "WAT_0016"
domain: "system_comparison"
topic: "Components and Design"
type: "measurement"
confidence: "low"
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
  - species/tilapia
---

# WAT_0016

> In a pilot decoupled tilapia aquaponics RAS stocked at about 60 kg/m3, a daily water exchange rate of 154 L/kg feed (about 13.5% of the system volume per day) was required, and the drum filter discharged sludge water equal to 3-4.5% of the RAS-unit volume per day.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: pilot decoupled aquaponics RAS, tilapia, drum filter

## Source

- Source ID: `zhu_2024_rcr_208_107716`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1).)
- Confidence: low. Reason: Both statements read word for word. Together they give about 34-51 L of sludge water per kg feed (our arithmetic, assuming the same RAS volume and feed), used as the catalog sludge rate. One pilot with a drum filter; a clarifier may drain a different volume.
- Corroboration: single_source; `zhu_2024_rcr_208_107716`
- Certainty (GRADE): low; downgraded for imprecision (one pilot), indirectness (derived per-kg-feed value)
- Rank: not recorded
- Qualifiers: system type decoupled_aquaponics, species tilapia

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Suspended Solids|Suspended Solids]]
- [[Species/Tilapia|Tilapia]]
