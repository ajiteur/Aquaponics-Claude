---
fact_id: "PHB_0013"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "moffatt_2022_fphys_13_966447"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/ph_buffer_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - topic/oxygen-water-quality
  - concept/fish-feeding-ration
  - concept/oxygen-demand
  - species/tilapia
---

# PHB_0013

> After a single 2% body-mass meal at 26 C, juvenile Nile tilapia (19.5 g) raised oxygen uptake from a standard metabolic rate of 129.2 to a peak of 248.2 umol O2/min/kg (about 1.9 times) at 12.1 h after feeding, and the specific dynamic action lasted 63.8 h.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- system: lab respirometry, 26 C, 12 h light:12 h dark
- note: control (sham) meals of a drug study, n = 8; the 1.9 ratio is our arithmetic from Table 2

## Source

- Source ID: `moffatt_2022_fphys_13_966447`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed physiology journal (Moffatt, Rossi, Park, Svendsen & Wilson 2022, Frontiers in Physiology 13:966447, doi:10.3389/fphys.2022.966447).)
- Confidence: medium. Reason: Measured respirometry, but one meal after fasting in small fish. Fish fed every day have overlapping meals, so the daily swing in a loop is smaller than this peak.
- Corroboration: single_source; `moffatt_2022_fphys_13_966447`
- Certainty (GRADE): moderate; downgraded for inconsistency (single source, consistency not checkable)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Oxygen Demand and Saturation|Oxygen Demand and Saturation]]
- [[Species/Tilapia|Tilapia]]
