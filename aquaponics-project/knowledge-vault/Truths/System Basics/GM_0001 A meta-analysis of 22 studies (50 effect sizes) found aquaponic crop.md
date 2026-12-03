---
fact_id: "GM_0001"
domain: "system_comparison"
topic: "System Basics"
type: "comparison"
confidence: "medium"
status: "accepted"
source_id: "ayipio_2019_sustainability_11_6511"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/growing_methods_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - system_comparison
  - accepted
  - topic/system-basics
  - topic/plants-light
  - concept/growing-methods
  - species/lettuce
---

# GM_0001

> A meta-analysis of 22 studies (50 effect sizes) found aquaponic crop yields lower on average than conventional hydroponics (log response ratio -0.19, 95% CI -0.43 to -0.067; about 17% lower when back-transformed by the reviewer), with nutrient supplementation of the aquaponic water raising relative yield and lettuce doing relatively better than other crops.

## Context

- system: aquaponics vs conventional hydroponics, mostly coupled systems

## Source

- Source ID: `ayipio_2019_sustainability_11_6511`
- Section: `unknown`
- Source type: `peer_reviewed_meta_analysis`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed meta-analysis, Tier 1.)
- Confidence: medium. Reason: Unweighted meta-analysis with I2 = 100% heterogeneity; the paper calls the difference not significant although the CI excludes zero. Direction agrees with SRAC 5006 (hydroponics may be more profitable) and Kloas 2015 (decoupled reaches hydroponic efficiency).
- Corroboration: corroborated; `ayipio_2019_sustainability_11_6511`, `engle_2015_srac_5006`, `kloas_2015_aei_7_179`
- Certainty (GRADE): moderate; downgraded for inconsistency (I2 = 100% between studies), imprecision (wide confidence interval; percentage back-transformed by the reviewer)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 018 A1: accepted as a truth
- Record: Approval Batches 016 to 018, approved as recommended (project chat 2026-12-03 00:08 Europe/Amsterdam)

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Lettuce|Lettuce]]
