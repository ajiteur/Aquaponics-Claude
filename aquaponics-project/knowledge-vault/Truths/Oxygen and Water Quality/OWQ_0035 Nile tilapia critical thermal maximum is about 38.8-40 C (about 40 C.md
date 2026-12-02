---
fact_id: "OWQ_0035"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "blasco_2020_jeb_218602"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/water-temperature-limits
  - species/tilapia
---

# OWQ_0035

> Nile tilapia critical thermal maximum is about 38.8-40 C (about 40 C for fish acclimated at 25-26 C); a 4 C warmer acclimation raised CTmax by only 1.3-1.7 C, and abrupt transfer into 38-40 C killed fry and fingerlings within minutes to hours.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: lab thermal tolerance tests

## Source

- Source ID: `blasco_2020_jeb_218602`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed (Tier 1), with a preprint and a secondary citation.)
- Confidence: low. Reason: Values spread with method, acclimation and life stage (context split); one value read second-hand and one from a preprint; FAO's 42 C upper lethal limit sits above these.
- Corroboration: conflicting; `blasco_2020_jeb_218602`, `lapointe_2018_conphys_coy056`, `chakrabarty_2025_jai_5475569`, `panda_2022_preprint`
- Certainty (GRADE): low; downgraded for inconsistency (sources disagree or use different bases), risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, temperature c acclimation 25-26

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Species/Tilapia|Tilapia]]
