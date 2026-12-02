---
fact_id: "OWQ_0022"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "watten_ista7_co2_control_slides"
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
  - topic/ph-alkalinity
  - concept/dissolved-co2
---

# OWQ_0022

> At 100 mg/L alkalinity, equilibrium dissolved CO2 is about 70 mg/L at pH 6.5, 20 mg/L at pH 7.0 and 3 mg/L at pH 8.0, and a packed-column stripper removes about 60 percent of CO2 with 1,000 ppm in the stripping air but about 20 percent with 5,000 ppm.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS degassing

## Source

- Source ID: `watten_ista7_co2_control_slides`
- Section: `unknown`
- Source type: `course_material`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Course slides, Tier 2.)
- Confidence: low. Reason: Values read from graphs in course slides; SRAC 464 gives a consistent pond example (12.8 mg/L at pH 7.2). The stripping result matters for CO2-enriched greenhouse air (inference).
- Corroboration: single_source; `watten_ista7_co2_control_slides`, `srac_464`
- Certainty (GRADE): low; downgraded for inconsistency (single source, consistency not checkable), imprecision (wide range or few data points)
- Rank: not recorded
- Qualifiers: ph 6.5-8.0

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/Dissolved CO2|Dissolved CO2]]
