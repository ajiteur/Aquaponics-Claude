---
fact_id: "OWQ_0047"
domain: "water_quality"
topic: "Energy and Climate"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "wur_wpr_1054_geofood"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/energy-climate
  - topic/oxygen-water-quality
  - concept/heating-systems
  - concept/water-temperature-control
  - species/tilapia
---

# OWQ_0047

> A fish system in a Dutch greenhouse held water at 28 C within 0.2 C through a heat exchanger on the greenhouse heating network (residual geothermal heat), but drifted to 26-27.5 C in winter when 10-15 C make-up water came in, until the hot side was raised from 35 to 45 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS in a Dutch greenhouse

## Source

- Source ID: `wur_wpr_1054_geofood`
- Section: `unknown`
- Source type: `research_institute_report`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Wageningen research report, Tier 2.)
- Confidence: medium. Reason: One measured Dutch case; no heat-pump COP or energy per kg fish given. Shows make-up water temperature drives heat demand.
- Corroboration: single_source; `wur_wpr_1054_geofood`
- Certainty (GRADE): moderate; downgraded for inconsistency (single source, consistency not checkable)
- Rank: not recorded
- Qualifiers: location Netherlands, temperature c target 28

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Heating Systems|Heating Systems]]
- [[Concepts/Water Temperature Control and Measurement|Water Temperature Control and Measurement]]
- [[Species/Tilapia|Tilapia]]
