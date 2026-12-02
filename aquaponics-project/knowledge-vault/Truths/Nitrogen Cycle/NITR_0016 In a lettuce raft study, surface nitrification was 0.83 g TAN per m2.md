---
fact_id: "NITR_0016"
domain: "water_chemistry"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "anderson_goldstein_timmons_2019"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/nitrogen_cycle_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_chemistry
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
  - species/lettuce
---

# NITR_0016

> In a lettuce raft study, surface [[Reference/Explainers/Nitrification|nitrification]] was 0.83 g [[Reference/Explainers/TAN|TAN]]/m2/day on inert surfaces and about 0.20 g/m2/day on root surfaces; direct plant uptake was under 2 percent of the TAN removed.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: lettuce raft, aquaponic application
- species: lettuce

## Source

- Source ID: `anderson_goldstein_timmons_2019`
- Section: `abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed (Aquacultural Engineering 86:101997).)
- Confidence: medium. Reason: Abstract only; the root value is printed without the 'g' unit; TAN level of the measurement not read.
- Corroboration: single_source; `anderson_goldstein_timmons_2019`
- Certainty (GRADE): moderate; downgraded for imprecision (few data points or wide range)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Species/Lettuce|Lettuce]]
