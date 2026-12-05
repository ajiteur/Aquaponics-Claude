---
fact_id: "PRB_0007"
domain: "operations"
topic: "Components and Design"
type: "range"
confidence: "low"
status: "provisional"
source_id: "osu_media_bed_maintenance"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/operating_problem_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/components-design
  - concept/pumps-aeration
---

# PRB_0007

> Grower and extension reports collected in the equipment inventory research (read 2026-11-25): Oklahoma State extension lists power or pump failure as making dissolved oxygen fall, and leaks as draining the water, 'stressing and killing the fish and plants'; an Australian grower blog recounts a main pump unplugged by a child ('the fish were all dead by the next morning') and an aerator unplugged for a power tool and forgotten, a pump that failed because its filter screen was never cleaned, and a 12 V car-battery backup that lasted only about 2 h, with the warnings that batteries self-discharge and an untested backup may be flat.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics, grower reports

## Source

- Source ID: `osu_media_bed_maintenance`
- Section: `unknown`
- Source type: `extension_fact_sheet_and_grower_reports`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Tier 2 extension plus Tier 3 single-site grower anecdotes, read in an earlier thread.)
- Confidence: low. Reason: The failure mode is corroborated (OSU, FAO TP 589, SRAC 282); the anecdotes and the 2 h battery runtime are single-source.
- Corroboration: corroborated; `osu_media_bed_maintenance`, `ecofilms_battery_backup`, `fao_tp589_somerville_2014_farmhub`
- Certainty (GRADE): low; downgraded for risk_of_bias (anecdotes)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
