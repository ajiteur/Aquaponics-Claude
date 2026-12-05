---
fact_id: "FMORT_0012"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "chatterjee_2004_j_therm_biol_29_265"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/water-temperature-limits
  - concept/fish-survival
  - species/common_carp
---

# FMORT_0012

> Common carp early fingerlings (about 0.8 g) had a critical thermal maximum of 39.7, 40.6 and 42.9 C and a critical thermal minimum of 8.4, 8.6 and 10.2 C after acclimation to 25, 30 and 35 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: laboratory thermal tolerance test

## Source

- Source ID: `chatterjee_2004_j_therm_biol_29_265`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed table, read from the PDF.)
- Confidence: medium. Reason: Critical thermal limits are reached by a steady ramp and end at loss of balance, not death; warm-acclimated carp only (cold-acclimated carp survive near freezing, FAO 'can survive cold winter periods').
- Corroboration: single_source; `chatterjee_2004_j_therm_biol_29_265`
- Certainty (GRADE): low; downgraded for indirectness (CT limits, not lethal exposure; small fish)
- Rank: not recorded
- Qualifiers: species common_carp, life stage fingerling, temperature c 25-35 acclimation

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Common Carp|Common Carp]]
