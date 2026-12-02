---
fact_id: "FISH_0021"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "lei_li_2000"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - concept/fish-temperature-response
  - species/tilapia
---

# FISH_0021

> Red tilapia hybrids (about 25 g, salinity 14) ate at most 2.59 percent of body weight a day at 28 C, and less at 22 C and 34 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Red tilapia hybrid (O. niloticus x O. mossambicus)
- system: energy-budget trial, brackish water (14 ppt)

## Source

- Source ID: `lei_li_2000`
- Section: `Abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Chinese journal of applied ecology; hybrid in brackish water.)
- Confidence: low. Reason: Abstract only; hybrid and salinity 14 make it indirect for Nile tilapia in fresh water; values at 22 and 34 C not printed in the abstract.
- Corroboration: single_source; `lei_li_2000`
- Certainty (GRADE): low; downgraded for indirectness (hybrid, brackish water), imprecision (abstract only)
- Rank: not recorded
- Qualifiers: temperature c 28, species red tilapia hybrid

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Tilapia|Tilapia]]
