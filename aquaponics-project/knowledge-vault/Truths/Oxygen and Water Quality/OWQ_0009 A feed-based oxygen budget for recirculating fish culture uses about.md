---
fact_id: "OWQ_0009"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "timmons_ista7_loading_growth_slides"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-02"
tags:
  - truth
  - water_quality
  - accepted
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/oxygen-demand
---

# OWQ_0009

> A feed-based oxygen budget for recirculating fish culture uses about 0.25 kg O2 per kg feed for fish, 0.12 for nitrifiers and 0.13 for heterotrophs (up to 0.5 when solids stay in the system), about 0.50 in total, with about 1 kg suggested for design when solids handling is poor.

## Context

- system: RAS

## Source

- Source ID: `timmons_ista7_loading_growth_slides`
- Section: `unknown`
- Source type: `course_material`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Course slides by the RAS textbook author, Tier 2; corroborated by an extension sheet.)
- Confidence: medium. Reason: SRAC 451 brackets the total at 0.3-0.75 lb O2 per lb feed and Watten et al. give 0.25-0.5 for fish; generic warm-water RAS values, no total measured in a coupled aquaponics system. Not total oxygen demand of a real system.
- Corroboration: corroborated; `timmons_ista7_loading_growth_slides`, `srac_451`, `watten_ista7_co2_control_slides`
- Certainty (GRADE): moderate; downgraded for indirectness (other species, system, scale or water than coupled tilapia aquaponics)
- Rank: not recorded
- Qualifiers: system type ras

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 013 C1: accepted as a truth
- Record: Approval Batch 013, approved as recommended (project chat 2026-12-02 16:53 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
