---
fact_id: "HEAT_0011"
domain: "environment"
topic: "Energy and Climate"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "iima_2007_09_04_sharan"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/heating_climate_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - environment
  - candidate
  - topic/energy-climate
  - concept/greenhouse-cooling
  - market/india
---

# HEAT_0011

> In an arid-area greenhouse in Kutch, the empty unshaded house at 1 pm ran 13.5-20.5 C above outside with all vents closed and 4.2-5.9 C above with vents open; with a crop and top shading in June 2005 the gain was 9.8 C closed, 3.1 C with vents open, 2.5 C with an earth-tube heat exchanger and 1.2 C with the exchanger plus fogging.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small polyhouse, natural ventilation, shade, earth-tube heat exchanger, fogging
- location: Kothara, Kutch, India (hot arid)

## Source

- Source ID: `iima_2007_09_04_sharan`
- Section: `unknown`
- Source type: `business_school_working_paper`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Working paper, not peer reviewed (Tier 3).)
- Confidence: low. Reason: Measured at one site; arid climate. Direction (a naturally ventilated house runs a few degrees above outside; shade and evaporation pull it back) agrees with Gupta 2020 (Goa) and with ICAR advice that shading is needed in summer.
- Corroboration: corroborated; `iima_2007_09_04_sharan`, `gupta_2020_actahort_1271`, `iima_2009_11_04_sharan`
- Certainty (GRADE): low; downgraded for risk_of_bias (working paper), indirectness (arid site)
- Rank: not recorded
- Qualifiers: system type greenhouse, location India (Gujarat)

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
- [[Markets/India|India]]
