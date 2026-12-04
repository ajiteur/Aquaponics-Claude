---
fact_id: "FST_0009"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "kim_jo_1999_j_aquaculture_korea_12_247"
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

# FST_0009

> Nile tilapia oxygen consumption (mg O2/kg fish/h) measured at four body weights (4, 40, 120 and 400 g) was 318.8, 214.9, 84.1 and 69.4 at 20 C; 435.2, 345.9, 151.5 and 115.9 at 25 C; and 611.1, 538.4, 320.8 and 236.0 at 30 C; consumption per kg fell exponentially with weight, and under 12L:12D daytime consumption was higher than night-time, with a wider daily range at higher temperature.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: continuous-flow respirometry, 12L:12D

## Source

- Source ID: `kim_jo_1999_j_aquaculture_korea_12_247`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed regional journal (Tier 1), abstract and table summary only; feeding state not stated.)
- Confidence: low. Reason: Full size-by-temperature table from one study (extends OWQ_0011); the size trend agrees with Boyd (smaller fish use more per kg) and the temperature trend with Leonard and Skov 2022 (Q10 1.79), but no second tilapia table by size was found.
- Corroboration: corroborated; `kim_jo_1999_j_aquaculture_korea_12_247`, `leonard_skov_2022_j_therm_biol_105_103206`, `boyd_2011_gsa_advocate_do_respiration`
- Certainty (GRADE): low; downgraded for risk_of_bias (read from abstract, feeding state unclear), inconsistency (one study gives the size-by-temperature table)
- Rank: not recorded
- Qualifiers: species tilapia, temperature c 20, 25, 30, life stage 4-400 g

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Species/Tilapia|Tilapia]]
