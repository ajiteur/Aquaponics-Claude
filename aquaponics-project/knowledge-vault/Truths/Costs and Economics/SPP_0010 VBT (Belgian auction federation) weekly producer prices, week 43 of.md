---
fact_id: "SPP_0010"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "low"
status: "provisional"
source_id: "vbt_prijsinfo_2025_w43"
source_tier: "tier_2"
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
  - market/netherlands
---

# SPP_0010

> VBT (Belgian auction federation) weekly producer prices, week 43 of 2025 (20-26 October): cucumber EUR 0.574 per piece (week 42: 0.579), sweet pepper EUR 0.663/kg (0.839), tomato rows EUR 0.906/kg (1.219) and EUR 1.397/kg (1.306), loose and truss not clearly assigned; basil EUR 1.095 per unit.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Belgium (proxy for North-West European greenhouse market)
- year: 2025
- channel: auction producer price
- product form: fresh, per piece or kg

## Source

- Source ID: `vbt_prijsinfo_2025_w43`
- Section: `unknown`
- Source type: `official_statistics_publication`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Auction federation data published by the Flemish government; Belgian, not Dutch; one week; VAT basis not stated (producer prices are normally ex VAT).)
- Confidence: low. Reason: One week of a seasonal crop, Belgian auction. Tomato rows are misaligned in the read. Dutch auction prices were not found.
- Corroboration: single_source; `vbt_prijsinfo_2025_w43`
- Certainty (GRADE): very low; downgraded for indirectness (Belgium, one week), imprecision (tomato row alignment unclear)
- Rank: not recorded
- Qualifiers: species Cucumis sativus; Capsicum annuum; Solanum lycopersicum

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/Netherlands|Netherlands]]
