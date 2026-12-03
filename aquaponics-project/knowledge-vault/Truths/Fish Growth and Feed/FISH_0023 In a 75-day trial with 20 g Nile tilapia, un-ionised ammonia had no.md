---
fact_id: "FISH_0023"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "el_shafai_2004_aquaculture"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - topic/nitrogen-cycle
  - concept/ammonia-toxicity
  - concept/feed-conversion
  - species/tilapia
---

# FISH_0023

> In a 75-day trial with 20 g Nile tilapia, un-ionised ammonia had no significant effect on growth up to 0.068 mg [[Reference/Explainers/Unionized Ammonia NH3|NH3]]-N/L (no-observed-effect level) and lowered it from 0.144 mg/L (lowest-effect level); feed conversion worsened 1.6, 2.7 and 4.3-fold at 0.144, 0.262 and 0.434 mg/L, and the authors advise keeping un-ionised ammonia below 0.1 mg N/L.

## Context

- species: Nile tilapia
- system: aquaria, duckweed-fed, continuous exposure

## Source

- Source ID: `el_shafai_2004_aquaculture`
- Section: `abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Aquaculture, controlled dose-response trial.)
- Confidence: medium. Reason: Abstract only (full text paywalled); duckweed diet, not pellets. Level corroborated by El-Sherif and El-Feky 2008 via Kubitza 2026.
- Corroboration: corroborated; `el_shafai_2004_aquaculture`, `el_sherif_el_feky_2008_via_kubitza_2026`, `kubitza_2026_gsa`
- Certainty (GRADE): moderate; downgraded for indirectness (duckweed diet; abstract only)
- Rank: not recorded
- Qualifiers: species Nile tilapia, life stage juvenile, temperature c not recorded

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 021 B1: accepted as a truth
- Record: Approval Batch 021, approved as recommended (project chat 2026-12-03 04:34 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Species/Tilapia|Tilapia]]
