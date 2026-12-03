---
fact_id: "DEC_0001"
domain: "system_design"
topic: "System Basics"
type: "finding"
confidence: "medium"
status: "accepted"
source_id: "monsees_2019_plos_one_14_e0218368"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/decoupled_loop_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - system_design
  - accepted
  - topic/system-basics
  - topic/costs-economics
  - concept/growing-methods
  - species/tilapia
  - species/lettuce
---

# DEC_0001

> In decoupled aquaponics (Nile tilapia RAS fed 37% crude protein feed, water held near pH 7.2 with calcium hydroxide; lettuce nutrient solution adjusted to pH 5.8 with phosphoric acid), lettuce gave the same yield as a conventional hydroponic control, and 'The use of aquaponic fish water saved 62.8% mineral fertilizer and fully substituted the required water for the nutrient solution in comparison to the control' (Monsees et al. 2019).

## Context

- system: decoupled aquaponics, tilapia RAS + lettuce (Salanova) hydroponic loop
- location: Germany (IGB Berlin) greenhouse

## Source

- Source ID: `monsees_2019_plos_one_14_e0218368`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed (Tier 1). Abstract and methods read verbatim on PMC; the results after section 3.2 (per-salt savings, fresh weights) were seen only as a summary and are not used.)
- Confidence: medium. Reason: One trial at one site with lettuce; the 62.8% depends on that study's fish-to-plant ratio. Same yield as hydroponics agrees with Kloas 2015 (GM_0004).
- Corroboration: corroborated; `monsees_2019_plos_one_14_e0218368`, `kloas_2015_aei_7_179`
- Certainty (GRADE): moderate; downgraded for imprecision (one trial; fertiliser saving depends on the fish-to-plant ratio)
- Rank: not recorded
- Qualifiers: species lettuce, system type decoupled_aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 023 B1: accepted as a truth
- Record: Approval Batches 023 and 024, approved as recommended (project chat 2026-12-03 17:05 Europe/Amsterdam)

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Tilapia|Tilapia]]
- [[Species/Lettuce|Lettuce]]
