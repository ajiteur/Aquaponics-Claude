---
fact_id: "FEED_0005"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-07"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - species/tilapia
---

# FEED_0005

> FAO TP 589 (management practices for fish): 'Make sure to divide the feeding into morning and afternoon rations'; 'juvenile fish benefit from an additional lunch-time feeding'; 'Always remove any uneaten fish food after 30 minutes, and adjust the next feeding ration accordingly'; 'If there is no food left after 30 minutes, increase the ration; if there is a lot left, decrease the ration'; 'If their appetite declines, or if they stop feeding altogether, this is a major sign that something is wrong with the unit'; feeding should be adjusted 'or even' stopped 'during colder winter months'. The routine list says: 'Feed the fish (2-3 times a day if possible), remove uneaten feed and adjust feeding rates' and 'At each feeding, check the behaviour and appearance of the fish.'

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; every quote checked word for word on pp. 133-134 and 136.)
- Confidence: medium. Reason: Official FAO manual for small-scale aquaponics, the closest context to our units; checked in the FAO PDF. Meal counts agree with NCRAC 114 and UVI (three meals a day, FISH_0007 context in the tilapia profile).
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `ncrac_114_riche_garling_2003`, `rakocy_2004_tilapia_basil`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics, scale backyard to small commercial

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 048 A1: accept FEED_0005 (read in the FAO PDF)
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
