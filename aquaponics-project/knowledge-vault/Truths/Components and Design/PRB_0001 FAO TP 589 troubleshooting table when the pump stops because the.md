---
fact_id: "PRB_0001"
domain: "operations"
topic: "Components and Design"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_somerville_2014_farmhub"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/operating_problem_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/pumps-aeration
  - concept/dissolved-oxygen-needs
---

# PRB_0001

> FAO TP 589 troubleshooting table: when the pump stops because the power is off, oxygen drops; options are a DC backup system where mains power is unreliable, pouring sump water into the fish tank by hand every 1-2 hours until power returns, or an elevated 200-litre container that slowly releases water to make bubbles. When the pump stops with the power on, it is broken, faulty or clogged: 'Check and clear any obstructions on pre-filter or in pipes', and swap a faulty pump quickly.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014_farmhub`
- Section: `unknown`
- Source type: `official_manual`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO Fisheries and Aquaculture Technical Paper 589 (Somerville et al. 2014), read through the FarmHub reproduction ('reproduced with permission') because the FAO host is blocked from the cloud container; wording not checked line by line against the FAO PDF.)
- Confidence: medium. Reason: FAO manual; power or pump loss as the main failure is corroborated by Oklahoma State extension and grower reports (equipment inventory research notes, PRB_0007).
- Corroboration: corroborated; `fao_tp589_somerville_2014_farmhub`, `osu_media_bed_maintenance`, `ecofilms_battery_backup`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read through a reproduction, not the FAO PDF)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
