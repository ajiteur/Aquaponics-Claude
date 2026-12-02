---
fact_id: "FISH_0017"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "el_cafsi_2013_animal"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-production-density
  - concept/feed-conversion
  - species/tilapia
---

# FISH_0017

> In flow-through tanks, male Nile tilapia (14.9 g start, 60 days) stocked at 200 to 800 fish/m3 (about 3 to 12 kg/m3, ending at 23.5 to 69 kg/m3) grew less and converted worse as density rose: final weight 119.3 g vs 88.9 g and FCR 1.38, 1.54, 1.62 and 1.91 from lowest to highest density, with no density-related deaths.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia, monosex male
- system: flow-through tanks, triplicate, 60 days

## Source

- Source ID: `el_cafsi_2013_animal`
- Section: `Abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Animal (Cambridge), replicated density trial.)
- Confidence: medium. Reason: Abstract only (no DO or temperature printed there); direction agrees with Abdel Fattah 2020 and Khattab (ISTA 6), and UVI shows good growth at about 60 kg/m3 with heavy aeration.
- Corroboration: corroborated; `el_cafsi_2013_animal`, `abdel_fattah_2020_ejabf`, `khattab_ista6`
- Certainty (GRADE): moderate; downgraded for imprecision (abstract only)
- Rank: not recorded
- Qualifiers: species Nile tilapia, system type flow-through tanks

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Species/Tilapia|Tilapia]]
