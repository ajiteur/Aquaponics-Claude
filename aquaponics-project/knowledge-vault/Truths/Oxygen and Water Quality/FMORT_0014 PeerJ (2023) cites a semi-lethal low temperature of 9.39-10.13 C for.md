---
fact_id: "FMORT_0014"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "range"
confidence: "low"
status: "provisional"
source_id: "yang_2023_peerj_11_e15599"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/oxygen-water-quality
  - concept/water-temperature-limits
  - concept/fish-survival
  - species/tilapia
---

# FMORT_0014

> PeerJ (2023) cites a semi-lethal low temperature of 9.39-10.13 C for Nile tilapia and 7.82-8.44 C for blue tilapia (Oreochromis aureus), and says tilapia are damaged below 15 C.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: review citation in a laboratory cold-stress study

## Source

- Source ID: `yang_2023_peerj_11_e15599`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Secondary citation of earlier studies; fish size and acclimation not given.)
- Confidence: low. Reason: Agrees with the 10-12 C lethal range in OWQ_0034 (FAO, SRAC 282, a cold-tolerance trial).
- Corroboration: corroborated; `yang_2023_peerj_11_e15599`, `fao_nile_tilapia_fact_sheet_rakocy`, `srac_282`
- Certainty (GRADE): low; downgraded for indirectness (secondary citation)
- Rank: not recorded
- Qualifiers: species tilapia

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
