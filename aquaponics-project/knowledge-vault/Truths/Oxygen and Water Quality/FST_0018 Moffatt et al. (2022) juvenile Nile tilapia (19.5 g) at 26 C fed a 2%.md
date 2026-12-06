---
fact_id: "FST_0018"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "moffatt_2022_front_physiol_13_966447"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/oxygen-demand
  - concept/fish-life-stages
  - species/tilapia
---

# FST_0018

> Moffatt et al. (2022): juvenile Nile tilapia (19.5 g) at 26 C fed a 2% body-mass meal showed a specific dynamic action (after-meal rise in oxygen uptake) that peaked 12.1 +/- 2.1 h after the meal at 248.2 against a standard metabolic rate of 129.2 (same units, about 1.9 times; our arithmetic) and lasted 63.8 +/- 3.8 h.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: laboratory intermittent-flow respirometry, single meal, control group

## Source

- Source ID: `moffatt_2022_front_physiol_13_966447`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed open-access journal (Tier 1), full text read; the table does not state units, so only the ratio and the timing are used.)
- Confidence: low. Reason: One laboratory meal in small fish; the slow peak (12 h) differs from the 30-50 min farm-tank peak in FST_0016, which likely includes feeding activity, so the two are a context split, not a conflict.
- Corroboration: single_source; `moffatt_2022_front_physiol_13_966447`
- Certainty (GRADE): low; downgraded for indirectness (single laboratory meal, small fish), imprecision (units not stated in the table)
- Rank: not recorded
- Qualifiers: species tilapia, temperature c 26, life stage about 20 g juvenile

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Species/Tilapia|Tilapia]]
