---
fact_id: "OWQ_0051"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "ds18b20_datasheet"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/oxygen-water-quality
  - topic/components-design
  - concept/water-temperature-control
---

# OWQ_0051

> A DS18B20 digital temperature sensor reads to plus or minus 0.5 C from -10 to 85 C (resolution down to 0.0625 C); Pt100 sensors to IEC 60751 are Class A plus or minus (0.15 + 0.002 t) C and Class B plus or minus (0.3 + 0.005 t) C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: sensors

## Source

- Source ID: `ds18b20_datasheet`
- Section: `unknown`
- Source type: `manufacturer_datasheet_and_standard`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Manufacturer datasheet and standard, Tier 2.)
- Confidence: medium. Reason: Manufacturer specs and a standard read via a manufacturer page; field drift is not included (a faulty sensor overshot the GEOFOOD target by about 0.8 C).
- Corroboration: single_source; `ds18b20_datasheet`, `jumo_pt100_iec_60751`
- Certainty (GRADE): moderate; downgraded for inconsistency (single source, consistency not checkable)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Water Temperature Control and Measurement|Water Temperature Control and Measurement]]
