---
fact_id: "NBAL_0003"
domain: "biology"
topic: "Nitrogen Cycle"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "cdfa_frep_lettuce_n_guidelines"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/nitrogen_balance_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/nitrogen-cycle
  - concept/plant-nitrogen-uptake
  - species/lettuce
---

# NBAL_0003

> California Crop Fertilization Guidelines (CDFA FREP), lettuce: 'Early in the season, lettuce N uptake was low. Between heading and harvest, however, N demand of lettuce was high.' 'During this period, which is generally the last month before harvest, 70-80% of total N was taken up.'

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: field soil
- location: California

## Source

- Source ID: `cdfa_frep_lettuce_n_guidelines`
- Section: `unknown`
- Source type: `government_guideline`

## Reliability

- Source tier: tier_1
- Source gate: trusted (State agency guideline page, quoted word for word.)
- Confidence: medium. Reason: Official guideline, but it rests on the same study as NBAL_0002, so it is not independent evidence. Field soil, not raft.
- Corroboration: single_source; `cdfa_frep_lettuce_n_guidelines`, `bottoms_smith_cahn_hartz_2012_hortscience`
- Certainty (GRADE): low; downgraded for indirectness (field soil lettuce, not raft aquaponics)
- Rank: not recorded
- Qualifiers: species lettuce, life stage heading to harvest, system type field soil

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Plant Nitrogen Uptake|Plant Nitrogen Uptake]]
- [[Species/Lettuce|Lettuce]]
