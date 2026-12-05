---
fact_id: "FFP_0010"
domain: "operations"
topic: "Fish Growth and Feed"
type: "finding"
confidence: "low"
status: "provisional"
source_id: "ali_2020_aquaculture_527_via_gsa"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_farm_practice_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - concept/farm-routines-records
  - species/tilapia
---

# FFP_0010

> A survey of 113 Egyptian tilapia farms (Ali 2020) found unusual summer mortality was associated with untreated irrigation or surface water, stocking wild-caught mullet that were not tested (present on all farms that reported unusual mortality), little quarantine or disinfection of new stock, and sharing equipment; stocking density showed no clear link. Earlier 2015 surveys in three governorates found summer mortality on 37 percent of farms, at an average 9.2 percent mortality, starting in July.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: Egyptian tilapia pond farms

## Source

- Source ID: `ali_2020_aquaculture_527_via_gsa`
- Section: `unknown`
- Source type: `trade_summary_of_peer_reviewed_survey`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed survey read through a trade summary; pond farms, not tanks.)
- Confidence: low. Reason: UF/IFAS FA213 gives the same biosecurity advice (quarantine, no shared equipment, restrict movement); the mortality numbers come from earlier surveys cited in the summary and were not read in the original.
- Corroboration: corroborated; `ali_2020_aquaculture_527_via_gsa`, `ufifas_fa213_tilv`
- Certainty (GRADE): low; downgraded for indirectness (earthen pond farms), risk_of_bias (convenience sample of farms; read through a summary)
- Rank: not recorded
- Qualifiers: species tilapia, system type earthen ponds, location Egypt

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
- [[Species/Tilapia|Tilapia]]
