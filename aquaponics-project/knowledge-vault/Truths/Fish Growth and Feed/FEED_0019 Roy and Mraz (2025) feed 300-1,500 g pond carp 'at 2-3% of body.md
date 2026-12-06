---
fact_id: "FEED_0019"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "roy_mraz_2025_frov_methodics_211"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - concept/fish-temperature-response
  - species/common_carp
---

# FEED_0019

> Roy and Mraz (2025) feed 300-1,500 g pond carp 'at 2-3% of body weight' when water is above 13 C and DO above 3 mg/L, and 'at upper limit (3%) when temperature is >19 C and body size is <1,200 g'; with high natural food they feed 0.8-1 % of body weight only 2-3 times a week. Their monthly corrected dry-matter intake is 1.6 % (April), 3 % (May-August), 2.5 % (September) and 1.6 % (October).

## Context

- system: European carp ponds, supplementary feeding

## Source

- Source ID: `roy_mraz_2025_frov_methodics_211`
- Section: `unknown`
- Source type: `certified_methodology`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Certified methodology from a university fisheries faculty; pond context with natural food.)
- Confidence: medium. Reason: Agrees with the FAO pond chart (FEED_0020: about 2-3.5 % for 500-1,000 g fish above 20 C) and with the FAO experimental table for 300-1,000 g (3 % at 20-23 C, FEED_0008). Pond fish also eat natural food, so tank rations can be higher.
- Corroboration: corroborated; `roy_mraz_2025_frov_methodics_211`, `fao_affris_common_carp_table8_1_pond_feeding_chart`, `fao_s4314e_feeding_tables_carp_t12`
- Certainty (GRADE): moderate; downgraded for indirectness (pond fish with natural food)
- Rank: not recorded
- Qualifiers: species common_carp, life stage 300-1,500 g, system type earthen pond

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 047: accept FEED_0019
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Common Carp|Common Carp]]
