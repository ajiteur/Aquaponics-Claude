---
fact_id: "FISH_0012"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "konnert_2022_animal"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-02"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/feed-conversion
  - species/tilapia
---

# FISH_0012

> Feed conversion of Nile tilapia improves as intake rises from restricted rations: in Konnert 2022 (63 g start, 27.6 C) FCR fell linearly with digestible protein intake, and in Schrama 2012 the 80 percent of satiation ration converted better than the 30 percent ration (FGR 0.83 vs 0.99 and 0.91 vs 1.16).

## Context

- species: Nile tilapia
- system: lab tanks on recirculation, restricted feeding

## Source

- Source ID: `konnert_2022_animal`
- Section: `Table 4`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed balance trials.)
- Confidence: medium. Reason: Two independent Tier 2 trials agree on direction; Subramanian 2025 aquaponics (low confidence) also shows FCR 2.25 to 1.67 from low to high ration. Chowdhury 2011 (MSc thesis, summary only) shows FCR worsening near and above full ration, so the effect holds below appetite only.
- Corroboration: corroborated; `konnert_2022_animal`, `schrama_2012_bjn`, `subramanian_2025_front_sustain_food_syst`
- Certainty (GRADE): moderate; downgraded for imprecision (few data points or wide range)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: truth FISH_0012 (C1: Tier 2, medium, corroborated; holds below full appetite only)
- Record: Approval Batch 010 C1, approved as recommended (project chat 03:25 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Species/Tilapia|Tilapia]]
