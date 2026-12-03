---
fact_id: "LET_0005"
domain: "biology"
topic: "Plants and Light"
type: "finding"
confidence: "low"
status: "provisional"
source_id: "pantanella_2012_lettuce_aquaponics_acta_hort_927"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/lettuce_crop_cycle_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/plants-light
  - concept/planting-density
  - species/lettuce
---

# LET_0005

> Romaine lettuce (cv. Integral) in summer tilapia aquaponic floating rafts at 20 plants per square meter yielded 2.3 to 2.7 kg/m2 in a first crop and 5.6 to 5.7 kg/m2 in a second crop, against 2.8 and 6.0 kg/m2 in the hydroponic control (Pantanella et al. 2012).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: coupled tilapia aquaponics, 250 L tanks each feeding a 1.5 m2 floating raft; hydroponic control at EC 1.7 dS/m, pH 5.5
- location: University of Tuscia experimental farm, Viterbo, Italy; summer

## Source

- Source ID: `pantanella_2012_lettuce_aquaponics_acta_hort_927`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed proceedings (Acta Horticulturae), but only the abstract was read; growing period and temperatures are not in the abstract.)
- Confidence: low. Reason: Abstract-only read; the two crops differ by more than a factor two with no stated reason. Used as corroboration for the order of magnitude only.
- Corroboration: corroborated; `pantanella_2012_lettuce_aquaponics_acta_hort_927`, `anderson_2017_butterhead_aquaponic_ph`
- Certainty (GRADE): low; downgraded for imprecision (abstract only; period not given), inconsistency (crop 1 and crop 2 differ about 2.4 times)
- Rank: not recorded
- Qualifiers: species lettuce, system type coupled_aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Planting Density|Planting Density]]
- [[Species/Lettuce|Lettuce]]
