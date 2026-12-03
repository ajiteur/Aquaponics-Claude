---
fact_id: "WAT_0008"
domain: "system_comparison"
topic: "Plants and Light"
type: "comparison"
confidence: "medium"
status: "accepted"
source_id: "calone_2019_stoten_catfish_lettuce"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - system_comparison
  - accepted
  - topic/plants-light
  - topic/system-basics
  - concept/water-use
  - concept/growing-methods
  - species/lettuce
---

# WAT_0008

> In catfish-lettuce aquaponics compared with hydroponics, water use per plant was the same (average 46 mL/plant/day), but aquaponic lettuce yield, nitrogen use efficiency and water use efficiency were 20.3%, 22.3% and 20.6% lower; aquaponic WUE was 48.1-98.5 g fresh weight per L (about 10-21 L/kg, our arithmetic).

## Context

- system: catfish-lettuce aquaponics vs hydroponics, Germany, 3 experiments

## Source

- Source ID: `calone_2019_stoten_catfish_lettuce`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed journal (Tier 1).)
- Confidence: medium. Reason: Measured side by side in three runs. The lower aquaponic WUE comes from lower yield, not more water, which matches the meta-analysis yield gap (GM_0001, about 17%).
- Corroboration: corroborated; `calone_2019_stoten_catfish_lettuce`, `barbosa_2015_ijerph_12_6879`
- Certainty (GRADE): moderate; downgraded for imprecision (three short runs, one site)
- Rank: not recorded
- Qualifiers: system type coupled_aquaponics_vs_hydroponics, species lettuce

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 029 A8: accept WAT_0008
- Record: Approval Batches 028 and 029, approved as recommended (project chat 2026-12-04 00:00 Europe/Amsterdam)

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Water Use per kg|Water Use per kg]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Lettuce|Lettuce]]
