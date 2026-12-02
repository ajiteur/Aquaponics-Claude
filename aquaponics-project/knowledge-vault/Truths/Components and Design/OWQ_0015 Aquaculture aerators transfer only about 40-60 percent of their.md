---
fact_id: "OWQ_0015"
domain: "water_quality"
topic: "Components and Design"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "boyd_2015_gsa_efficiency_of_mechanical_aeration"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/pumps-aeration
---

# OWQ_0015

> Aquaculture aerators transfer only about 40-60 percent of their standard aeration efficiency in the field when pond DO is held near 3-4 mg/L.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: ponds

## Source

- Source ID: `boyd_2015_gsa_efficiency_of_mechanical_aeration`
- Section: `unknown`
- Source type: `trade_article_by_researcher`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Trade articles by the leading aeration researcher, Tier 2.)
- Confidence: medium. Reason: Two articles by the same author (40-50 and 40-60 percent): consistent, but not independent. The candidate field-correction equation gives 0.52 under the same conditions.
- Corroboration: corroborated; `boyd_2015_gsa_efficiency_of_mechanical_aeration`, `boyd_2004_gsa_overview_mechanical_pond_aeration`
- Certainty (GRADE): moderate; downgraded for indirectness (other species, system, scale or water than coupled tilapia aquaponics)
- Rank: not recorded
- Qualifiers: system type pond

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
