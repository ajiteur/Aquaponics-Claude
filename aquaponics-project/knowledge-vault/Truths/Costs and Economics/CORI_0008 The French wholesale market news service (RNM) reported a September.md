---
fact_id: "CORI_0008"
domain: "economics"
topic: "Costs and Economics"
type: "observation"
confidence: "medium"
status: "provisional"
source_id: "rnm_rungis_2025_09_grossistes"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/coriander_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - economics
  - candidate
  - topic/costs-economics
  - concept/market-prices
  - species/coriander
  - market/netherlands
---

# CORI_0008

> The French wholesale market news service (RNM) reported a September 2025 average wholesaler price at Rungis, excl. VAT, of EUR 4.86 per 10 bunches of coriander (French and imported alike, +0.67 on the month); the bunch weight is not stated.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: wholesale market, wholesaler selling price
- location: Rungis, Paris, September 2025

## Source

- Source ID: `rnm_rungis_2025_09_grossistes`
- Section: `unknown`
- Source type: `official_market_price_series`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official market news series, read verbatim.)
- Confidence: medium. Reason: Official and recent, but per bunch with no weight, and a French wholesaler price used as the nearest series for the Netherlands (as for lettuce, Batch 034 B5).
- Corroboration: single_source; `rnm_rungis_2025_09_grossistes`
- Certainty (GRADE): low; downgraded for indirectness (French market for NL; per bunch, weight not stated)
- Rank: not recorded
- Qualifiers: species coriander, location Rungis (France)

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Coriander|Coriander]]
- [[Markets/Netherlands|Netherlands]]
