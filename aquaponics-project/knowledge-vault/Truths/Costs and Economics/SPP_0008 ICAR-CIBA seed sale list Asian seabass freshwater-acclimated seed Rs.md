---
fact_id: "SPP_0008"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "medium"
status: "accepted"
source_id: "icar_ciba_seed_sales"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/species_price_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-09"
tags:
  - truth
  - market_prices
  - accepted
  - topic/costs-economics
  - concept/market-prices
  - market/india
---

# SPP_0008

> ICAR-CIBA seed sale list: Asian seabass freshwater-acclimated seed Rs 5 per piece at 1.0-1.4 cm, Rs 8.5 at 1.5-1.9 cm, Rs 10.5 at 2.0-2.4 cm, and above 2.5 cm Rs 10.5 plus Rs 3.5 per cm. Undated page.

## Context

- location: India (ICAR-CIBA, Chennai)
- year: not stated
- channel: hatchery seed sale
- product form: fry

## Source

- Source ID: `icar_ciba_seed_sales`
- Section: `unknown`
- Source type: `official_price_list`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Institute price list; undated.)
- Confidence: medium. Reason: Official, and the same order of magnitude as Divu et al. 2024 (US$ 0.37-0.49 per piece). Undated.
- Corroboration: corroborated; `icar_ciba_seed_sales`, `divu_2024_seabass_mariculture`
- Certainty (GRADE): moderate; downgraded for indirectness (undated list)
- Rank: not recorded
- Qualifiers: species Lates calcarifer

## Approval

- Accepted. Approved by Ajit on 2026-12-09.
- Scope: Approval Batch 058 A14: accept SPP_0008
- Record: Approval Batches 054 (additions), 056, 057, 058 and 061, approved as recommended (project chat 2026-12-09 18:22 Europe/Amsterdam)

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/India|India]]
