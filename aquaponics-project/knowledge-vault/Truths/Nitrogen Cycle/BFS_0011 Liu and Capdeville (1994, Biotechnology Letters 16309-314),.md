---
fact_id: "BFS_0011"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "threshold"
confidence: "medium"
status: "accepted"
source_id: "liu_capdeville_1994_biotechlett"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - water_quality
  - accepted
  - topic/nitrogen-cycle
  - concept/nitrification
  - concept/ammonia-toxicity
---

# BFS_0011

> Liu and Capdeville (1994, Biotechnology Letters 16:309-314), nitrifying biofilm reactor: above a free ammonia level of 0.1 mg N/L 'the oxidative activity of Nitrobacter was significantly inhibited', so nitrite built up for a time; when free ammonia fell back below 0.1 mg N/L the population recovered quickly and nitrite was fully oxidised.

## Context

- system: nitrifying biofilm reactor
- phase: inhibition

## Source

- Source ID: `liu_capdeville_1994_biotechlett`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed; read from the abstract only.)
- Confidence: medium. Reason: Inside the 0.1-1.0 mg/L free-ammonia range that Anthonisen et al. (1976) give for Nitrobacter inhibition (cited by Van Hulle et al. 2007, BFS_0007; Anthonisen not read here). The size of the slow-down is not given, so the model only flags it.
- Corroboration: corroborated; `liu_capdeville_1994_biotechlett`, `van_hulle_2007_jctb`
- Certainty (GRADE): moderate; downgraded for imprecision (abstract only)
- Rank: not recorded
- Qualifiers: system type laboratory biofilm reactor

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 051 A11: accept BFS_0011
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
