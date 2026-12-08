---
fact_id: "CYT_0006"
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
  - topic/nitrogen-cycle
  - concept/nitrification
  - concept/fish-production-density
  - species/tilapia
---

# CYT_0006

> FAO TP 589 section 5 (system cycling and starting a biofilter colony, read through the FarmHub reproduction of the FAO text): cycling 'Under normal circumstances, this takes 3-5 weeks'; 'Plants and fish should be added only after the cycle is complete'; plants 'can be added a little bit earlier', with a risk of nutrient deficiencies; fish can be stocked when ammonia and nitrite are below 1 mg/litre; 'Always start stocking the fish slowly', as a smaller second ammonia and nitrite spike can follow stocking.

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
- Source gate: conditional (FAO TP 589 is Tier 1, but this pass read a reproduction (the FAO host is blocked from the container and Ajit's computer was offline). Check against i4021e.pdf section 5.)
- Confidence: medium. Reason: Same order as HLA-6729 (CYT_0003) and Stellenbosch (CYT_0004); the 1 mg/L stocking level matches BFS_0010; 3-5 weeks matches BFS_0001.
- Corroboration: corroborated; `fao_tp589_farmhub_reproduction`, `okstate_nitrification_media_bed`, `stellenbosch_stander_home_aquaponics`
- Certainty (GRADE): moderate; downgraded for indirectness (read through a reproduction)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
