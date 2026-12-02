---
fact_id: "FISH_0019"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "xie_2011_aquac_nutr"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-temperature-response
  - concept/fish-feeding-ration
  - species/tilapia
---

# FISH_0019

> Juvenile Nile tilapia (about 12 g, 21 days) ate at the same rate and grew at the same specific rate at 25, 28, 31 and 34 C; only 37 C was worse, and the fitted optimum for growth was 30.1 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- system: tanks, five temperatures x four replicates, 21 days

## Source

- Source ID: `xie_2011_aquac_nutr`
- Section: `Abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Aquaculture Nutrition, energy-budget trial.)
- Confidence: medium. Reason: Abstract only; short trial with small fish. Agrees with Azaza 2008 (26 C equal to 30 C) and Hamed 2024 (no intake effect 26 to 30 C).
- Corroboration: corroborated; `xie_2011_aquac_nutr`, `azaza_2008`, `hamed_2024_bmc_vet_res`
- Certainty (GRADE): moderate; downgraded for imprecision (abstract only; 21 days)
- Rank: not recorded
- Qualifiers: temperature c 25 to 37, species Nile tilapia, life stage juvenile

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
