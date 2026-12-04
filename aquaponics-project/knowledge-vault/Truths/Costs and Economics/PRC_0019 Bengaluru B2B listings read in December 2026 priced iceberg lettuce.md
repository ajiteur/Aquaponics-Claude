---
fact_id: "PRC_0019"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_listing"
confidence: "medium"
status: "provisional"
source_id: "indiamart_hyperpure_lettuce_bengaluru_2026"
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
  - species/lettuce
  - market/india
---

# PRC_0019

> Bengaluru B2B listings read in December 2026 priced iceberg lettuce at Rs 25-81 per kg (19 sellers, median Rs 65, page updated September 2026) and lettuce of all types at Rs 25-180 per kg (22 sellers, median about Rs 80, October 2026), with hydroponic and aquaponic sellers at Rs 80-180; a HoReCa delivery platform (Hyperpure) listed lettuce at Rs 95-234 per kg (16 items, median Rs 168).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Bengaluru, Karnataka, India
- year: 2026
- channel: B2B directory vs HoReCa platform
- product form: whole heads

## Source

- Source ID: `indiamart_hyperpure_lettuce_bengaluru_2026`
- Section: `unknown`
- Source type: `b2b_listing`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Asking prices on B2B directories (Tier 3).)
- Confidence: medium. Reason: Many sellers with a stable median; prices are asking prices, GST not shown, and the market level (farm-gate or wholesale) is not stated. The HoReCa platform price is about 2.5 times the B2B median, which shows the channel gap.
- Corroboration: corroborated; `indiamart_hyperpure_lettuce_bengaluru_2026`
- Certainty (GRADE): low; downgraded for risk_of_bias (asking prices), indirectness (market level not stated)
- Rank: not recorded
- Qualifiers: location Bengaluru, India

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Lettuce|Lettuce]]
- [[Markets/India|India]]
