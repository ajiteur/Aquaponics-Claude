---
fact_id: "PRC_0001"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "low"
status: "provisional"
source_id: "business_standard_2022_tilapia_india"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/price_driver_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - market_prices
  - candidate
  - topic/costs-economics
  - topic/fish-growth-feed
  - concept/market-prices
  - species/tilapia
  - market/india
---

# PRC_0001

> A 2022 Business Standard report, citing a CII-WorldFish tilapia study and Aquaconnect research, gives Indian tilapia a cost of production of Rs 40-65 per kg, a farm-gate price of around Rs 60-90 per kg depending on size, and a market price of Rs 80-150 per kg; it states that only 20% of tilapia weigh over 1 kg.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: India (national)
- year: 2022
- channel: farm-gate and market
- product form: whole fish, form not stated

## Source

- Source ID: `business_standard_2022_tilapia_india`
- Section: `unknown`
- Source type: `news_citing_industry_report`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Industry-body study (Tier 2) read through a news report; the underlying report was not read.)
- Confidence: low. Reason: National band, no state, no live or dressed split. Other sources give higher prices in Maharashtra and Kerala (PRC_0002, PRC_0005), so the band looks like a bulk pond-trader price.
- Corroboration: conflicting; `business_standard_2022_tilapia_india`, `nair_2024_ijf_live_fish_kerala`, `bridge_chronicle_2020_gift_pune`
- Certainty (GRADE): low; downgraded for indirectness (news summary of an industry report), imprecision (national band, size not stated)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, location India

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Tilapia|Tilapia]]
- [[Markets/India|India]]
