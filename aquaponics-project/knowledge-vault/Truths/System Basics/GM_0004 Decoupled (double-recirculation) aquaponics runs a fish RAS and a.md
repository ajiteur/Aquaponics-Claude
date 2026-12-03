---
fact_id: "GM_0004"
domain: "system_design"
topic: "System Basics"
type: "finding"
confidence: "medium"
status: "accepted"
source_id: "kloas_2015_aei_7_179"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/growing_methods_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - system_design
  - accepted
  - topic/system-basics
  - topic/components-design
  - concept/growing-methods
  - species/tilapia
---

# GM_0004

> Decoupled (double-recirculation) aquaponics runs a fish RAS and a hydroponic loop connected by a one-way valve, so each loop holds its own water quality; a tilapia-tomato prototype gave tilapia productivity similar to a single RAS and tomato production with the potential for efficiency similar to conventional hydroponics, and water use was cut by condensing plant transpiration back into the RAS.

## Context

- system: decoupled aquaponics prototype, tilapia + tomato

## Source

- Source ID: `kloas_2015_aei_7_179`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal, Tier 1 (abstract read).)
- Confidence: medium. Reason: Abstract gives no numbers; NMSU H-173 restates the design and cites a 36% higher fruit yield than coupled, which was not found in the abstract.
- Corroboration: corroborated; `kloas_2015_aei_7_179`, `nmsu_h173_2019`
- Certainty (GRADE): moderate; downgraded for imprecision (no numbers in the part read)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 018 A4: accepted as a truth
- Record: Approval Batches 016 to 018, approved as recommended (project chat 2026-12-03 00:08 Europe/Amsterdam)

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Tilapia|Tilapia]]
