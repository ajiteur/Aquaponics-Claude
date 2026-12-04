---
fact_id: "PRC_0007"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_report"
confidence: "low"
status: "provisional"
source_id: "dtnext_2025_purattasi_kasimedu"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/price_driver_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - market_prices
  - candidate
  - topic/costs-economics
  - concept/market-prices
  - market/india
---

# PRC_0007

> Fish demand and prices in Indian markets fall in religious months when many households avoid meat: in Chennai, fish prices fell 20-30% at the start of Purattasi (September 2025), and in Paradip, Odisha, about half of the fish stalls closed during Shravan (August 2025).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Tamil Nadu and Odisha, India
- year: 2025
- channel: wholesale and retail fish markets
- product form: mostly marine fish

## Source

- Source ID: `dtnext_2025_purattasi_kasimedu`
- Section: `unknown`
- Source type: `news`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Local news (Tier 3), two independent reports in two states.)
- Confidence: low. Reason: Direction is consistent across two states; the size is one market on one day and mostly marine fish, not tilapia.
- Corroboration: corroborated; `dtnext_2025_purattasi_kasimedu`, `orissapost_2025_shravan`
- Certainty (GRADE): low; downgraded for indirectness (marine fish, not tilapia), imprecision (single-day observation)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/India|India]]
