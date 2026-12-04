---
fact_id: "CARP_0011"
domain: "economics"
topic: "Costs and Economics"
type: "observation"
confidence: "low"
status: "provisional"
source_id: "nfdb_fmpis_weekly_2025_03_24"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/common_carp_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - economics
  - candidate
  - topic/costs-economics
  - concept/market-prices
  - species/common_carp
  - market/india
---

# CARP_0011

> The NFDB weekly fish price report for 24-30 March 2025 shows an average wholesale price in Haryana of about Rs 123/kg for common carp (catla about Rs 137/kg, mrigal about Rs 86/kg). The values were read from a bar chart whose bars and labels are both in ascending order; the pairing is our reading.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: wholesale fish market prices
- location: Haryana, India, March 2025

## Source

- Source ID: `nfdb_fmpis_weekly_2025_03_24`
- Section: `unknown`
- Source type: `official_market_price_series`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Official national price series; chart values paired with species by order (our reading).)
- Confidence: low. Reason: Official and recent, but one week, one state, and the pairing is inferred from chart order.
- Corroboration: corroborated; `nfdb_fmpis_weekly_2025_03_24`, `kvafsu_fric_hebbal_2020`
- Certainty (GRADE): low; downgraded for risk_of_bias (chart pairing inferred), imprecision (one week, one state)
- Rank: not recorded
- Qualifiers: species common_carp, location Haryana

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Common Carp|Common Carp]]
- [[Markets/India|India]]
