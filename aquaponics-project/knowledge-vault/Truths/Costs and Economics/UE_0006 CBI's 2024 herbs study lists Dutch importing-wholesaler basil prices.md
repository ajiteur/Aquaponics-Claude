---
fact_id: "UE_0006"
domain: "business"
topic: "Costs and Economics"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "cbi_2024_fresh_culinary_herbs"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/unit_economics_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - business
  - candidate
  - topic/costs-economics
  - concept/market-prices
  - species/basil
  - market/netherlands
---

# UE_0006

> CBI's 2024 herbs study lists Dutch importing-wholesaler basil prices of EUR 7.50 (Kenya), 8.00 (Ethiopia) and 9.25 (Israel) per kg box, dated March 2020.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- market: Netherlands, importing wholesaler price lists
- product: fresh cut basil, kg boxes
- year basis: March 2020, EUR

## Source

- Source ID: `cbi_2024_fresh_culinary_herbs`
- Section: `table_1`
- Source type: `institutional_report`

## Reliability

- Source tier: tier_1
- Source gate: conditional (government_backed_study_but_price_list_examples_from_march_2020)
- Confidence: low. Reason: Government-backed market study, but price-list examples (not transactions) and more than 5 years old.
- Corroboration: single_source
- Certainty (GRADE): low; downgraded for risk_of_bias (weaker source (Tier 3 or unclear method))
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Same figures as the repo research pack; no current Dutch basil wholesale series found yet.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Market Prices|Market Prices]]
- [[Species/Basil|Basil]]
- [[Markets/Netherlands|Netherlands]]
