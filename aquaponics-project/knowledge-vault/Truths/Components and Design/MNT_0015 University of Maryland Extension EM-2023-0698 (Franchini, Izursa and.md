---
fact_id: "MNT_0015"
domain: "operations"
topic: "Components and Design"
type: "cost_reference"
confidence: "medium"
status: "provisional"
source_id: "umd_em_2023_0698_low_cost_aquaponics"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/maintenance_materials_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/components-design
  - topic/costs-economics
  - concept/maintenance-materials
  - concept/capital-costs
---

# MNT_0015

> University of Maryland Extension EM-2023-0698 (Franchini, Izursa and Little, updated 23 October 2024) costs a low-cost IBC media-bed unit at 2023 US prices: food-grade repurposed 275-gallon IBC USD 65, air pump USD 74.60, air stone USD 6, grow media four 50 L bags USD 149.44, biofilter kit USD 75.67, total stated USD 405.35 (the line items sum to USD 409.35); about 10 percent of the water is lost to evaporation each week; dechlorinate top-up water for about 24 hours with an air bubbler; 'Cleaning the tank ensures there are no trace materials from the previous cargo that can harm the fish'; the filled tank weighs 'up to 2,330 lbs'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small IBC media-bed aquaponics

## Source

- Source ID: `umd_em_2023_0698_low_cost_aquaponics`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University extension build guide.)
- Confidence: medium. Reason: The IBC price matches the repo inventory row (USD 65, same source) and NL used-IBC range EUR 59-369; the stated total has a USD 4 arithmetic slip, recorded as found. US prices are a cross-check only, not a test-market price.
- Corroboration: single_source; `umd_em_2023_0698_low_cost_aquaponics`
- Certainty (GRADE): low; downgraded for indirectness (US household-scale build, 2023 prices)
- Rank: not recorded
- Qualifiers: system type small IBC media-bed aquaponics, scale household, location US

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
- [[Concepts/Capital Costs and Depreciation|Capital Costs and Depreciation]]
