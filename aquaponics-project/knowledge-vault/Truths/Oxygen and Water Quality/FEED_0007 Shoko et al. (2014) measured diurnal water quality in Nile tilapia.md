---
fact_id: "FEED_0007"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "shoko_2014_int_aquat_res_6_56"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/dissolved-oxygen-needs
  - concept/fish-feeding-ration
  - species/tilapia
---

# FEED_0007

> Shoko et al. (2014) measured diurnal water quality in Nile tilapia earthen ponds (monoculture and polyculture with African catfish): dissolved oxygen was lowest around midnight and before dawn, at levels the authors call dangerous for the fish; the fish were fed twice a day, 'in the morning between 0900 and 1000 hours and evening between 1500 and 1600 hours', at 5 percent of body weight.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: earthen ponds

## Source

- Source ID: `shoko_2014_int_aquat_res_6_56`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed field study; read from the publisher abstract page and methods summary.)
- Confidence: medium. Reason: Measured diel DO pattern in ponds; agrees with the motor model's night DO dip (motor_control_v0) and with the FAO TP 589 morning-afternoon feeding pattern. Pond, not tank: indirect for aquaponics.
- Corroboration: corroborated; `shoko_2014_int_aquat_res_6_56`, `fao_tp589_somerville_2014_farmhub`
- Certainty (GRADE): moderate; downgraded for indirectness (ponds, not tanks)
- Rank: not recorded
- Qualifiers: species tilapia, system type earthen pond

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
