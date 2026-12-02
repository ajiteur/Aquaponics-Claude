---
fact_id: "OWQ_0004"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "goto_1996_acta_hort_440"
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
  - topic/plants-light
  - concept/dissolved-oxygen-needs
  - species/lettuce
---

# OWQ_0004

> Lettuce in floating rafts at 24 C showed no growth difference across root-zone dissolved oxygen from 2.1 to 16.8 mg/L, so its critical DO is below 2.1 mg/L; lettuce root respiration stopped near 78 umol/L (about 2.5 mg/L) at 23 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: DWC raft, lab

## Source

- Source ID: `goto_1996_acta_hort_440`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed horticulture studies (Tier 1).)
- Confidence: medium. Reason: Two peer-reviewed lab studies agree that lettuce tolerates low DO; later cultivar studies (Ouyang 2020, Kurashina 2019, secondary citations) report gains from enrichment and Cornell practice targets 7-8 ppm: context split by cultivar and temperature.
- Corroboration: conflicting; `goto_1996_acta_hort_440`, `chun_takakura_1994_ecb_32_125`, `mattson_2016_gpn_cornell_leafy_greens`
- Certainty (GRADE): moderate; downgraded for inconsistency (sources disagree or use different bases)
- Rank: not recorded
- Qualifiers: temperature c 23-24, species Lactuca sativa, system type dwc_raft

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Species/Lettuce|Lettuce]]
