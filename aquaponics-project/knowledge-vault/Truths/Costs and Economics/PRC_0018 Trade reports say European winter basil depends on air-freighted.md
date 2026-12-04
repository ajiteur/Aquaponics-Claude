---
fact_id: "PRC_0018"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_report"
confidence: "low"
status: "provisional"
source_id: "freshplaza_basil_supply_2023_2026"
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
  - species/basil
  - market/netherlands
---

# PRC_0018

> Trade reports say European winter basil depends on air-freighted imports from East Africa (Kenya supplied about 80% of European basil in 2023), so airfreight, fuel, handling and storage costs drive winter prices; in March 2026 a regional war cut Kenya-Europe cargo capacity by nearly 50% and rain cut Kenyan basil supply by over 30%, leaving supply well under half of normal.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Europe (incl. Netherlands)
- year: 2023-2026
- season: winter (about October-April)

## Source

- Source ID: `freshplaza_basil_supply_2023_2026`
- Section: `unknown`
- Source type: `trade_news`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Trade news quoting importers (Tier 3), three articles over three years.)
- Confidence: low. Reason: Consistent across three articles and with CBI on the summer peak of local supply (UE_0007); no prices given.
- Corroboration: corroborated; `freshplaza_basil_supply_2023_2026`, `cbi_2024_fresh_culinary_herbs`
- Certainty (GRADE): low; downgraded for indirectness (no price numbers)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Basil|Basil]]
- [[Markets/Netherlands|Netherlands]]
