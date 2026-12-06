---
fact_id: "FST_0016"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "kim_jo_1999_kjfas_32_144"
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

# FST_0016

> Kim & Jo (1999b): in a commercial-scale recirculating tank (390 kg of about 400 g Nile tilapia), fish fed 1, 2, 5 or 9 times a day between 09:00 and 19:00 (same daily ration split evenly) had daily mean oxygen consumption of 79.9, 81.3, 84.2 and 98.9 mg O2/kg/h and maximum consumption of 161.2, 123.4, 111.1 and 111.1 mg O2/kg/h; consumption peaked 30-50 minutes after feeding; the fasting (standard) rate after 3 days without feed was 39.31 mg O2/kg/h; daily means did not differ significantly between feeding frequencies.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: commercial-scale RAS tank, inflow-outflow DO logged every 50 s for 24 h; water temperature not given in the abstract

## Source

- Source ID: `kim_jo_1999_kjfas_32_144`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1), read from the English abstract only; the full text is in Korean and the host blocked the PDF.)
- Confidence: low. Reason: Only tilapia study found that gives meal peaks by feeding frequency at farm scale; the fed/fasted ratio (about 2) agrees with Biswas & Takeuchi 2002 (FST_0017) and Boyd 2011 (FST_0011); temperature not given.
- Corroboration: corroborated; `kim_jo_1999_kjfas_32_144`, `biswas_takeuchi_2002_fish_sci_68_543`, `boyd_2011_gsa_advocate_do_respiration`
- Certainty (GRADE): low; downgraded for risk_of_bias (read from abstract only), imprecision (water temperature not given)
- Rank: not recorded
- Qualifiers: species tilapia, life stage about 400 g, system type recirculating aquaculture tank

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Species/Tilapia|Tilapia]]
