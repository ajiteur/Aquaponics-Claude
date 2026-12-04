---
fact_id: "PRC_0012"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_report"
confidence: "low"
status: "provisional"
source_id: "vnseafoodinsider_2025_tilapia"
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
  - species/tilapia
---

# PRC_0012

> A Vietnamese seafood trade site reports that tilapia farm-gate prices in Tra Vinh Province rose from 15,000 to 36,000 VND per kg (about USD 0.60 to 1.45) in 2025, driven mainly by new export demand from the US market.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Vietnam
- year: 2025
- channel: farm-gate

## Source

- Source ID: `vnseafoodinsider_2025_tilapia`
- Section: `unknown`
- Source type: `trade_website`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Seller-side trade website (Tier 3).)
- Confidence: low. Reason: One source with a selling interest; kept only as an example of export demand moving farm-gate prices.
- Corroboration: single_source; `vnseafoodinsider_2025_tilapia`
- Certainty (GRADE): very low; downgraded for risk_of_bias (seller-side source), indirectness (Vietnam)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Tilapia|Tilapia]]
