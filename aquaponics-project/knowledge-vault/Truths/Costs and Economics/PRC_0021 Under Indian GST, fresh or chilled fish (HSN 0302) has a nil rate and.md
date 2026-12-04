---
fact_id: "PRC_0021"
domain: "market_prices"
topic: "Costs and Economics"
type: "regulation"
confidence: "medium"
status: "provisional"
source_id: "cleartax_gst_fish_vegetables"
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
  - species/lettuce
  - market/india
---

# PRC_0021

> Under Indian GST, fresh or chilled fish (HSN 0302) has a nil rate and fresh vegetables, including lettuce, are exempt; the sources read did not state the rate for live fish (HSN 0301) or for fresh herbs such as basil.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: India
- year: rates as of Nov 2025

## Source

- Source ID: `cleartax_gst_fish_vegetables`
- Section: `unknown`
- Source type: `tax_guide`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Tax guide summarising the GST schedules (Tier 3); the CBIC notification was not read.)
- Confidence: medium. Reason: Two pages agree, and the nil rate for fresh food is widely reported; the primary notification is still to be read.
- Corroboration: single_source; `cleartax_gst_fish_vegetables`
- Certainty (GRADE): moderate; downgraded for indirectness (secondary summary of the law)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Tilapia|Tilapia]]
- [[Species/Lettuce|Lettuce]]
- [[Markets/India|India]]
