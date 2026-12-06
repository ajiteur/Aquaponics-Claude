---
fact_id: "MNT_0009"
domain: "operations"
topic: "Components and Design"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/maintenance_materials_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - operations
  - accepted
  - topic/components-design
  - concept/maintenance-materials
  - concept/farm-routines-records
---

# MNT_0009

> FAO TP 589 routine management, component tasks: daily, 'Check that the water and air pumps are working well, and clean their inlets from obstructions' and 'Remove solids from the clarifier and rinse any filters'; weekly, 'Clear fish waste from the bottom of fish tanks and in the biofilter' and 'Check that plant roots are not obstructing any pipes or water flow'; monthly, 'Clean out the biofilter, clarifier and all the filters' and 'Clean the bottom of the fish tank using fish nets'. The lists are guidelines, not exhaustive.

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; the FAO quotes checked word for word on pp. 136.)
- Confidence: medium. Reason: The UVI commercial system cleans more often (clarifier three times a day, filter netting once or twice a week: MNT_0010); OSU says check all parts for clogging 'periodically'. Context split by scale. Overlaps FFP_0002 (whole routine); this truth keeps the component tasks.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `srac_454_rakocy_masser_losordo_aquaponics`, `osu_aquaponics_fact_sheet`
- Certainty (GRADE): moderate; downgraded for indirectness (household-scale units)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics, scale small-scale

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 044: accept MNT_0009
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
