---
fact_id: "WAT_0012"
domain: "system_comparison"
topic: "System Basics"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "gisbert_2024_fishes_9_189"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_comparison
  - candidate
  - topic/system-basics
  - topic/plants-light
  - concept/water-use
  - species/lettuce
---

# WAT_0012

> A coupled flathead grey mullet-lettuce aquaponic unit of 7.1 m3 with no water exchange needed about 2.6-2.7 L of water per lettuce head to replace evapotranspiration and maintenance losses, at a yield of 4.0 ± 0.4 kg/m2; with 276 heads weighing about 76 kg, this is about 9.5-9.8 L/kg lettuce (our arithmetic).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: coupled aquaponics, mullet and lettuce, 3 units of 7.1 m3
- location: Spain

## Source

- Source ID: `gisbert_2024_fishes_9_189`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1).)
- Confidence: low. Reason: Measured per head; the per-kg value assumes equal head mass across varieties. Suboptimal (cool) water and no sludge discharge counted, so it is a low-loss case. Close to Calone's 10-21 L/kg.
- Corroboration: corroborated; `gisbert_2024_fishes_9_189`, `calone_2019_stoten_catfish_lettuce`
- Certainty (GRADE): low; downgraded for indirectness (mullet, cool water), imprecision (derived per kg)
- Rank: not recorded
- Qualifiers: system type coupled_aquaponics, location Spain, species Mugil cephalus; lettuce

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Species/Lettuce|Lettuce]]
