---
fact_id: "CD_0001"
domain: "system_design"
topic: "Components and Design"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "uvi_aquaponic_system_design"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/component_design_facts.json"
approved_by: "Ajit"
approved_date: "2026-11-25"
tags:
  - truth
  - system_design
  - accepted
  - topic/components-design
  - concept/fish-production-density
  - concept/system-sizing
  - species/tilapia
---

# CD_0001

> The UVI commercial aquaponic system produced about 5 t of tilapia a year from four 7.8 m3 rearing tanks, about 160 kg of fish per m3 of rearing tank per year.

## Context

- system: UVI commercial-scale coupled DWC raft, 214 m2 grow area, 4 rearing tanks
- location: St. Croix, US Virgin Islands, tropical
- species: tilapia with lettuce or basil

## Source

- Source ID: `uvi_aquaponic_system_design`
- Section: `system_summary`
- Source type: `institutional_report`

## Reliability

- Source tier: tier_1
- Source gate: trusted (university_research_station_design_summary)
- Confidence: medium. Reason: Direct figures, arithmetic checks (5,000 / 31.2 = 160); one site, tropical water.
- Corroboration: corroborated; `ista9_rakocy_commercial_scale_aquaponic_system`
- Certainty (GRADE): moderate; downgraded for indirectness (indirect evidence (other system, species, scale or derived))
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Both UVI design documents give the same numbers.

## Approval

- Accepted. Approved by Ajit on 2026-11-25.
- Scope: truth CD_0001 (medium confidence, Tier 1-2 corroborated)
- Record: Approval Batch 001, approved as recommended (thread message 2026-11-25 23:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
- [[Species/Tilapia|Tilapia]]
