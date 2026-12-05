---
fact_id: "FST_0010"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "leonard_skov_2022_j_therm_biol_105_103206"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - biology
  - accepted
  - topic/oxygen-water-quality
  - concept/oxygen-demand
  - concept/fish-temperature-response
  - species/tilapia
---

# FST_0010

> Nile tilapia acclimated to six temperatures from 18 to 38 C had a standard metabolic rate of 79.8 mg O2/kg/h at 18 C and 255.1 mg O2/kg/h at 38 C (Q10 1.79); maximum metabolic rate peaked at 373.8 mg O2/kg/h at 30 C, absolute aerobic scope peaked at 26.0 C, and critical temperatures were 13.1 C and 38.8 C.

## Context

- system: laboratory respirometry

## Source

- Source ID: `leonard_skov_2022_j_therm_biol_105_103206`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal, abstract only; body mass not given in the abstract.)
- Confidence: medium. Reason: Peer-reviewed; standard (resting) rate is below the routine rates of FST_0009, as expected, and the temperature rise agrees in direction.
- Corroboration: corroborated; `leonard_skov_2022_j_therm_biol_105_103206`, `kim_jo_1999_j_aquaculture_korea_12_247`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (abstract only, body mass not checked)
- Rank: not recorded
- Qualifiers: species tilapia, temperature c 18-38

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 036 A10: accept FST_0010
- Record: Approval Batches 036, 037 and 038, approved as recommended (project chat 2026-12-05 01:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Tilapia|Tilapia]]
