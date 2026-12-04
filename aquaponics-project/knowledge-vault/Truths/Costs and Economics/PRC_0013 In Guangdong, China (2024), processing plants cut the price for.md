---
fact_id: "PRC_0013"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_report"
confidence: "low"
status: "provisional"
source_id: "aquaasiapac_2025_tilapia_china"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/price_driver_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - market_prices
  - candidate
  - topic/costs-economics
  - topic/fish-growth-feed
  - concept/market-prices
  - species/tilapia
---

# PRC_0013

> In Guangdong, China (2024), processing plants cut the price for 0.5-0.6 kg tilapia from CNY 8.6 to 7.2 per kg after factory orders fell, while wet markets paid CNY 10.6 per kg only for fish over 0.7 kg; buyers required 0.75 kg fish with at least 30% over 1 kg, so farmers held fish longer and FCR rose from about 1.1 to 1.3-1.4.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Guangdong, China
- year: 2024
- channel: processing plant vs wet market
- product form: whole live fish by size grade

## Source

- Source ID: `aquaasiapac_2025_tilapia_china`
- Section: `unknown`
- Source type: `trade_magazine`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Trade magazine (Tier 2), field reporting with prices.)
- Confidence: low. Reason: One report; shows size grade and channel as price drivers, which agrees with the Business Standard note that farm-gate price depends on size (PRC_0001).
- Corroboration: corroborated; `aquaasiapac_2025_tilapia_china`, `business_standard_2022_tilapia_india`
- Certainty (GRADE): low; downgraded for indirectness (China)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Tilapia|Tilapia]]
