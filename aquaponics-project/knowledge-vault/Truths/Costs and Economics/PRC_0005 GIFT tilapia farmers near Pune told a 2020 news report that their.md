---
fact_id: "PRC_0005"
domain: "market_prices"
topic: "Costs and Economics"
type: "anecdote"
confidence: "low"
status: "provisional"
source_id: "bridge_chronicle_2020_gift_pune"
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
  - market/india
---

# PRC_0005

> GIFT tilapia farmers near Pune told a 2020 news report that their fish (average 500 g) fetch Rs 150 per kg wholesale and up to Rs 250 per kg sold retail.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Pune district, Maharashtra, India
- year: 2020
- channel: wholesale vs farmer retail
- product form: whole, 500 g

## Source

- Source ID: `bridge_chronicle_2020_gift_pune`
- Section: `unknown`
- Source type: `news`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Farmer quotes in a news report (Tier 3).)
- Confidence: low. Reason: One farmer's figures; the same article's per-acre revenue implies about Rs 100/kg. Retail is about 1.7 times wholesale, which agrees with the channel gap in other sources.
- Corroboration: corroborated; `bridge_chronicle_2020_gift_pune`, `nair_2024_ijf_live_fish_kerala`
- Certainty (GRADE): low; downgraded for risk_of_bias (farmer self-report), imprecision (2020 prices)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus (GIFT), location Maharashtra, India

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Tilapia|Tilapia]]
- [[Markets/India|India]]
