---
fact_id: "OWQ_0025"
domain: "water_quality"
topic: "Components and Design"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "srac_454"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/suspended-solids
  - concept/system-sizing
---

# OWQ_0025

> Solids capture differs widely by device: the UVI clarifier removes about 50 percent by design (netting tanks take the rest, keeping solids for mineralisation), a radial-flow settler removed 77.9 percent and a swirl separator 37.1 percent in a trout RAS, and a UVI-type raft trial found no TSS or yield difference between clarifier and swirl separator.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: RAS and UVI-type aquaponics

## Source

- Source ID: `srac_454`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Extension and peer-reviewed sources (Tier 1).)
- Confidence: medium. Reason: Removal depends on design flow and inflow TSS (swirl separators 37 vs 80 percent in two studies): context split. Some read as abstracts or summaries.
- Corroboration: conflicting; `srac_454`, `davidson_summerfelt_2005_radial_vs_swirl`, `danaher_2013_jwas_44_374`, `ebeling_vinci_ista7_solids_control_slides`
- Certainty (GRADE): moderate; downgraded for inconsistency (sources disagree or use different bases), risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Suspended Solids|Suspended Solids]]
- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
