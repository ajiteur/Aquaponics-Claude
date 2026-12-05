---
fact_id: "FEED_0012"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "wsu_vetextension_fish_transport"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-05"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
---

# FEED_0012

> A Washington State University veterinary extension page on fish transport says 'Feed should be withheld at least one day prior to moving', and longer if possible, to reduce ammonia build-up during hauling; it notes that many species and life stages tolerate much longer periods without feed.

## Context

- system: fish transport

## Source

- Source ID: `wsu_vetextension_fish_transport`
- Section: `unknown`
- Source type: `extension_web_page`

## Reliability

- Source tier: tier_2
- Source gate: conditional (University extension page without author or date.)
- Confidence: medium. Reason: Standard handling practice; agrees with the SRAC 282 practice of withholding feed before harvest (FFP_0007, fish farm practice thread, Batch 040).
- Corroboration: corroborated; `wsu_vetextension_fish_transport`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): moderate; downgraded for imprecision (a minimum, not a tested duration)
- Rank: not recorded
- Qualifiers: system type fish transport

## Approval

- Accepted. Approved by Ajit on 2026-12-05.
- Scope: Approval Batch 039 A12: accept FEED_0012
- Record: Approval Batches 039 and 040, approved as recommended (project chat 2026-12-05 04:32 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
