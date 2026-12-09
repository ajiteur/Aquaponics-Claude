---
fact_id: "SPP_0009"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "low"
status: "provisional"
source_id: "oneindia_bangalore_veg_2026_12_08"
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

# SPP_0009

> OneIndia vegetable price page for Bangalore (8 December 2026): tomato Rs 48/kg (Bangalore tomato Rs 52/kg), capsicum Rs 45/kg, cucumber Rs 32/kg, amaranth leaves Rs 38/kg, green chilli Rs 40-93/kg (two rows). Mint is listed as Rs 10 per kg and Rs 10 per bunch, so the mint unit is unclear.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Bengaluru, Karnataka, India
- year: 2026
- channel: retail (page does not say)
- product form: fresh

## Source

- Source ID: `oneindia_bangalore_veg_2026_12_08`
- Section: `unknown`
- Source type: `news_price_aggregator`

## Reliability

- Source tier: tier_3
- Source gate: conditional (News aggregator; source market and price level (retail or wholesale) not stated; page dates disagree (8 Dec vs 29 Nov 2026).)
- Confidence: low. Reason: One aggregator, one day; seasonal prices swing widely. Mint left out because the unit is unclear. Coriander on the same page (Rs 210/kg) is above the approved Karnataka band, which suggests a retail level.
- Corroboration: single_source; `oneindia_bangalore_veg_2026_12_08`
- Certainty (GRADE): very low; downgraded for indirectness (aggregator, price level unclear), imprecision (one day)
- Rank: not recorded
- Qualifiers: species Solanum lycopersicum; Capsicum annuum; Cucumis sativus; Amaranthus; Mentha

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/India|India]]
