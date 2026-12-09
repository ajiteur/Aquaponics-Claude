---
fact_id: "HSOP_0004"
domain: "operations"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/harvest_stocking_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - concept/fish-life-stages
  - concept/farm-routines-records
---

# HSOP_0004

> FAO TP 589 (FarmHub mirror) on stocking new fish: 'The pH of the culture water and transport water should ideally be tested.' 'If the pH values are more than 0.5 different, then the fish will need at least 24 hours to adjust', in a small aerated tank of their original water with water from the new tank added slowly over a day. Float the sealed bags in the culture water: 'This should be done for at least 15 minutes.' Then 'small amounts of water should be added from the culture water to the transport water with the fish', again over 'at least 15 minutes'. No temperature limit in degrees is given.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics
- phase: stocking

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `un_agency_technical_paper`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO TP 589 is Tier 1, read on a mirror that states it is reproduced with permission; short quotes checked.)
- Confidence: medium. Reason: The Jamaica Fisheries Division tilapia brochure gives the same steps (float the closed bags, mix the water gradually, release) and 15-20 minutes for every 10 degrees of difference (unit cut off in the read). SRAC 393 tempers catfish fry about 30 minutes in the bag; times differ by species and size.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `jamaica_moa_healthy_tilapia`, `srac_393_jensen_1990`
- Certainty (GRADE): moderate; downgraded for indirectness (read through a mirror)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics, life stage fingerling

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
