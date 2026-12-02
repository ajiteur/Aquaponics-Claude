---
fact_id: "OWQ_0018"
domain: "water_quality"
topic: "Components and Design"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "srac_453"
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
  - concept/pumps-aeration
  - concept/system-sizing
---

# OWQ_0018

> Recirculating tank design practice injects air no deeper than about 1.5 m to limit dissolved gas pressure, sizes aeration to replace all oxygen in 20-30 minutes at peak feeding with a 1.5 safety factor on the peak ration, and restores power or blowers within 20 minutes.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: commercial RAS

## Source

- Source ID: `srac_453`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official extension fact sheet (Tier 1).)
- Confidence: medium. Reason: Design rules, not measurements; SRAC 451 adds that aeration failure can lose a crop in half an hour.
- Corroboration: single_source; `srac_453`
- Certainty (GRADE): moderate; downgraded for inconsistency (single source, consistency not checkable)
- Rank: not recorded
- Qualifiers: system type ras

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
