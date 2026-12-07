---
fact_id: "PRB_0001"
domain: "operations"
topic: "Components and Design"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/operating_problem_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - operations
  - accepted
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/pumps-aeration
  - concept/dissolved-oxygen-needs
---

# PRB_0001

> FAO TP 589 troubleshooting table: when the pump stops because the power is off, oxygen drops; options are a DC backup system where mains power is unreliable, pouring sump water into the fish tank by hand every 1-2 hours until power returns, or an elevated 200-litre container that slowly releases water to make bubbles. When the pump stops with the power on, it is broken, faulty or clogged: 'Check and clear any obstructions on pre-filter or in pipes', and swap a faulty pump quickly.

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; every quote checked word for word on p. 138.)
- Confidence: medium. Reason: FAO manual, checked in the FAO PDF; power or pump loss as the main failure is corroborated by Oklahoma State extension and grower reports (equipment inventory research notes, PRB_0007).
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `osu_media_bed_maintenance`, `ecofilms_battery_backup`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 048 A3: accept PRB_0001 (read in the FAO PDF)
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
