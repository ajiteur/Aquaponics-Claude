---
fact_id: "SPP_0006"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "medium"
status: "accepted"
source_id: "eumofa_mh_7_2024"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/species_price_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-09"
tags:
  - truth
  - market_prices
  - accepted
  - topic/costs-economics
  - concept/market-prices
  - market/netherlands
---

# SPP_0006

> EUMOFA Monthly Highlights 7/2024: extra-EU import price of frozen catfish fillets (CN 03046200, mainly pangasius) from Viet Nam 2.85 EUR/kg in week 23/2024; range 2.12-3.95 EUR/kg in weeks 1-23 of 2024 and 1.83-3.95 EUR/kg from week 24/2021 to week 23/2024.

## Context

- location: EU (import from Viet Nam)
- year: 2021-2024
- channel: import
- product form: frozen fillets

## Source

- Source ID: `eumofa_mh_7_2024`
- Section: `unknown`
- Source type: `official_market_observatory`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official EU market observatory, read through the web-fetch tool.)
- Confidence: medium. Reason: Official series; it is the import price a Dutch grower competes with, not a farm-gate price, and it is for fillets, not whole fish. CBI (2020) gives an ex-importer price of about EUR 3.19/kg, which agrees.
- Corroboration: corroborated; `eumofa_mh_7_2024`, `cbi_pangasius_europe`
- Certainty (GRADE): moderate; downgraded for indirectness (import fillet price, not farm-gate whole fish)
- Rank: not recorded
- Qualifiers: species Pangasianodon hypophthalmus

## Approval

- Accepted. Approved by Ajit on 2026-12-09.
- Scope: Approval Batch 058 A12: accept SPP_0006
- Record: Approval Batches 054 (additions), 056, 057, 058 and 061, approved as recommended (project chat 2026-12-09 18:22 Europe/Amsterdam)

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/Netherlands|Netherlands]]
