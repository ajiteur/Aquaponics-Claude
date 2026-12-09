---
fact_id: "SPP_0002"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "medium"
status: "provisional"
source_id: "eumofa_rainbow_trout_profile"
source_tier: "tier_1"
source_gate: "trusted"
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

# SPP_0002

> EUMOFA rainbow trout profile, ex-farm prices (EUR/kg): France 4.00 (2021), 4.29 (2022), 5.04 (2023); Italy 3.34, 3.28, 5.90; Denmark 3.38, 4.06, 4.24. Wholesale fresh whole gutted, France (Rungis): 7.92 (2024), 7.74 (2025 Jan-Oct). The page gives no Dutch price.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: France, Italy, Denmark (EU)
- year: 2021-2025
- channel: ex-farm and wholesale
- product form: whole fish

## Source

- Source ID: `eumofa_rainbow_trout_profile`
- Section: `unknown`
- Source type: `official_market_observatory`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official EU market observatory, read through the web-fetch tool.)
- Confidence: medium. Reason: Official series from three countries. Used for the Netherlands only as an EU proxy: no Dutch ex-farm price was found.
- Corroboration: single_source; `eumofa_rainbow_trout_profile`
- Certainty (GRADE): moderate; downgraded for indirectness (EU countries other than the Netherlands)
- Rank: not recorded
- Qualifiers: species Oncorhynchus mykiss

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/Netherlands|Netherlands]]
