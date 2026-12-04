---
fact_id: "FST_0002"
domain: "operations"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "srac_282_tank_culture_tilapia_2009"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - topic/oxygen-water-quality
  - concept/fish-life-stages
  - concept/fish-production-density
  - species/tilapia
---

# FST_0002

> SRAC 282: highly aerated tilapia tanks in which fish are fed for good growth "have a maximum biomass density of about 0.25 pound per gallon" (about 30 kg/m3); where supplemental oxygen is applied and vigorous aeration is not used, maximum density "can often exceed 0.50 pound per gallon (60 kg/m3)", and some designs routinely use 0.75 to 1.0 pound per gallon (90 to 120 kg/m3); high densities "create a vulnerability to disaster if power outages or equipment failure occur".

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: tank culture, by oxygen supply

## Source

- Source ID: `srac_282_tank_culture_tilapia_2009`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Regional extension fact sheet, quoted; values are design limits, not measurements.)
- Confidence: medium. Reason: Tier 1 design guidance; UVI aquaponics harvested about 61.5 kg/m3 with diffused aeration only (FISH_0006), above the 30 kg/m3 aerated limit, so the limit depends on system context.
- Corroboration: conflicting; `srac_282_tank_culture_tilapia_2009`, `uvi_ista6_rakocy_2004`
- Certainty (GRADE): moderate; downgraded for inconsistency (UVI aquaponics exceeded the aerated limit (context split))
- Rank: not recorded
- Qualifiers: species tilapia, system type tank culture

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
