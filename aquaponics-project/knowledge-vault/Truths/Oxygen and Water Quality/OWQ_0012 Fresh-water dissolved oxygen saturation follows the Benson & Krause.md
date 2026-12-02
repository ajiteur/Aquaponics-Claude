---
fact_id: "OWQ_0012"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "high"
status: "accepted"
source_id: "usgs_tm_2011_03_do_saturation"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-02"
tags:
  - truth
  - water_quality
  - accepted
  - topic/oxygen-water-quality
  - concept/oxygen-demand
---

# OWQ_0012

> Fresh-water dissolved oxygen saturation follows the Benson & Krause equations adopted by USGS: 9.09, 8.26 and 7.56 mg/L at 20, 25 and 30 C at 1 atm, falling in proportion to (station pressure - water vapour pressure).

## Context

- system: fresh water, salinity 0

## Source

- Source ID: `usgs_tm_2011_03_do_saturation`
- Section: `unknown`
- Source type: `official_agency_method`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official USGS method (Tier 1).)
- Confidence: high. Reason: Coded equations reproduce the YSI solubility table to two decimals at 20, 25 and 30 C (check values 9.0924, 8.2635, 7.5588).
- Corroboration: corroborated; `usgs_tm_2011_03_do_saturation`, `ysi_xa00055_o2_solubility_table`
- Certainty (GRADE): high
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 013 C1: accepted as a truth
- Record: Approval Batch 013, approved as recommended (project chat 2026-12-02 16:53 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
