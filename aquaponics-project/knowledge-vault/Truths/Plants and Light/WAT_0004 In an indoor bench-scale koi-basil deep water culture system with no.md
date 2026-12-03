---
fact_id: "WAT_0004"
domain: "system_comparison"
topic: "Plants and Light"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "howell_askarian_2026_faquc_1914289"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_comparison
  - candidate
  - topic/plants-light
  - topic/system-basics
  - concept/water-use
  - species/basil
---

# WAT_0004

> In an indoor bench-scale koi-basil deep water culture system with no water drained, daily system volume loss was about 1% (0.56-1.2% across cycles); evapotranspiration was 0.86-1.6 cm/day over the grow-bed area, pan evaporation 0.15-0.19 cm/day, and plant transpiration was 82-87% of the total water loss. Water use efficiency was 361-615 g wet basil per 1,000 L.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: bench coupled aquaponics, koi and basil, DWC, 241-250 L, indoor, Texas

## Source

- Source ID: `howell_askarian_2026_faquc_1914289`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1).)
- Confidence: low. Reason: Bench scale (250 L), one system per source water, indoors; the transpiration share is from a pan-evaporation estimate. 361-615 g per 1,000 L is about 1,600-2,800 L per kg basil (our arithmetic), far above the larger systems, which suggests a small unit with low basil yield. Direction (transpiration dominates when nothing is drained) agrees with Zhu 2024 CAP-AD (77%).
- Corroboration: corroborated; `howell_askarian_2026_faquc_1914289`, `zhu_2024_rcr_208_107716`
- Certainty (GRADE): low; downgraded for imprecision (bench scale, one replicate per water source), indirectness (koi, indoor, no sludge discharge)
- Rank: not recorded
- Qualifiers: system type coupled_aquaponics, species koi; basil

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Species/Basil|Basil]]
