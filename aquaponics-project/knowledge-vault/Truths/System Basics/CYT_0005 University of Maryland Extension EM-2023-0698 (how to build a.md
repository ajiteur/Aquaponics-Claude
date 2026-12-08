---
fact_id: "CYT_0005"
domain: "operations"
topic: "System Basics"
type: "guidance"
confidence: "medium"
status: "provisional"
source_id: "umd_em_2023_0698_low_cost_aquaponics"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/cycle_timeline_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/system-basics
  - topic/components-design
  - concept/system-sizing
  - concept/labour
---

# CYT_0005

> University of Maryland Extension EM-2023-0698 (how to build a low-cost small-scale aquaponic system): 'Circulating the water without the fish for 24 hours will remove the chlorine' ('This process takes around 24 hours'); 'Once the system has fish in it, to refill the system, tap water needs to be dechlorinated before entering the system'; 'Placing the tank container into the frame requires up to four people'. The guide gives no build time in hours or days.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale IBC aquaponics
- scale: small
- phase: build and start-up

## Source

- Source ID: `umd_em_2023_0698_low_cost_aquaponics`
- Section: `unknown`
- Source type: `extension_guide`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University extension guide; read through the web-fetch tool (stored copy).)
- Confidence: medium. Reason: The 24 h is shorter than FAO's at least two days (PRB_0004) and HLA-6729's 2-3 days (CYT_0003); chloramine is not named. The model uses FAO's 2-3 days. The missing build time is reported as a gap.
- Corroboration: conflicting; `umd_em_2023_0698_low_cost_aquaponics`, `fao_tp589_somerville_2014`, `okstate_nitrification_media_bed`
- Certainty (GRADE): moderate; downgraded for inconsistency (24 h vs 2-3 days in other sources)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics (IBC), scale small

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
- [[Concepts/Labour|Labour]]
