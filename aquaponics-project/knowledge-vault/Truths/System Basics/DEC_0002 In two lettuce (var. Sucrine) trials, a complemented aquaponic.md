---
fact_id: "DEC_0002"
domain: "system_design"
topic: "System Basics"
type: "finding"
confidence: "low"
status: "provisional"
source_id: "delaide_2016_water_8_467"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/decoupled_loop_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - system_design
  - candidate
  - topic/system-basics
  - topic/plants-light
  - concept/growing-methods
  - species/lettuce
---

# DEC_0002

> In two lettuce (var. Sucrine) trials, a complemented aquaponic solution (100% RAS water with mineral salts added to reach the hydroponic control's nutrient concentrations, pH adjusted with HCl and Na2CO3) gave a 39% higher shoot growth rate than the hydroponic and plain aquaponic treatments, which did not differ from each other (Delaide et al. 2016).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale nutrient-solution trial, RAS water vs hydroponic solution
- location: Belgium (Gembloux)

## Source

- Source ID: `delaide_2016_water_8_467`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed (Tier 1, open access). Text read verbatim; Tables 1-3 (nutrient doses, per-treatment weights, pH means) were not readable.)
- Confidence: low. Reason: Small trials with one lettuce variety. The 39% gain is not used in the model: Monsees 2019 found the same yield as hydroponics, so the gain is kept as an upside only. Plain aquaponics equal to hydroponics here differs from the GM_0001 average (context split: small trial, one crop).
- Corroboration: single_source; `delaide_2016_water_8_467`
- Certainty (GRADE): low; downgraded for imprecision (small trials, tables not read), inconsistency (Monsees 2019 found equal, not higher, yield)
- Rank: not recorded
- Qualifiers: species lettuce, system type decoupled_aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Lettuce|Lettuce]]
