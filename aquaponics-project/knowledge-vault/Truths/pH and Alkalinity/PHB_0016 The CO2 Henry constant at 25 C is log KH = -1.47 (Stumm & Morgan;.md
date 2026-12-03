---
fact_id: "PHB_0016"
domain: "water_quality"
topic: "pH and Alkalinity"
type: "parameter"
confidence: "high"
status: "provisional"
source_id: "stumm_morgan_1996_via_aqion"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/ph_buffer_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/ph-alkalinity
  - topic/oxygen-water-quality
  - concept/dissolved-co2
---

# PHB_0016

> The CO2 Henry constant at 25 C is log KH = -1.47 (Stumm & Morgan; WATEQ4F -1.468), and the 2023 global mean atmospheric CO2 was 419.31 ppm (NOAA GML); together they give about 0.62 mg/L dissolved CO2 in water at equilibrium with outdoor air at 1 atm and 25 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: any freshwater loop open to air
- note: 0.62 mg/L is our arithmetic; greenhouse air with CO2 enrichment holds more; no temperature correction

## Source

- Source ID: `stumm_morgan_1996_via_aqion`
- Section: `unknown`
- Source type: `textbook_and_official_statistics`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Standard aquatic chemistry constant (two databases agree) and official NOAA monitoring statistics.)
- Confidence: high. Reason: Two independent constant datasets agree; NOAA is an official series. Matches the 0.63 mg/L reference value already in the pH buffer model.
- Corroboration: corroborated; `stumm_morgan_1996_via_aqion`, `ball_nordstrom_1991_wateq4f`, `noaa_gml_co2_global_mean`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved CO2|Dissolved CO2]]
