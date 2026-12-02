---
fact_id: "FISH_0020"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "qiang_2014_jtherbio"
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
  - species/tilapia
---

# FISH_0020

> GIFT Nile tilapia (11.28 g start, 45 days) reached 27.13 g at 22 C, 59.12 g at 28 C and 43.17 g at 34 C, and ate more at 28 C than at 22 C; the specific growth rate at 22 C was about 0.53 of that at 28 C (our arithmetic).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: GIFT Nile tilapia
- system: tanks, triplicate, 28 percent protein high-starch diet, 45 days

## Source

- Source ID: `qiang_2014_jtherbio`
- Section: `Abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Journal of Thermal Biology, replicated trial.)
- Confidence: medium. Reason: Abstract only; high-starch diet. Direction agrees with Santos 2013 (0.67 at 22 C, FISH_0009) and Azaza 2008; the size of the drop is larger.
- Corroboration: corroborated; `qiang_2014_jtherbio`, `santos_mareco_silva_2013`, `azaza_2008`
- Certainty (GRADE): moderate; downgraded for imprecision (abstract only)
- Rank: not recorded
- Qualifiers: temperature c 22, 28, 34, species GIFT Nile tilapia, life stage juvenile

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Tilapia|Tilapia]]
