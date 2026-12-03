---
fact_id: "WAT_0005"
domain: "system_comparison"
topic: "Published Systems"
type: "comparison"
confidence: "low"
status: "provisional"
source_id: "food_water_watch_2009_ras_water"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_comparison
  - candidate
  - topic/published-systems
  - topic/system-basics
  - concept/water-use
  - concept/validation-datasets
  - species/tilapia
  - species/lettuce
---

# WAT_0005

> A UVI commercial aquaponic system (about 29,000 gallons) needed a daily water addition of 1 to 1.5 percent of system volume, lost in waste removal, evaporation and evapotranspiration from plants; the fact sheet works this out as about 7.6 gallons per pound of lettuce (about 63 L/kg, our conversion).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: UVI commercial-scale coupled aquaponics, tilapia and lettuce
- location: St. Croix, USVI

## Source

- Source ID: `food_water_watch_2009_ras_water`
- Section: `unknown`
- Source type: `advocacy_fact_sheet`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Advocacy fact sheet (Tier 3) hosted by a university extension site.)
- Confidence: low. Reason: Names the causes of the UVI make-up water that the accepted NITR UVI truth left unstated, but gives no split. The L/kg figure is the sheet's own arithmetic and depends on the lettuce yield it used. The 1-1.5% matches the accepted UVI 1.5% and SRAC 454 (under 2%).
- Corroboration: corroborated; `food_water_watch_2009_ras_water`, `kysu_2021_aquaponics_manual`
- Certainty (GRADE): low; downgraded for risk_of_bias (advocacy fact sheet), imprecision (derived per-kg figure)
- Rank: not recorded
- Qualifiers: system type coupled_aquaponics, location US Virgin Islands

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Published Systems/Published Systems|Published Systems]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Validation Datasets|Validation Datasets]]
- [[Species/Tilapia|Tilapia]]
- [[Species/Lettuce|Lettuce]]
