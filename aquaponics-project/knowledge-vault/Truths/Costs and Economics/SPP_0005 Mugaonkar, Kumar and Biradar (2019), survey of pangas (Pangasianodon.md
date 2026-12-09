---
fact_id: "SPP_0005"
domain: "market_prices"
topic: "Costs and Economics"
type: "market_price_report"
confidence: "low"
status: "provisional"
source_id: "mugaonkar_2019_pangas_economics"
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

# SPP_0005

> Mugaonkar, Kumar and Biradar (2019), survey of pangas (Pangasianodon hypophthalmus) farms in Krishna and West Godavari, Andhra Pradesh, 2011-12: price received Rs 37.97/kg (large farms and overall) and Rs 38.51/kg (small farms); cost of production Rs 25.67/kg overall (22.46 small, 26.74 large); yield 36,314 kg/ha.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: Andhra Pradesh, India
- year: 2011-12
- channel: farm-gate
- product form: whole fish, pond culture

## Source

- Source ID: `mugaonkar_2019_pangas_economics`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed survey, but the data are from 2011-12.)
- Confidence: low. Reason: Peer-reviewed, but 14 years old; the source itself shows two inconsistent prices. Use only as a historic floor.
- Corroboration: single_source; `mugaonkar_2019_pangas_economics`
- Certainty (GRADE): low; downgraded for indirectness (2011-12 prices), inconsistency (two prices in Table 4)
- Rank: not recorded
- Qualifiers: species Pangasianodon hypophthalmus

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Markets/India|India]]
