---
fact_id: "CUT_0002"
domain: "fish_nutrition"
topic: "Fish Growth and Feed"
type: "finding"
confidence: "low"
status: "provisional"
source_id: "oliveira_2025_fresh_duckweed_tilapia"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/cost_lever_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - fish_nutrition
  - candidate
  - topic/fish-growth-feed
  - topic/costs-economics
  - concept/fish-feeding-ration
  - species/tilapia
---

# CUT_0002

> In a 48-day trial, Nile tilapia juveniles (about 21 g) fed 70% of their commercial ration plus fresh duckweed (Lemna minor) at 30% ate 33% less commercial feed with no significant difference in final weight; the authors report 23% lower feed cost per kg of fish.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- life stage: juvenile, 21 g start
- system type: recirculating tanks
- duration days: 48

## Source

- Source ID: `oliveira_2025_fresh_duckweed_tilapia`
- Section: `results summary`
- Source type: `peer_reviewed_via_secondary_summary`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed study (Ciencia Animal Brasileira 2025), but the numbers were read from a trade-news summary, not the paper.)
- Confidence: low. Reason: Short trial on juveniles; not a full grow-out to 500 g. The direction agrees with Tavares et al. 2008 (CUT_0003).
- Corroboration: corroborated; `oliveira_2025_fresh_duckweed_tilapia`, `tavares_2008_dried_duckweed_tilapia`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Both trials find no growth loss at partial replacement; the replacement share differs (30% fresh vs 50% dry).

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
