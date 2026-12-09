---
fact_id: "SPP_0004"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "low"
status: "provisional"
source_id: "tridge_fresh_rohu_india"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/species_price_facts.json"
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

# SPP_0004

> Tridge price page for fresh rohu in India: latest wholesale INR 181/kg (fair average quality, 27 October 2025); the same date also lists INR 230/kg and INR 300/kg. 2025 range USD 2.09-3.27/kg.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: India
- year: 2025
- channel: wholesale
- product form: fresh whole fish

## Source

- Source ID: `tridge_fresh_rohu_india`
- Section: `unknown`
- Source type: `commercial_price_aggregator`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Commercial aggregator; market and method not stated.)
- Confidence: low. Reason: One commercial aggregator. NFDB weekly price reports (Tier 1) were blocked from this environment.
- Corroboration: single_source; `tridge_fresh_rohu_india`
- Certainty (GRADE): low; downgraded for indirectness (aggregator, market not stated)
- Rank: not recorded
- Qualifiers: species Labeo rohita

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/India|India]]
