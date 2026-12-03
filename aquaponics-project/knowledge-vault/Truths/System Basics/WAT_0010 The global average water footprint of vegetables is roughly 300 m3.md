---
fact_id: "WAT_0010"
domain: "system_comparison"
topic: "System Basics"
type: "comparison"
confidence: "medium"
status: "provisional"
source_id: "mekonnen_hoekstra_2011_hess_15_1577"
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
  - concept/water-use
  - concept/growing-methods
---

# WAT_0010

> The global average water footprint of vegetables is roughly 300 m3 per ton (1996-2005, 126 crops modelled); for all crop production the footprint is 78% green (rain), 12% blue (irrigation) and 10% grey (dilution of pollution).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: global crop production model

## Source

- Source ID: `mekonnen_hoekstra_2011_hess_15_1577`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1), widely cited global dataset.)
- Confidence: medium. Reason: Global model average, not a farm measurement. It counts rain and grey water, so it is not directly comparable with the blue water (tap or well) a recirculating unit buys; compare it only with that split shown. The lettuce row is in the paper tables, which were not read.
- Corroboration: corroborated; `mekonnen_hoekstra_2011_hess_15_1577`, `barbosa_2015_ijerph_12_6879`
- Certainty (GRADE): moderate; downgraded for indirectness (green and grey water included; vegetable group, not lettuce or basil)
- Rank: not recorded
- Qualifiers: system type field_crops

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
