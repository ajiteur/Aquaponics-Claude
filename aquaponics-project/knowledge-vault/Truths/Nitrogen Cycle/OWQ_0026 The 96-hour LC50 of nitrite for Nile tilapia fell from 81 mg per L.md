---
fact_id: "OWQ_0026"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "atwood_2001_naja_63_49"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - topic/oxygen-water-quality
  - concept/nitrite-nitrate-limits
  - species/tilapia
---

# OWQ_0026

> The 96-hour LC50 of nitrite for Nile tilapia fell from 81 mg/L NO2-N (95 percent CI 35-127) in 4.4 g fish to 8 mg/L NO2-N (4-11) in 90.7 g fish; calcium or sodium chloride protected both sizes.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: lab toxicity test

## Source

- Source ID: `atwood_2001_naja_63_49`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed (Tier 1).)
- Confidence: medium. Reason: Azevedo et al. 2004 cites the 8 mg/L value (0.57 mM); read from abstracts, temperature and chloride not stated. Acute lethality, not a safe level or fish safety.
- Corroboration: corroborated; `atwood_2001_naja_63_49`, `azevedo_2004_alr_17`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, life stage 4.4 g and 90.7 g

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Species/Tilapia|Tilapia]]
