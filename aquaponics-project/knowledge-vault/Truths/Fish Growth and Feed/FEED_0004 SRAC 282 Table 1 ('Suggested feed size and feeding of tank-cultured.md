---
fact_id: "FEED_0004"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "srac_282_tank_culture_tilapia_2009"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - species/tilapia
---

# FEED_0004

> SRAC 282 Table 1 ('Suggested feed size and feeding of tank-cultured tilapia') pairs fish size with feed size: post-hatch to 0.5 g #00, #0 or #1 crumble; 0.5-5 g #2 crumble; 5-18 g #3 crumble; 18-75 g #4 crumble (1 mm); 75-150 g 1/8 inch (3 mm); 150 g to market 3/16 inch (5 mm). The text suggests 'feeding a daily ration over a period of 10 to 12 hours or longer', notes that 'Some researchers have reported that better feed conversion will result if tilapia are not fed continuously', and says that 'As feeding slows, feed application can be decreased or stopped to reduce the amount of uneaten feed.'

## Context

- system: tank culture

## Source

- Source ID: `srac_282_tank_culture_tilapia_2009`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (SRAC extension fact sheet (copy hosted by UF/IFAS); already a source in canon (FISH and FST truths).)
- Confidence: medium. Reason: Tier 1; the feeding window agrees with FAO TP 589 morning and afternoon rations (FEED_0005) and the 4-5 h interval of NCRAC 114 (FEED_0001). Pellet steps differ from NCRAC 114 (FEED_0003).
- Corroboration: corroborated; `srac_282_tank_culture_tilapia_2009`, `ncrac_114_riche_garling_2003`, `fao_tp589_somerville_2014_farmhub`
- Certainty (GRADE): moderate; downgraded for imprecision (window length is a suggestion with no trial data)
- Rank: not recorded
- Qualifiers: species tilapia, system type tank culture

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 039 A4: accept FEED_0004
- Record: Approval Batches 039 and 040, approved as recommended (project chat 2026-12-05 04:32 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
