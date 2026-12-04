---
fact_id: "FST_0014"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "chatterjee_2004_j_therm_biol_29_265"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/oxygen-water-quality
  - concept/oxygen-demand
  - concept/fish-temperature-response
  - species/common_carp
  - market/india
---

# FST_0014

> Common carp early fingerlings (0.8 g) acclimated to 25, 30 and 35 C increased their oxygen consumption significantly with temperature, with a Q10 of 1.53 between 25 and 35 C; the values are shown only in a figure.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: laboratory acclimation, Indian research institute

## Source

- Source ID: `chatterjee_2004_j_therm_biol_29_265`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal; full text read but values only in a figure.)
- Confidence: low. Reason: Gives the carp temperature response but no rate per kg in the text; Q10 1.53 sits inside the tilapia range (1.5-1.8, FST_0009, FST_0010).
- Corroboration: single_source; `chatterjee_2004_j_therm_biol_29_265`
- Certainty (GRADE): low; downgraded for imprecision (rates only in a figure)
- Rank: not recorded
- Qualifiers: species common_carp, temperature c 25-35, life stage 0.8 g

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Common Carp|Common Carp]]
- [[Markets/India|India]]
