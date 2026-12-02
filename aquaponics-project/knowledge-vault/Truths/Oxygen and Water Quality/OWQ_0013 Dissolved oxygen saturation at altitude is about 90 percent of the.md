---
fact_id: "OWQ_0013"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "ysi_xa00055_o2_solubility_table"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/oxygen-water-quality
  - topic/energy-climate
  - concept/oxygen-demand
---

# OWQ_0013

> Dissolved oxygen saturation at altitude is about 90 percent of the sea-level value at 684 mm Hg (about 880 m) and 89 percent at 676 mm Hg (about 972 m); the standard atmosphere gives 90.8 kPa at 914 m.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: fresh water

## Source

- Source ID: `ysi_xa00055_o2_solubility_table`
- Section: `unknown`
- Source type: `manufacturer_technical_note`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Manufacturer technical note, corroborated by official and textbook sources.)
- Confidence: medium. Reason: Manufacturer table (Tier 3) consistent with the USGS pressure factor and the textbook standard atmosphere; weather shifts true station pressure by a few percent.
- Corroboration: corroborated; `ysi_xa00055_o2_solubility_table`, `engineering_toolbox_air_altitude_pressure`, `anderson_mcgraw_hill_ch3_standard_atmosphere`, `usgs_tm_2011_03_do_saturation`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
