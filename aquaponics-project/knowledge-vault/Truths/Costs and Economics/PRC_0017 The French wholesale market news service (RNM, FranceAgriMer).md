---
fact_id: "PRC_0017"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "medium"
status: "accepted"
source_id: "rnm_rungis_2025_09_grossistes"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/price_driver_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - market_prices
  - accepted
  - topic/costs-economics
  - concept/market-prices
  - species/basil
  - species/lettuce
  - market/netherlands
---

# PRC_0017

> The French wholesale market news service (RNM, FranceAgriMer) reported September 2025 average wholesaler prices at Rungis, excl. VAT, of EUR 5.00 per 10 bunches of French basil, EUR 9.38 per carton of 12 heads of French category I lettuce (butterhead, batavia, oak leaf), and EUR 9.11 per carton of 10 Dutch iceberg lettuces (EUR 7.83 for Spanish).

## Context

- location: Rungis, France
- year: 2025 (September average)
- channel: wholesaler selling price
- product form: basil bunch, lettuce head

## Source

- Source ID: `rnm_rungis_2025_09_grossistes`
- Section: `unknown`
- Source type: `official_market_price_series`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official market news series (Tier 1); rows read verbatim.)
- Confidence: medium. Reason: One month, one market. Bunch weight is not stated, so a basil price per kg cannot be derived. Lettuce at EUR 0.78-0.91 per head is above the Flemish producer auction range EUR 0.19-0.72 (UE_0008), as expected for a wholesaler price.
- Corroboration: corroborated; `rnm_rungis_2025_09_grossistes`, `vbt_landbouwcijfers_vlaanderen_weekly_prices`
- Certainty (GRADE): moderate; downgraded for indirectness (French wholesale market, not Dutch grower price)
- Rank: not recorded
- Qualifiers: location France

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 034 A17: accept PRC_0017
- Record: Approval Batches 032 and 034, approved as recommended (project chat 2026-12-04 17:35 Europe/Amsterdam)

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Basil|Basil]]
- [[Species/Lettuce|Lettuce]]
- [[Markets/Netherlands|Netherlands]]
