---
fact_id: "LET_0002"
domain: "biology"
topic: "Plants and Light"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "anderson_2017_butterhead_aquaponic_ph"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/lettuce_crop_cycle_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - biology
  - accepted
  - topic/plants-light
  - concept/planting-density
  - species/lettuce
---

# LET_0002

> In the same trial, aquaponic butterhead lettuce at pH 6.95 averaged 169 g shoot fresh weight and 6.9 g shoot dry weight per head (n = 144), against 178 g and 6.9 g in the pH 5.8 hydroponic control; at 30 plants per square meter that is about 5.1 kg/m2 per crop (our arithmetic, every plant at the mean).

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
- Confidence: medium. Reason: Table 6 values from one peer-reviewed study (two aquaponic tubs, not fully independent). The per-m2 figure is our arithmetic. Pantanella 2012 measured 2.3-5.7 kg/m2 per crop for aquaponic romaine at 20 plants/m2, so the figure lies inside a measured span.
- Corroboration: corroborated; `anderson_2017_butterhead_aquaponic_ph`, `pantanella_2012_lettuce_aquaponics_acta_hort_927`
- Certainty (GRADE): moderate; downgraded for imprecision (per-m2 yield derived from per-head mean; survival not reported), indirectness (koi water, one cultivar)
- Rank: not recorded
- Qualifiers: species lettuce, system type coupled_aquaponics

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 026 D2: accept LET_0002
- Record: Approval Batches 026 and 027, approved as recommended (project chat 2026-12-03 23:23 Europe/Amsterdam)

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Planting Density|Planting Density]]
- [[Species/Lettuce|Lettuce]]
