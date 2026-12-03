---
fact_id: "CUT_0001"
domain: "operations"
topic: "Costs and Economics"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "kerc_tariff_order_2026_27"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/cost_lever_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - operations
  - accepted
  - topic/costs-economics
  - topic/energy-climate
  - concept/market-prices
  - concept/energy-use
  - market/india
---

# CUT_0001

> Karnataka's 2026-27 electricity tariff schedule lists aquaculture, prawn culture, hatcheries and green houses under LT-5 (industrial), at Rs 4.40 per kWh plus Rs 150 per HP per month; the cheaper LT-4(c) rate (Rs 3.45 per kWh) covers horticultural nurseries and plantations, not aquaculture.

## Context

- scope: Karnataka, all ESCOMs (state-wide KERC schedule)
- year basis: FY 2026-27, effective 2026-04-01

## Source

- Source ID: `kerc_tariff_order_2026_27`
- Section: `LT-4 and LT-5 applicability and rates`
- Source type: `official_regulation`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Official KERC schedule, read from a copy published by a rural electric co-operative; the LT-5 rate line was beyond the readable part and is taken from the corroborating site.)
- Confidence: medium. Reason: Applicability list read verbatim from the KERC schedule; LT-5 energy rate Rs 4.40 matches an independent tariff site and the rate already in the location inputs (Batch 008).
- Corroboration: corroborated; `kerc_tariff_order_2026_27`, `thediscombill_karnataka_2026_27`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: The LT-4 note lets agricultural pump water also supply fish farms kept alongside agriculture; a stand-alone aquaponics unit reads as LT-5.

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 016 C1: accepted as a truth
- Record: Approval Batches 016 to 018, approved as recommended (project chat 2026-12-03 00:08 Europe/Amsterdam)

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Market Prices|Market Prices]]
- [[Concepts/Energy Use|Energy Use]]
- [[Markets/India|India]]
