---
fact_id: "CYT_0004"
domain: "operations"
topic: "System Basics"
type: "guidance"
confidence: "low"
status: "provisional"
source_id: "stellenbosch_stander_home_aquaponics"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/cycle_timeline_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/system-basics
  - concept/nitrification
  - concept/seedling-nursery
  - species/lettuce
---

# CYT_0004

> Stellenbosch University (Stander, 'Build your own aquaponics system at home'): 'It is important to test run the system for a week before you add the fish'; 'The bacteria in the biofilter normally takes approximately 1 to 3 months to mature', and inoculation with commercial products can start it; 'After the stocking of the fish, the seedlings can be planted in the net pots'; 'The lettuce seedlings normally take 4 weeks to reach a marketable size'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: home raft aquaponics
- scale: home
- phase: start-up

## Source

- Source ID: `stellenbosch_stander_home_aquaponics`
- Section: `unknown`
- Source type: `university_popular_article`

## Reliability

- Source tier: tier_2
- Source gate: conditional (University author, popular article, no date and no data behind the times; read in the PDF text through the web-fetch tool.)
- Confidence: low. Reason: The order (fish first, then seedlings) matches FAO (CYT_0006) and HLA-6729 (CYT_0003). The one-week test run is longer than FAO's 2-3 days (PRB_0004): kept as a sensitivity, not the default. 1-3 months maturing is wider than the 3-6 weeks of FAO (BFS_0001).
- Corroboration: corroborated; `stellenbosch_stander_home_aquaponics`, `fao_tp589_somerville_2014`, `okstate_nitrification_media_bed`
- Certainty (GRADE): low; downgraded for risk_of_bias (popular article, no method)
- Rank: not recorded
- Qualifiers: system type home aquaponics (DWC net pots), scale home

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
- [[Species/Lettuce|Lettuce]]
