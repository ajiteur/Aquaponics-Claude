---
fact_id: "FEED_0023"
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
  - topic/oxygen-water-quality
  - concept/fish-temperature-response
  - concept/fish-feeding-ration
  - concept/water-temperature-limits
  - species/tilapia
---

# FEED_0023

> FAO TP 589 on tilapia and temperature: 'Although tilapias briefly tolerate water temperatures extremes of 14 and 36 °C, they do not feed or grow below 17 °C, and they die below 12 °C. The ideal range is 27-30 °C' (p. 110). Table 7.1 gives Nile tilapia a vital range of 14-36 °C, an optimal range of 27-30 °C, dissolved oxygen >4 mg/litre, crude protein in feed 28-32 percent and growth to '600 grams in 6-8 months' (p. 109). Fish appetite 'is directly related to water temperature, particularly for tropical fish such as tilapia, so remember to adjust or even stop feeding during colder winter months' (p. 134). The troubleshooting table lists water temperature 'too high (>33 °C) or too low (<15 °C)': when too high, fish 'will stop eating'; when too low, 'some fish may not eat'; in winter, insulate and heat the tanks and 'reduce the amount of fish food' (p. 139).

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Fisheries and Aquaculture Technical Paper 589 (Tier 1), read in the FAO PDF; quotes checked word for word.)
- Confidence: medium. Reason: Official FAO manual. The 17 °C feeding stop agrees with SRAC 283 ('below 63 F', 17.2 °C, FISH_0003) and the model already uses it; the 12 °C death limit agrees with the FAO Nile tilapia fact sheet (11-12 °C, FMORT_0003). The table rows are design guidance, not measured limits.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `srac_283`, `fao_nile_tilapia_fact_sheet_rakocy`
- Certainty (GRADE): moderate
- Rank: not recorded
- Qualifiers: species tilapia, system type small-scale aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-07.
- Scope: Approval Batch 048 C2: accept FEED_0023
- Record: Approval Batches 048 to 050, approved as recommended (project chat 2026-12-07 06:21 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Water Temperature Limits|Water Temperature Limits]]
- [[Species/Tilapia|Tilapia]]
