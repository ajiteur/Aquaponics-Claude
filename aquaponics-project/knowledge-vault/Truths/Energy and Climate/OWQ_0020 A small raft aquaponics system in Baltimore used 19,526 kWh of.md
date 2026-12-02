---
fact_id: "OWQ_0020"
domain: "water_quality"
topic: "Energy and Climate"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "love_uhl_genello_2015_aquac_eng"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/energy-climate
  - topic/published-systems
  - concept/energy-use
  - concept/validation-datasets
  - species/tilapia
---

# OWQ_0020

> A small raft aquaponics system in Baltimore used 19,526 kWh of electricity a year, 56 kWh per kg of crops and 159 kWh per kg of tilapia gain, with in-tank water heaters the largest use; aeration was not reported separately.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small raft aquaponics, Maryland, USA

## Source

- Source ID: `love_uhl_genello_2015_aquac_eng`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed measurement (Tier 1).)
- Confidence: medium. Reason: One measured system (temperate US, small scale); RAS literature spans 3-81 kWh per kg fish (Zoli & Bacenetti 2025), so per-kg energy varies widely.
- Corroboration: single_source; `love_uhl_genello_2015_aquac_eng`
- Certainty (GRADE): moderate; downgraded for inconsistency (single source, consistency not checkable), indirectness (other species, system, scale or water than coupled tilapia aquaponics)
- Rank: not recorded
- Qualifiers: system type dwc_raft, location Baltimore, USA

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Truths/Published Systems/Published Systems|Published Systems]]
- [[Concepts/Energy Use|Energy Use]]
- [[Concepts/Validation Datasets|Validation Datasets]]
- [[Species/Tilapia|Tilapia]]
