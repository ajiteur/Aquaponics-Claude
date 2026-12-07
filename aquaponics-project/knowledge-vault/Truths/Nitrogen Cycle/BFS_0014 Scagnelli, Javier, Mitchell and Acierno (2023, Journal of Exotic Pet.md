---
fact_id: "BFS_0014"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "scagnelli_2023_jepm_via_wikipedia"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
---

# BFS_0014

> Scagnelli, Javier, Mitchell and Acierno (2023, Journal of Exotic Pet Medicine 44:22-26), read through Wikipedia: in controlled freshwater aquaria, four quick-start nitrifying products (Seachem Stability, API QuickStart, Imagitarium, Fluval Cycle) 'perform no better than using no products, at least over the first 14 days'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: freshwater aquaria
- phase: start-up

## Source

- Source ID: `scagnelli_2023_jepm_via_wikipedia`
- Section: `unknown`
- Source type: `peer_reviewed_article_via_encyclopedia`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Peer-reviewed paper, but read only through a Wikipedia summary.)
- Confidence: low. Reason: Bischoff et al. (BFS_0012) also found a commercial product slow; Kuhn and Drahos (BFS_0013) found the opposite with the maker as co-author. Product brands differ.
- Corroboration: conflicting; `scagnelli_2023_jepm_via_wikipedia`, `bischoff_2015_gaa_advocate`, `kuhn_drahos_2011_gaa_advocate`
- Certainty (GRADE): low; downgraded for indirectness (read through an encyclopedia)
- Rank: not recorded
- Qualifiers: system type aquarium

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
