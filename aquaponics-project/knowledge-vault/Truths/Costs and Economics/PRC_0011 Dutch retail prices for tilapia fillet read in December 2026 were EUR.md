---
fact_id: "PRC_0011"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_listing"
confidence: "medium"
status: "provisional"
source_id: "nl_retail_tilapia_fillet_2026"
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
  - market/netherlands
---

# PRC_0011

> Dutch retail prices for tilapia fillet read in December 2026 were EUR 19.19 per kg (Jumbo, thawed, ASC, farmed in Indonesia, listed as no longer sold), EUR 21.90 per kg (Bal Vismeesters, chilled, farmed in China) and EUR 25.00 per kg incl. VAT (Vishandel Wennekes, fresh portions, 'Tilapia uit Twente').

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Netherlands
- year: 2025-2026
- channel: retail
- product form: fillet, fresh or thawed

## Source

- Source ID: `nl_retail_tilapia_fillet_2026`
- Section: `unknown`
- Source type: `retail_listing`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Retail listings (Tier 3), undated except one page change date.)
- Confidence: medium. Reason: Three sellers within 1.3x. Fillet is only part of the fish, so a whole-fish farm-gate price cannot be read from these without a sourced fillet yield.
- Corroboration: corroborated; `nl_retail_tilapia_fillet_2026`, `cbi_2018_tilapia_europe`
- Certainty (GRADE): low; downgraded for indirectness (retail fillet, not grower whole fish)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, location Netherlands

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Tilapia|Tilapia]]
- [[Markets/Netherlands|Netherlands]]
