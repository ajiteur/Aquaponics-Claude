---
fact_id: "OWQ_0016"
domain: "water_quality"
topic: "Components and Design"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "shelton_boyd_1983_tafs_112_120"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/pumps-aeration
---

# OWQ_0016

> Pond-water oxygen transfer correction factors measured alpha 0.66-1.07 (mean 0.94) and beta 0.92-1.00 (mean 0.98); the clean-water temperature coefficient theta is 1.024.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: pond water

## Source

- Source ID: `shelton_boyd_1983_tafs_112_120`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed (Tier 1).)
- Confidence: medium. Reason: Alpha and beta from one pond study (abstract level); wastewater alpha is 0.3-0.8 and aquaponics water is unmeasured; theta from one peer-reviewed secondary citation of ASCE.
- Corroboration: single_source; `shelton_boyd_1983_tafs_112_120`, `roy_2024_heliyon_10_e26367`
- Certainty (GRADE): moderate; downgraded for inconsistency (single source, consistency not checkable), indirectness (other species, system, scale or water than coupled tilapia aquaponics)
- Rank: not recorded
- Qualifiers: system type pond

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
