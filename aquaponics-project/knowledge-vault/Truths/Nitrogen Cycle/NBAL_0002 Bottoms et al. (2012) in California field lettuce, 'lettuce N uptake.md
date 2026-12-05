---
fact_id: "NBAL_0002"
domain: "biology"
topic: "Nitrogen Cycle"
type: "observation"
confidence: "medium"
status: "accepted"
source_id: "bottoms_smith_cahn_hartz_2012_hortscience"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/nitrogen_balance_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - biology
  - accepted
  - topic/nitrogen-cycle
  - concept/plant-nitrogen-uptake
  - species/lettuce
---

# NBAL_0002

> Bottoms et al. (2012): in California field lettuce, 'lettuce N uptake was slow in the first 4 weeks after planting, averaging less than 0.5 kg·ha−1·d−1'; uptake then rose to about 4 kg·ha−1·d−1 and 'increased linearly until harvest (≈9 weeks after planting)'.

## Context

- system: field soil, commercial and strip trials
- location: Salinas Valley, California

## Source

- Source ID: `bottoms_smith_cahn_hartz_2012_hortscience`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed journal with DOI; abstract read through an index page.)
- Confidence: medium. Reason: Peer-reviewed field trials with printed rates, and a state guideline repeats the pattern (NBAL_0003). Field soil, direct-seeded or transplanted, over about 9 weeks; the model scales this shape in time to the 26-day raft cycle, which is an assumption.
- Corroboration: corroborated; `bottoms_smith_cahn_hartz_2012_hortscience`, `cdfa_frep_lettuce_n_guidelines`
- Certainty (GRADE): low; downgraded for indirectness (field soil lettuce, not raft aquaponics; time scaled to the raft cycle)
- Rank: not recorded
- Qualifiers: species lettuce, life stage planting to harvest, about 9 weeks, system type field soil

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 041 A2: accept NBAL_0002
- Record: Approval Batch 041, approved as recommended (project chat 2026-12-05 04:54 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Plant Nitrogen Uptake|Plant Nitrogen Uptake]]
- [[Species/Lettuce|Lettuce]]
