---
fact_id: "FEED_0002"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "ncrac_114_riche_garling_2003"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - topic/oxygen-water-quality
  - concept/fish-feeding-ration
  - concept/dissolved-oxygen-needs
  - species/tilapia
---

# FEED_0002

> NCRAC Fact Sheet 114: 'Dissolved oxygen levels should be maintained above 5.0 ppm for best growth'; 'At dissolved oxygen levels between 3.0-5.0 ppm feeding should be reduced' and 'feeding should be stopped at dissolved oxygen levels below 3.0 ppm'; 'When ammonia concentrations remain elevated, or fish show signs of stress, feeding should be reduced or stopped'; 'Fish should be fed less when water temperature decreases.' The sheet gives no amount for the reduction.

## Context

- system: intensive recirculating tanks

## Source

- Source ID: `ncrac_114_riche_garling_2003`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Regional aquaculture center extension fact sheet; values read from the PDF text.)
- Confidence: medium. Reason: Tier 1 extension rule; agrees in direction with the measured intake response to DO (Tran-Duy 2012, growth_feed_model.oxygen_response) and with SRAC 282 operating DO 5.0-7.5 mg/L (OWQ_0001). The 3 mg/L stop point is a rule of thumb, not a measured threshold.
- Corroboration: corroborated; `ncrac_114_riche_garling_2003`, `tran_duy_2012_aquac_res`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate; downgraded for imprecision (the reduction between 3 and 5 ppm has no amount)
- Rank: not recorded
- Qualifiers: species tilapia, system type recirculating aquaculture

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 039 A2: accept FEED_0002
- Record: Approval Batches 039 and 040, approved as recommended (project chat 2026-12-05 04:32 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Species/Tilapia|Tilapia]]
