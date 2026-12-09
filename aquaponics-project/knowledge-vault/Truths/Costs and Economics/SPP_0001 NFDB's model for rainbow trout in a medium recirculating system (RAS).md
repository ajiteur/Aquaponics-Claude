---
fact_id: "SPP_0001"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "medium"
status: "provisional"
source_id: "nfdb_trout_ras_brochure"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/species_price_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - market_prices
  - candidate
  - topic/costs-economics
  - topic/fish-growth-feed
  - concept/market-prices
  - concept/fish-production-density
  - market/india
---

# SPP_0001

> NFDB's model for rainbow trout in a medium recirculating system (RAS): seed Rs 10 per piece at 10 g, 100 fish per m3, harvest at 250 g after 8-10 months, FCR 1:1.5, survival 80 %, feed Rs 110/kg, sale price Rs 500/kg. Optimum water temperature 5-18 °C, tolerance 0-27 °C. The model's own net result for one crop is -Rs 0.88 lakh (medium) and +Rs 0.31 lakh (large).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: India (national planning model)
- year: not stated
- channel: planning sale price
- product form: whole fish, 250 g

## Source

- Source ID: `nfdb_trout_ras_brochure`
- Section: `unknown`
- Source type: `official_planning_brochure`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Official scheme model; planning figures, not measured prices. Undated.)
- Confidence: medium. Reason: One official planning source. The sale price is a planning figure; no market series was read.
- Corroboration: single_source; `nfdb_trout_ras_brochure`
- Certainty (GRADE): low; downgraded for indirectness (planning model, undated)
- Rank: not recorded
- Qualifiers: species Oncorhynchus mykiss

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Market Prices|Market Prices]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Markets/India|India]]
