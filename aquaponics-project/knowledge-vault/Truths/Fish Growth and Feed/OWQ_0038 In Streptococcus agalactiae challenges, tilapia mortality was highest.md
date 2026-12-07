---
fact_id: "OWQ_0038"
domain: "water_quality"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "rodkhum_2011_thai_j_vet_med_41"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/fish-growth-feed
  - topic/oxygen-water-quality
  - concept/water-temperature-limits
  - concept/fish-diseases
  - species/tilapia
---

# OWQ_0038

> In Streptococcus agalactiae challenges, tilapia mortality was highest at 33 C, then 30 C, with most fish at 25 C surviving; another challenge found the highest mortality at both 24 and 32 C, and cold-water diseases (columnaris, lymphocystis, haemorrhagic septicaemia) occur mostly below 20 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: lab bacterial challenge

## Source

- Source ID: `rodkhum_2011_thai_j_vet_med_41`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed (Tier 1), abstracts only.)
- Confidence: low. Reason: Two challenge studies read as abstracts disagree at the cool end; disease risk exists in both warm and cool water. Not a fish-safety claim.
- Corroboration: conflicting; `rodkhum_2011_thai_j_vet_med_41`, `marcusso_2015_bjvras_52_57`, `srac_283`
- Certainty (GRADE): low; downgraded for inconsistency (sources disagree or use different bases), risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Concepts/Fish Diseases and Parasites|Fish Diseases and Parasites]]
- [[Species/Tilapia|Tilapia]]
