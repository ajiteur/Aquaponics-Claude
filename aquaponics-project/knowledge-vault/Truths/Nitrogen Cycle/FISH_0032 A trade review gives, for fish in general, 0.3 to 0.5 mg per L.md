---
fact_id: "FISH_0032"
domain: "biology"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "kubitza_2026_gsa"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/nitrogen-cycle
  - topic/fish-growth-feed
  - concept/nitrite-nitrate-limits
  - species/tilapia
---

# FISH_0032

> A trade review gives, for fish in general, 0.3 to 0.5 mg/L nitrite as a chronic level that can reduce growth and disease resistance, a chloride to nitrite ratio of 6 to 10 to 1 as protection, and for tilapia keeping nitrate below 500 mg N/L (juveniles at 1,000 mg N/L gained 29 percent less).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: fish in general; tilapia for nitrate
- system: review

## Source

- Source ID: `kubitza_2026_gsa`
- Section: `Part 3 text and Tables 2, 6`
- Source type: `trade_article`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Tier 3 trade review by a known aquaculture author; primary nitrite chronic study not named; nitrite N basis not stated.)
- Confidence: low. Reason: Single secondary source for chronic nitrite; the nitrate figure has no citation in the text and the same article also says keep nitrate below 100 mg N/L in RAS.
- Corroboration: single_source; `kubitza_2026_gsa`
- Certainty (GRADE): low; downgraded for risk_of_bias (secondary, uncited figures), indirectness (not tilapia-specific for nitrite)
- Rank: not recorded
- Qualifiers: species fish in general

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
- [[Species/Tilapia|Tilapia]]
