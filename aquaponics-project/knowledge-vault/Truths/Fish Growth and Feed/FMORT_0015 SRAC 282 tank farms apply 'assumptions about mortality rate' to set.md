---
fact_id: "FMORT_0015"
domain: "operations"
topic: "Fish Growth and Feed"
type: "requirement"
confidence: "medium"
status: "provisional"
source_id: "srac_282_tank_culture_tilapia_2009"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - concept/fish-survival
  - concept/farm-routines-records
  - species/tilapia
---

# FMORT_0015

> SRAC 282: tank farms apply 'assumptions about mortality rate' to set the stocking number; live tilapia 'can be transported by truck for 18 hours or more with little mortality' with good preparation; handling the fish fewer times between tank and live-haul tank 'will significantly improve their survival'; and DO should be kept at 4.0 mg/L or more while the tank is drained and the fish crowded.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: tank culture, harvest and live transport

## Source

- Source ID: `srac_282_tank_culture_tilapia_2009`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Extension fact sheet, quoted.)
- Confidence: medium. Reason: Qualitative: it gives no loss rate after stocking or handling, which stays a gap.
- Corroboration: single_source; `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate; downgraded for imprecision (no numbers for handling losses)
- Rank: not recorded
- Qualifiers: species tilapia

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
- [[Species/Tilapia|Tilapia]]
