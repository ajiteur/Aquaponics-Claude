---
fact_id: "NUR_0001"
domain: "biology"
topic: "Plants and Light"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "ball_seed_vegetable_herb_plug_chart"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/nursery_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/plants-light
  - concept/seedling-nursery
  - species/basil
  - species/lettuce
  - species/coriander
---

# NUR_0001

> Ball Seed's vegetable and herb plug growing chart gives, for plug production: basil in 0.75-1 in (2-2.5 cm) cells, germination (stage 1) 2-4 days at 18-21 °C soil temperature, then stages of 7, 7-10 and 7 days, total plug crop time 4-5 weeks; lettuce in 1.5 in (4 cm) cells, stage 1 3-4 days at 18-21 °C, then 4-8, 14-18 and 7 days, total 4-5 weeks; cilantro in 0.75-1 in (2-2.5 cm) cells, stage 1 4-8 days at 20-21 °C, then 5-7, 7-10 and 7 days, total 5-6 weeks. The chart says crop times vary with climate, location, season and greenhouse conditions, and that direct sowing of lettuce and cilantro into the final container can reduce crop time and costs.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: commercial greenhouse plug production of transplants (bedding-plant trade), not hydroponic or aquaponic raft propagation

## Source

- Source ID: `ball_seed_vegetable_herb_plug_chart`
- Section: `unknown`
- Source type: `commercial_grower_guide`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Commercial seed company grower chart (grey literature); read through a text extract of the PDF.)
- Confidence: medium. Reason: Clear stage tables for all three crops, but its 4-6 week plug times are for a finished retail plug; hydroponic sources transplant much younger (11-21 days, NUR_0003-0006). Kept as a context split, not averaged.
- Corroboration: conflicting; `ball_seed_vegetable_herb_plug_chart`, `cornell_mattson_2016_gpn_leafy_greens`, `doty_2020_horttech_basil_transplant_size`
- Certainty (GRADE): low; downgraded for indirectness (plug trade, not hydroponic propagation)
- Rank: not recorded
- Qualifiers: system type greenhouse_plug_production

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
- [[Species/Basil|Basil]]
- [[Species/Lettuce|Lettuce]]
- [[Species/Coriander|Coriander]]
