---
fact_id: "HSOP_0001"
domain: "operations"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "high"
status: "provisional"
source_id: "srac_454_rakocy_masser_losordo_aquaponics"
source_tier: "tier_1"
source_gate: "trusted"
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
  - species/tilapia
---

# HSOP_0001

> SRAC 454 names three ways to stock fish tanks. 'Sequential rearing involves the culture of several age groups (multiple cohorts) of fish in the same rearing tank.' 'When one age group reaches marketable size, it is selectively harvested with nets and a grading system' and 'an equal number of fingerlings are immediately restocked in the same tank.' Its problems: 'the periodic harvests stress the remaining fish and could trigger disease outbreaks', 'stunted fish avoid capture and accumulate in the system, wasting space and feed', and 'it is difficult to maintain accurate stock records over time.' Stock splitting halves a dense population when the tank reaches its critical standing crop; with multiple rearing units the whole population moves to larger tanks. Same-size tanks that are never moved: 'This system does not use space efficiently in the early stages of growth, but the fish are never disturbed'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: recirculating tank culture and aquaponics

## Source

- Source ID: `srac_454_rakocy_masser_losordo_aquaponics`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Regional extension fact sheet by the UVI system's authors; quoted from the PDF text.)
- Confidence: high. Reason: FAO TP 589 describes the same multi-cohort tank as 'staggered stocking' (HSOP_0003). The space trade-off matches the model: one age group per tank reaches the density limit only at harvest.
- Corroboration: corroborated; `srac_454_rakocy_masser_losordo_aquaponics`, `fao_tp589_somerville_2014`
- Certainty (GRADE): high
- Rank: not recorded
- Qualifiers: species tilapia, system type recirculating tank culture

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
- [[Species/Tilapia|Tilapia]]
