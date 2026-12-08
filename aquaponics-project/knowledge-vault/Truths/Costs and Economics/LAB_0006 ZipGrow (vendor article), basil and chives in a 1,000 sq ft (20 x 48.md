---
fact_id: "LAB_0006"
domain: "operations"
topic: "Costs and Economics"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "zipgrow_basil_chives_labour"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/labour_task_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/costs-economics
  - concept/labour
  - species/basil
---

# LAB_0006

> ZipGrow (vendor article), basil and chives in a 1,000 sq ft (20 x 48 ft) vertical tower greenhouse: 'It can be managed in about 20 hours per week, including harvesting, packaging, and delivery'; itemised weekly: seed germination '240 seeds' 1 h; transplanting 'Seedlings into 30 towers' 4 h; feeding plants 2 h; sidewall venting 3.5 h; 'Harvesting and packaging' 8 h; total 18.5 h; yield 3.5 lb per tower per turn.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: Vertical tower hydroponics (ZipGrow), greenhouse
- crop: basil, chives

## Source

- Source ID: `zipgrow_basil_chives_labour`
- Section: `unknown`
- Source type: `vendor_article`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Vendor article selling the towers; itemised but not a study.)
- Confidence: low. Reason: Tier 3; the 0.168 h/kg basil harvest and pack rate is our arithmetic and assumes one turn of 30 towers a week. Seeding rate (240/h) agrees with Tokunaga (about 368/h).
- Corroboration: corroborated; `zipgrow_basil_chives_labour`, `tokunaga_2015_hawaii_aquaponics_economics`
- Certainty (GRADE): low; downgraded for risk_of_bias (vendor source), indirectness (towers, not rafts)
- Rank: not recorded
- Qualifiers: system type vertical tower hydroponics, scale 1,000 sq ft greenhouse

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Labour|Labour]]
- [[Species/Basil|Basil]]
