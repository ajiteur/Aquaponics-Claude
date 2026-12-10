---
fact_id: "ADJ_0006"
domain: "economics"
topic: "Costs and Economics"
type: "price_observation"
confidence: "low"
status: "provisional"
source_id: "indiamart_bengaluru_hydrated_lime_2026"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/adjacent_field_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - economics
  - candidate
  - topic/costs-economics
  - topic/ph-alkalinity
  - concept/market-prices
  - concept/base-dosing
  - market/india
---

# ADJ_0006

> IndiaMART Bengaluru hydrated lime (calcium hydroxide) listings on 2026-12-10 showed prices of Rs 2 to 30 per kg at 82-99 % purity from eight sellers (two specialty listings at Rs 200 and 250 per kg); no listing stated GST.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- region: Bengaluru, Karnataka, India
- adjacent field: water treatment chemicals
- price basis: seller list price, GST not stated

## Source

- Source ID: `indiamart_bengaluru_hydrated_lime_2026`
- Section: `city listing page`
- Source type: `marketplace_listing`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Marketplace listings; sellers set their own prices; some per-tonne prices converted by the fetch tool.)
- Confidence: low. Reason: Many sellers agree on Rs 5-20/kg, but grade (food, water-treatment or construction), pack size and GST are not stated.
- Corroboration: single_source; `indiamart_bengaluru_hydrated_lime_2026`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: The repo's KOH price (IndiaMART, Rs 70-99/kg) comes from the same marketplace type.

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/Market Prices|Market Prices]]
- [[Concepts/Alkalinity and Base Dosing|Alkalinity and Base Dosing]]
- [[Markets/India|India]]
