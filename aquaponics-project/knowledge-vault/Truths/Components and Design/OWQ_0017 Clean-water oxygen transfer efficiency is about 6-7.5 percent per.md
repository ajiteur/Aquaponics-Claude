---
fact_id: "OWQ_0017"
domain: "water_quality"
topic: "Components and Design"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "stenstrom_rosso_2010_ucla_aeration_notes"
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

# OWQ_0017

> Clean-water oxygen transfer efficiency is about 6-7.5 percent per metre of submergence for fine-pore diffusers (also stated as 3-4 percent) and up to about 3 percent per metre for coarse bubbles, so diffusers 0.3-1.5 m deep dissolve only a few to about 10 percent of the oxygen in the air.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: wastewater basins, clean water

## Source

- Source ID: `stenstrom_rosso_2010_ucla_aeration_notes`
- Section: `unknown`
- Source type: `course_material`

## Reliability

- Source tier: tier_2
- Source gate: conditional (University course notes by aeration researchers, Tier 2.)
- Confidence: low. Reason: Wastewater basins deeper than aquaponics tanks; the source states two fine-pore ranges. The shallow-depth total is derived arithmetic.
- Corroboration: conflicting; `stenstrom_rosso_2010_ucla_aeration_notes`
- Certainty (GRADE): low; downgraded for indirectness (other species, system, scale or water than coupled tilapia aquaponics), inconsistency (sources disagree or use different bases)
- Rank: not recorded
- Qualifiers: system type wastewater

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
