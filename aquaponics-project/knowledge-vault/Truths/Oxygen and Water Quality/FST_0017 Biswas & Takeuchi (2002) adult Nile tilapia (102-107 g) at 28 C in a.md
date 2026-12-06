---
fact_id: "FST_0017"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "biswas_takeuchi_2002_fish_sci_68_543"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - biology
  - accepted
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/oxygen-demand
  - concept/fish-life-stages
  - species/tilapia
---

# FST_0017

> Biswas & Takeuchi (2002): adult Nile tilapia (102-107 g) at 28 C in a closed-tank respirometer had mean oxygen consumption of 262.2 mg O2/kg/h when fed and 130.3 mg O2/kg/h when unfed under 12L:12D (295.7 and 149.8 under 3L:3D; 238.3 and 120.4 under 24L:24D); a daily metabolic cycle was found in the routine state with higher metabolic rates during the light phase, and feeding with photoperiod acted as a strong synchroniser of the daily rhythm.

## Context

- system: closed-tank computer-operated respirometer, four photoperiod cycles

## Source

- Source ID: `biswas_takeuchi_2002_fish_sci_68_543`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed international journal (Tier 1), read from the abstract; light-phase and dark-phase values are only in the full text, which the host blocks for automated reads.)
- Confidence: medium. Reason: The fed value at 100 g and 28 C sits close to the FST_0009 table (about 290 mg O2/kg/h by interpolation) and the fed/unfed ratio (about 2.0) agrees with FST_0016 and FST_0011; the day/night split is given as a direction only.
- Corroboration: corroborated; `biswas_takeuchi_2002_fish_sci_68_543`, `kim_jo_1999_j_aquaculture_korea_12_247`, `kim_jo_1999_kjfas_32_144`
- Certainty (GRADE): moderate; downgraded for imprecision (light and dark phase values not read)
- Rank: not recorded
- Qualifiers: species tilapia, temperature c 28, life stage 102-107 g

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 046: accept FST_0017
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Species/Tilapia|Tilapia]]
