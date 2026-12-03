---
fact_id: "WAT_0017"
domain: "climate"
topic: "Energy and Climate"
type: "model"
confidence: "medium"
status: "provisional"
source_id: "fao_56_allen_1998"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - climate
  - candidate
  - topic/energy-climate
  - topic/system-basics
  - concept/water-use
  - concept/site-climate
---

# WAT_0017

> FAO-56 gives the Hargreaves equation as an alternative for reference evapotranspiration when only air temperature is available: ETo = 0.0023 (Tmean + 17.8) (Tmax - Tmin)^0.5 Ra, with ETo and Ra in mm/day (Eq. 52); it should be verified in each new region against FAO Penman-Monteith, tends to underpredict at high wind (u2 > 3 m/s) and to overpredict at high relative humidity.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: reference grass evapotranspiration, outdoor

## Source

- Source ID: `fao_56_allen_1998`
- Section: `unknown`
- Source type: `un_agency_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO technical standard (Tier 1), the reference text for crop water requirements.)
- Confidence: medium. Reason: Standard, widely used method. The equation and its limits were read from an extracted summary of the FAO page, not word for word; the step-2 test checks the code against FAO's worked examples. Monthly means smooth out daily extremes.
- Corroboration: single_source; `fao_56_allen_1998`
- Certainty (GRADE): moderate; downgraded for indirectness (outdoor grass reference, not a greenhouse crop)
- Rank: not recorded
- Qualifiers: system type field_reference

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Site Climate Data|Site Climate Data]]
