---
fact_id: "DIS_0010"
domain: "fish"
topic: "Fish Growth and Feed"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "sahoo_2013_argulosis_loss"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/disease_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - fish
  - candidate
  - topic/fish-growth-feed
  - concept/fish-diseases
  - species/common_carp
---

# DIS_0010

> Sahoo et al. (2013), Indian Journal of Fisheries 60(2), 'Estimation of loss due to argulosis in carp culture ponds in India': total loss from the fish louse Argulus was estimated at 'Rs 29524.40 (US$ 615) ha-1 year-1', counting deaths, lower growth and 'expenditure towards drugs/chemicals applied for treatment or prevention'; 'management of this disease should be given top priority'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: carp polyculture ponds
- location: India

## Source

- Source ID: `sahoo_2013_argulosis_loss`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed ICAR journal (Tier 2); read from the abstract only.)
- Confidence: low. Reason: Abstract only; pond culture, not tanks; a loss per hectare does not convert to a tank unit. Kept as evidence that argulosis is a costly carp problem in India, not as a model rate.
- Corroboration: single_source; `sahoo_2013_argulosis_loss`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: species common_carp, system type pond

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Diseases and Parasites|Fish Diseases and Parasites]]
- [[Species/Common Carp|Common Carp]]
