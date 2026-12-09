---
fact_id: "SPP_0007"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "medium"
status: "provisional"
source_id: "divu_2024_seabass_mariculture"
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
  - concept/market-prices
  - market/india
---

# SPP_0007

> Divu et al. (2024), Asian seabass mariculture in India: current market price US$ 6.95-9.15 per kg; seed US$ 0.37-0.49 per piece (US$ 0.12 in 2010); average harvest weight 996.62 g (0.45-1.3 kg).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: India (sea cage culture)
- year: 2024
- channel: market price
- product form: whole fish, about 1 kg

## Source

- Source ID: `divu_2024_seabass_mariculture`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed; sea cage context, prices given in US dollars.)
- Confidence: medium. Reason: Peer-reviewed and recent. Prices are kept in US dollars as the source gives them; no exchange rate is applied here. The study's own selling price (US$ 2.28/kg) is far lower, so the band is wide.
- Corroboration: single_source; `divu_2024_seabass_mariculture`
- Certainty (GRADE): low; downgraded for indirectness (sea cage, not freshwater tank), inconsistency (study's own sale price far lower)
- Rank: not recorded
- Qualifiers: species Lates calcarifer

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/India|India]]
