---
fact_id: "OWQ_0011"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "kim_jo_1999_j_aquaculture_korea_12_247"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/oxygen-demand
  - concept/fish-temperature-response
  - species/tilapia
---

# OWQ_0011

> Nile tilapia oxygen consumption measured at 20, 25 and 30 C fell with size and rose with temperature: 318.8, 435.2 and 611.1 mg O2/kg/h for 4 g fish and 69.4, 115.9 and 236.0 mg O2/kg/h for 400 g fish, about 1.61 times from 20 to 25 C and 1.53 times from 25 to 30 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: continuous-flow respirometry, 12L:12D

## Source

- Source ID: `kim_jo_1999_j_aquaculture_korea_12_247`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed regional journal (Tier 1), abstract only.)
- Confidence: low. Reason: One respirometry study read from abstract and table summary; feeding state unclear; implies 0.38-0.57 kg O2/kg feed for 400 g fish at 30 C (derived), above the 0.25 budget term, so kept as a separate path. No data above 30 C.
- Corroboration: single_source; `kim_jo_1999_j_aquaculture_korea_12_247`
- Certainty (GRADE): low; downgraded for inconsistency (single source, consistency not checkable), risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: temperature c 20, 25, 30, species Oreochromis niloticus, life stage 4-400 g

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Tilapia|Tilapia]]
