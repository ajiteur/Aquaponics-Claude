---
fact_id: "FISH_0026"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "hargreaves_kucuk_2001_aquaculture"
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
  - topic/nitrogen-cycle
  - concept/ammonia-toxicity
  - species/tilapia
---

# FISH_0026

> Brief daily exposure of blue tilapia to 0.91 mg [[Reference/Explainers/Unionized Ammonia NH3|NH3]]-N/L did not change growth or feed conversion, so short daily ammonia peaks may cost tilapia less than the same level held all day.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: blue tilapia (Oreochromis aureus)
- system: tanks, intermittent daily exposure

## Source

- Source ID: `hargreaves_kucuk_2001_aquaculture`
- Section: `abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Aquaculture, controlled exposure trial.)
- Confidence: medium. Reason: Abstract only; different species and intermittent exposure, so it bounds rather than contradicts continuous-exposure trials.
- Corroboration: single_source; `hargreaves_kucuk_2001_aquaculture`
- Certainty (GRADE): moderate; downgraded for indirectness (blue tilapia, intermittent exposure)
- Rank: not recorded
- Qualifiers: species blue tilapia, life stage juvenile

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Species/Tilapia|Tilapia]]
