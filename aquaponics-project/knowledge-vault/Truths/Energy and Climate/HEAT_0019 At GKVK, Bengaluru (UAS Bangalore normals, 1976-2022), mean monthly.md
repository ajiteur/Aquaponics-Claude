---
fact_id: "HEAT_0019"
domain: "climate"
topic: "Energy and Climate"
type: "measurement"
confidence: "medium"
status: "provisional"
source_id: "uas_gkvk_normals_1972_2022"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/heating_climate_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - climate
  - candidate
  - topic/energy-climate
  - concept/site-climate
  - concept/greenhouse-cooling
  - market/india
---

# HEAT_0019

> At GKVK, Bengaluru (UAS Bangalore normals, 1976-2022), mean monthly maximum air temperature is 26.3-33.6 C (highest in April) and the lower of the two daily relative humidity readings is 34-35% in March-April and 52-58% in June-December; the higher reading is 77-89% all year. Pan evaporation is 4.2-7.5 mm/day.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: weather station normals
- location: GKVK campus, Bengaluru, Karnataka

## Source

- Source ID: `uas_gkvk_normals_1972_2022`
- Section: `unknown`
- Source type: `university_weather_station_record`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University agrometeorology station normals (Tier 1).)
- Confidence: medium. Reason: Station normals over about 46 years. The table labels the two humidity readings 'I Hr' and 'II Hr' without the hour; the low reading is taken as the afternoon one. Maximum temperatures are close to the IMD 1991-2020 normals already in the climate table (28.4-34.1 C).
- Corroboration: corroborated; `uas_gkvk_normals_1972_2022`, `climate_normals_bengaluru_1991_2020`
- Certainty (GRADE): moderate; downgraded for indirectness (reading hours not labelled)
- Rank: not recorded
- Qualifiers: location India (Karnataka)

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Site Climate Data|Site Climate Data]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
- [[Markets/India|India]]
