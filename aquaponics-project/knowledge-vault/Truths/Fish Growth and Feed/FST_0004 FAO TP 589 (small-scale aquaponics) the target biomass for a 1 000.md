---
fact_id: "FST_0004"
domain: "operations"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - operations
  - accepted
  - topic/fish-growth-feed
  - topic/components-design
  - concept/fish-life-stages
  - concept/fish-production-density
---

# FST_0004

> FAO TP 589 (small-scale aquaponics): "the target biomass for a 1 000 litre tank is 10-20 kg", with a "maximum stocking biomass of 20 kg/m3", and "A low initial stocking density is a good practice for immature aquaponic systems".

## Context

- system: small-scale aquaponics, about 1 m3 fish tank

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO technical paper, quoted from a full-text mirror.)
- Confidence: medium. Reason: Tier 1 manual for the scale of our starter units; small-tank trials also lose growth at 3-12 kg/m3 (FISH_0017, FISH_0028), while commercial UVI tanks reach about 60 kg/m3, so the limit is context-specific.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate; downgraded for indirectness (general guidance for several fish species)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics, scale about 1 m3 fish tank

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 036 A4: accept FST_0004
- Record: Approval Batches 036, 037 and 038, approved as recommended (project chat 2026-12-05 01:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
