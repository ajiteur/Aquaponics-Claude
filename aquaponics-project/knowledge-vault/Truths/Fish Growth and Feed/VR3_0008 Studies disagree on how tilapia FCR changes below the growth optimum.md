---
fact_id: "VR3_0008"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "abd_el_hack_2022_ijb"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/validation_round3_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/feed-conversion
  - concept/fish-temperature-response
  - species/tilapia
---

# VR3_0008

> Studies disagree on how tilapia FCR changes below the growth optimum: Azaza et al. 2008 found FCR best at 26 and 30 C (vs 22 and 34 C), Mirea 2013 found FCR rising with temperature from 20 to 30 C, and Workagegn 2014 found feed use worst at 24 C (of 24 to 34 C).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia juveniles
- system: aquaria and tanks
- location: various

## Source

- Source ID: `abd_el_hack_2022_ijb`
- Section: `review text; Workagegn via The Fish Site`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Read through a peer-reviewed review and a Tier 3 trade summary; primary tables not read.)
- Confidence: low. Reason: No numbers read from the primary papers; the directions conflict.
- Corroboration: conflicting; `abd_el_hack_2022_ijb`, `azaza_2008`, `mirea_2013`, `workagegn_2014`
- Certainty (GRADE): low; downgraded for inconsistency (sources disagree)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Tilapia|Tilapia]]
