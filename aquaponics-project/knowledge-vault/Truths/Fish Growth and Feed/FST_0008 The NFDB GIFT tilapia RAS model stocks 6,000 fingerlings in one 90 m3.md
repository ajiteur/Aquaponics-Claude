---
fact_id: "FST_0008"
domain: "operations"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "nfdb_ras_recent_trends"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_stage_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - concept/fish-life-stages
  - concept/fish-production-density
  - species/tilapia
  - market/india
---

# FST_0008

> The NFDB GIFT tilapia RAS model stocks 6,000 fingerlings in one 90 m3 tank (6.7 x 6.7 x 2 m), harvests at 500 g after 6 months with 90 percent survival and expects 2.7 t per tank, which is about 67 fish/m3 at stocking and about 30 kg/m3 at harvest (our arithmetic); the same document's cost sheet uses 4,500 fingerlings.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: Indian government RAS scheme model

## Source

- Source ID: `nfdb_ras_recent_trends`
- Section: `unknown`
- Source type: `government_scheme_model`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Official scheme model, but a planning figure with internal inconsistencies (6,000 vs 4,500 fingerlings).)
- Confidence: low. Reason: Planning figure, not a measurement; the 30 kg/m3 harvest density matches the SRAC aerated-tank limit (FST_0002).
- Corroboration: corroborated; `nfdb_ras_recent_trends`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): low; downgraded for inconsistency (6,000 vs 4,500 fingerlings in the same document), indirectness (planning model, not a measured farm)
- Rank: not recorded
- Qualifiers: species tilapia, location India, system type RAS

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
- [[Markets/India|India]]
