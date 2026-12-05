---
fact_id: "PRB_0005"
domain: "operations"
topic: "System Basics"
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
  - topic/system-basics
  - topic/components-design
  - concept/pumps-aeration
  - concept/aquaponics-principles
---

# PRB_0005

> FAO TP 589 routine management, daily: 'Check that the water and air pumps are working well, and clean their inlets from obstructions'; check water flow, water level, leaks and temperature; 'Feed the fish (2-3 times a day if possible)'; remove dead fish; 'Remove solids from the clarifier and rinse any filters'. Weekly: test pH, ammonia, nitrite and nitrate 'before feeding the fish'; 'Check that plant roots are not obstructing any pipes or water flow'. Monthly: clean the biofilter, clarifier and all filters; weigh a sample of fish and check for disease.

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
- Confidence: medium. Reason: FAO manual routine list; agrees with the Oklahoma State maintenance list in the equipment inventory notes.
- Corroboration: corroborated; `fao_tp589_somerville_2014_farmhub`, `osu_media_bed_maintenance`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read through a reproduction, not the FAO PDF)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/Aquaponics Principles|Aquaponics Principles]]
