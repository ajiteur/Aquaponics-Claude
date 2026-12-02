---
fact_id: "CUT_0004"
domain: "engineering"
topic: "Components and Design"
type: "design_rule"
confidence: "low"
status: "provisional"
source_id: "pfeiffer_malone_2008_airlift"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/cost_lever_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - engineering
  - candidate
  - topic/components-design
  - topic/energy-climate
  - concept/pumps-aeration
---

# CUT_0004

> Airlift pumps are more energy-efficient than centrifugal pumps in low-head recirculating systems and aerate as they lift; USDA-ARS and LSU guidance keeps the static lift back into the tank at no more than 30.5 cm with a submergence-to-lift ratio above 80%.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system type: low-head recirculating aquaculture
- scale: 3 m tank, 227 L/min test unit

## Source

- Source ID: `pfeiffer_malone_2008_airlift`
- Section: `article text`
- Source type: `trade_magazine_by_researchers`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Global Aquaculture Advocate article by USDA-ARS and LSU researchers; no kWh per m3 figure given.)
- Confidence: low. Reason: No energy number to run; a 2019 Aquacultural Engineering paper (Shallouf et al.) also claims 'substantial' energy savings without a figure in the abstract.
- Corroboration: corroborated; `pfeiffer_malone_2008_airlift`, `shallouf_2019_engineered_airlift`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Forum claims of 1,200 L/h on 5 W are disputed in the same thread (permies LEAP 2012).

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
