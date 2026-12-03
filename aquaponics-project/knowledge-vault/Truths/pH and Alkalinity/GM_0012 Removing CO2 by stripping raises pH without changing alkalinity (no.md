---
fact_id: "GM_0012"
domain: "water_quality"
topic: "pH and Alkalinity"
type: "mechanism"
confidence: "medium"
status: "accepted"
source_id: "watten_ista7_co2_control_slides"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/growing_methods_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - water_quality
  - accepted
  - topic/ph-alkalinity
  - topic/oxygen-water-quality
  - concept/dissolved-co2
  - concept/growing-methods
---

# GM_0012

> Removing CO2 by stripping raises pH without changing alkalinity (no alkalinity is lost or gained across a device that only removes CO2); in a worked RAS example at 100 mg/L alkalinity, a stripper taking CO2 from 40 to 13.6 mg/L raised pH from 6.8 to 7.2.

## Context

- system: RAS packed-column stripper

## Source

- Source ID: `watten_ista7_co2_control_slides`
- Section: `unknown`
- Source type: `course_material`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Course material by established RAS engineers, not peer-reviewed.)
- Confidence: medium. Reason: Standard carbonate chemistry; the project's carbonate model (src/ph_buffer.py) gives the same direction and similar values; Karimi 2020 measured higher outlet than inlet pH across a trickling filter.
- Corroboration: corroborated; `watten_ista7_co2_control_slides`, `karimi_2020_aquaeng_88_102042`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (course slides, not peer-reviewed)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 019 A2: accepted as a truth
- Record: Approval Batches 019 and 020, approved as recommended (project chat 2026-12-03 04:20 Europe/Amsterdam)

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved CO2|Dissolved CO2]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
