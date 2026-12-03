---
fact_id: "LET_0003"
domain: "biology"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "anderson_2017_butterhead_aquaponic_ph"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/lettuce_crop_cycle_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/nitrogen-cycle
  - topic/plants-light
  - concept/plant-nitrogen-uptake
  - species/lettuce
---

# LET_0003

> Butterhead lettuce shoots had a dry-to-fresh weight ratio of 0.039 to 0.044 and a tissue nitrogen content of 5.68 to 5.84 percent of dry mass across aquaponic (pH 7.0) and hydroponic (pH 5.8 and 7.0) treatments, with no significant difference in tissue N.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: coupled aquaponic floating raft tubs fed from a 2,200 L koi RAS; hydroponic controls in the same raft tubs
- location: Cornell glass greenhouse, Ithaca, New York; DLI about 14.2 mol/m2/day with HPS light; three trials June to November

## Source

- Source ID: `anderson_2017_butterhead_aquaponic_ph`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed open-access journal (MDPI Horticulturae); printed tables read verbatim via web-fetch.)
- Confidence: medium. Reason: Printed Table 6 and Table 10 values from one study. The implied uptake at the yield anchor (about 0.46 g N/m2/day, our arithmetic) is below the 0.83 g total N/m2/day raft removal under romaine at UVI (Gloger et al. 1995), which also counts bacterial oxidation, so the two are consistent.
- Corroboration: single_source; `anderson_2017_butterhead_aquaponic_ph`
- Certainty (GRADE): moderate; downgraded for imprecision (one study, one cultivar)
- Rank: not recorded
- Qualifiers: species lettuce, system type coupled_aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Plant Nitrogen Uptake|Plant Nitrogen Uptake]]
- [[Species/Lettuce|Lettuce]]
