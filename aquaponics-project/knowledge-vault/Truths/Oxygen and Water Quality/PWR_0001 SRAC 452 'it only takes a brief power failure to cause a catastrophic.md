---
fact_id: "PWR_0001"
domain: "operations"
topic: "Oxygen and Water Quality"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "srac_452"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/power_cut_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - operations
  - accepted
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/dissolved-oxygen-needs
  - concept/fish-survival
  - concept/pumps-aeration
---

# PWR_0001

> SRAC 452: 'it only takes a brief power failure to cause a catastrophic fish loss'; in a warmwater system at 84 F starting from saturated oxygen, 1/2 pound fish at 1/4 pound per gallon reach 3 ppm ('a stressful level for fish') in 'only 16 minutes', and 1 pound fish at 1 pound per gallon in 'less than 6 minutes'; an automatic transfer switch should start the backup generator, automatic phone alarms 'are inexpensive and are essential', and a tank of pure oxygen with a solenoid valve that opens automatically 'can provide sufficient dissolved oxygen to keep the fish alive during power failures'; respiration rises 'dramatically' as fish digest food.

## Context

- system: recirculating tank culture, warm water
- scale: commercial

## Source

- Source ID: `srac_452`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Extension fact sheet (Tier 1 in the Source Trust Policy), quoted; read with the web-fetch tool.)
- Confidence: medium. Reason: A worked example, not a measurement: species, tank volume, O2 rate and feeding state are not stated. The times agree with the after-meal case of the FST_0009 table within about 20 percent.
- Corroboration: corroborated; `srac_452`, `bergheim_2022_fishfarmingexpert_ras_oxygen`, `srac_282`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: temperature c 28.9, system type recirculating_aquaculture

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 050 A1: accept PWR_0001
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
