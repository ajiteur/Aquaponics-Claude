---
fact_id: "WAT_0015"
domain: "system_comparison"
topic: "Components and Design"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "calone_2019_stoten_catfish_lettuce"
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
  - topic/system-basics
  - concept/water-use
---

# WAT_0015

> In a European catfish RAS water balance, evaporation was 17.7 L/day from the biofilter, 6.7 L/day from the sump, 5.8 L/day from three 1.1 m3 fish tanks and 0.9 L/day from the sedimenter; fish water assimilation was 0.70 L/day and undetermined losses 10.45 L/day of a 555 L/day input.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: pilot catfish RAS, indoor, Germany

## Source

- Source ID: `calone_2019_stoten_catfish_lettuce`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1); author manuscript, Table 2.)
- Confidence: low. Reason: Measured per component at one indoor site. The fish-tank row gives about 0.18% of tank volume per day (our arithmetic), used as the catalog evaporation rate; it is close to the 1.5-1.9 mm/day pan evaporation indoors in Howell & Askarian 2026.
- Corroboration: corroborated; `calone_2019_stoten_catfish_lettuce`, `howell_askarian_2026_faquc_1914289`
- Certainty (GRADE): low; downgraded for imprecision (one site, component volumes partly not stated), indirectness (indoor, cool climate)
- Rank: not recorded
- Qualifiers: system type ras, location Germany

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
