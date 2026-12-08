---
fact_id: "CYT_0009"
domain: "operations"
topic: "System Basics"
type: "guidance"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_farmhub_reproduction"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/cycle_timeline_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/system-basics
  - topic/plants-light
  - concept/seedling-nursery
  - concept/ph-nutrient-availability
---

# CYT_0009

> FAO TP 589 section 8 (management practices for plants, read through the FarmHub reproduction of the FAO text): 'Seedlings can be planted into the system as soon as nitrates are detected', or wait 3-4 weeks for nutrients to accrue; 'Some new aquaponic units experience iron deficiencies in the first 2-3 months of growing', and 'The recommendation is to add 1-2 mg/litre for the first 3 months of starting a unit' (chelated iron); stagger the planting so that nutrient levels do not drop before a single large harvest.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics
- phase: start-up

## Source

- Source ID: `fao_tp589_farmhub_reproduction`
- Section: `unknown`
- Source type: `official_technical_manual_reproduction`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO TP 589 is Tier 1, read through a reproduction (FAO host blocked from the container). Check in i4021e.pdf section 8.)
- Confidence: medium. Reason: Planting at first nitrate is earlier than the 'after the cycle' rule of section 5 (CYT_0006); both are FAO. Iron is the only supplement named for start-up; no nitrogen supplement is given.
- Corroboration: corroborated; `fao_tp589_farmhub_reproduction`, `okstate_nitrification_media_bed`
- Certainty (GRADE): moderate; downgraded for indirectness (read through a reproduction)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
- [[Concepts/pH and Nutrient Availability|pH and Nutrient Availability]]
