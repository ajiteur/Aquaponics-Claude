---
fact_id: "CORI_0007"
domain: "economics"
topic: "Costs and Economics"
type: "observation"
confidence: "low"
status: "provisional"
source_id: "napanta_karnataka_coriander_leaves_2025"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/coriander_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - economics
  - candidate
  - topic/costs-economics
  - concept/market-prices
  - species/coriander
  - market/india
---

# CORI_0007

> Karnataka mandi prices for coriander leaves in May-September 2025 averaged Rs 6,000-11,600 per quintal (Rs 60-116/kg) across Malur, Tumkur, Hubli and Chintamani, with a minimum of Rs 1,500 per quintal (Rs 15/kg) at Chintamani on 12 June 2025. A Bengaluru price aggregator showed Rs 13/kg (retail Rs 14-17/kg) on 4 December 2026.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: APMC mandi wholesale, local coriander leaves
- location: Karnataka, 2025-2026

## Source

- Source ID: `napanta_karnataka_coriander_leaves_2025`
- Section: `unknown`
- Source type: `price_aggregator`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Price aggregators (Tier 3) quoting AMC data; the official Agmarknet and NFDB-style pages could not be read from this environment.)
- Confidence: low. Reason: Two aggregators agree that coriander leaf prices swing about tenfold within a year in Karnataka; no official series read.
- Corroboration: corroborated; `napanta_karnataka_coriander_leaves_2025`, `vegetablemarketprice_bangalore_2026_12_04`
- Certainty (GRADE): low; downgraded for risk_of_bias (aggregator, not the official series), imprecision (few markets and dates)
- Rank: not recorded
- Qualifiers: species coriander, location Karnataka

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Coriander|Coriander]]
- [[Markets/India|India]]
