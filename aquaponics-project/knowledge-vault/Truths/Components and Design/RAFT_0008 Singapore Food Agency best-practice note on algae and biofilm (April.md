---
fact_id: "RAFT_0008"
domain: "operations"
topic: "Components and Design"
type: "operating_guidance"
confidence: "medium"
status: "accepted"
source_id: "sfa_algae_biofilm_newsletter_2025"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/raft_bed_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - operations
  - accepted
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/maintenance-materials
  - species/lettuce
---

# RAFT_0008

> Singapore Food Agency best-practice note on algae and biofilm (April 2025): drain the system and clean and rinse all parts before sanitising; use calcium hypochlorite (65-70 %) at 25 ppm for 30-60 min monthly to quarterly for routine cleaning, 250 ppm for 1-2 h half-yearly for moderate biofilm and algae, 500 ppm for 6 h as needed for heavy contamination, and 75 ppm for 5-10 min for equipment and surfaces monthly or after use; 'Use chlorine test strips to confirm that free chlorine levels are below 1 ppm before moving to the next step', then refill, run the pump 10-15 min and repeat the rinse twice; adding chlorine to a nutrient solution with ammonia-based fertiliser can produce chloramines and chlorine gas; lettuce exposed to residual chlorine of 10 and 40 mg/L showed stunted growth and leaf damage, against 0.2 mg/L and the control.

## Context

- system: hydroponic farms, tropical

## Source

- Source ID: `sfa_algae_biofilm_newsletter_2025`
- Section: `unknown`
- Source type: `government_guidance_note`

## Reliability

- Source tier: tier_1
- Source gate: trusted (National food agency guidance note.)
- Confidence: medium. Reason: Hydroponic, not aquaponic: the < 1 ppm rinse target protects plants, not fish. EPA chlorine criteria for fish are about 50 times lower (RAFT_0009), so in aquaponics clean and sanitise rafts away from the system water and rinse them to zero chlorine. NECAFS (MNT_0013) and Currey (RAFT_0010) agree on clean first, then sanitise.
- Corroboration: corroborated; `sfa_algae_biofilm_newsletter_2025`, `necafs_cleaning_sanitizing_2024`, `currey_2021_produce_grower_water_culture`
- Certainty (GRADE): moderate; downgraded for indirectness (hydroponic guidance without fish)
- Rank: not recorded
- Qualifiers: system type hydroponic (no fish), location Singapore

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 049 A8: accept RAFT_0008
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
- [[Species/Lettuce|Lettuce]]
