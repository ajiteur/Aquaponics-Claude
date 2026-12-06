---
fact_id: "FMORT_0001"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "uvi_ista6_rakocy_2004"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-survival
  - species/tilapia
---

# FMORT_0001

> In the UVI aquaponic system, Nile tilapia stocked at 77 fish/m3 had 98.3 percent survival (the conclusions print 98.4 percent), while red tilapia stocked at 154 fish/m3 had 89.9 percent survival and FCR 1.8; the authors call red tilapia 'a weaker fish'.

## Context

- system: UVI commercial-scale aquaponics, 7.8 m3 rearing tanks, 24-week grow-out

## Source

- Source ID: `uvi_ista6_rakocy_2004`
- Section: `unknown`
- Source type: `conference_proceedings`

## Reliability

- Source tier: tier_2
- Source gate: trusted (System operator's own production records, quoted.)
- Confidence: medium. Reason: Nile tilapia value matches FISH_0006 (same source) and is the high end of tank survival; NFDB plans 90 percent (FST_0008). The red tilapia value mixes strain and double density, so the model leaves it out.
- Corroboration: corroborated; `uvi_ista6_rakocy_2004`, `nfdb_ras_recent_trends`
- Certainty (GRADE): moderate; downgraded for indirectness (one tropical research system)
- Rank: not recorded
- Qualifiers: species tilapia, system type aquaponics_raft

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 043: accept FMORT_0001
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
