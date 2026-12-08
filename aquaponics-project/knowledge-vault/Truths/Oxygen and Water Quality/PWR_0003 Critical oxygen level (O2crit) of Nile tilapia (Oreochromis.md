---
fact_id: "PWR_0003"
domain: "physiology"
topic: "Oxygen and Water Quality"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "fernandes_rantin_1989_via_conphys_cot029"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/power_cut_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - physiology
  - accepted
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/dissolved-oxygen-needs
  - concept/fish-survival
  - species/tilapia
---

# PWR_0003

> Critical oxygen level ([O2]crit) of Nile tilapia (Oreochromis niloticus): 11 +/- 3 percent air saturation at 25 C for 301 +/- 46 g fish, and 19 percent at 35 C (Fernandes and Rantin 1989, converted from mmHg with 100 percent saturation = 159 mmHg, in a Conservation Physiology compilation table).

## Context

- system: laboratory respirometry

## Source

- Source ID: `fernandes_rantin_1989_via_conphys_cot029`
- Section: `unknown`
- Source type: `peer_reviewed_compilation`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed compilation (Tier 1); only the table row was read, not the 1989 paper.)
- Confidence: medium. Reason: At 25 C, 11 percent saturation is about 0.9 mg/L, close to the 0.8 mg/L short-survival value of OWQ_0001; Seibel and Deutsch 2020 call tilapia Pcrit values 'inconsistent and highly variable' between studies.
- Corroboration: corroborated; `fernandes_rantin_1989_via_conphys_cot029`, `srac_282`, `bergstedt_2021_cbp_a_257_110956`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: temperature c {'low': 25, 'high': 35}, species tilapia, life stage grow-out

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 050 A3: accept PWR_0003
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
