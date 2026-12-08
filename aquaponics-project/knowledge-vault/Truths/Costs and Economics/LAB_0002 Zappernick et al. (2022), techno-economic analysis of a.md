---
fact_id: "LAB_0002"
domain: "operations"
topic: "Costs and Economics"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "zappernick_2022_tilapia_lettuce_tea"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/labour_task_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/costs-economics
  - concept/labour
  - species/lettuce
  - species/tilapia
---

# LAB_0002

> Zappernick et al. (2022), techno-economic analysis of a tilapia-lettuce aquaponics system ('a 5300 L fish tank and a 62-63 m2 plant grow bed space', Central State University pilot): 'Lettuce can be harvested at a rate of about 30 plants per hour'; 'the daily maintenance (including waste removal and cleaning of filter tanks and grow bed)' 'requires about 1 h for every 2300 L of water in the fish tank'; total labour '791-797 h (90% C.R.: 589-1026)' per year, about 80% weekly lettuce harvest and 20% daily maintenance; fish fed twice daily by an automatic feeder; an automated analyser cut 'the daily water quality checks to twice weekly'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: Recirculating tilapia-lettuce aquaponics pilot
- crop: lettuce plus tilapia
- location: Ohio, USA

## Source

- Source ID: `zappernick_2022_tilapia_lettuce_tea`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed; hours estimated from working hours at a university pilot plant.)
- Confidence: medium. Reason: Harvest rate is about 10 times slower than the Hawaii table implies (context split: pilot staff vs commercial crew). Total hours per m2 (12.7) agree with UVI (14.6).
- Corroboration: conflicting; `tokunaga_2015_hawaii_aquaponics_economics`, `heidemann_bailey_2015_uvi_economics`
- Certainty (GRADE): moderate; downgraded for inconsistency (harvest rate differs about tenfold from Tokunaga)
- Rank: not recorded
- Qualifiers: system type coupled aquaponics with grow bed, scale pilot, 5,300 L, 62-63 m2, species lettuce, tilapia, location Ohio

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Labour|Labour]]
- [[Species/Lettuce|Lettuce]]
- [[Species/Tilapia|Tilapia]]
