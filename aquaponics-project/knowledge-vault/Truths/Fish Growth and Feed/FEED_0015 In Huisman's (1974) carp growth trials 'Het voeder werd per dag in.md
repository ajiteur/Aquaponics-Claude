---
fact_id: "FEED_0015"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "accepted"
source_id: "huisman_1974_carp_thesis_wageningen"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - concept/dissolved-oxygen-needs
  - species/common_carp
---

# FEED_0015

> In Huisman's (1974) carp growth trials 'Het voeder werd per dag in een aantal gelijke porties verstrekt binnen een tijdsvak van 10 tot 12 uur' (p. 16); trial notation such as '10x1%' means 10 feedings a day of 1 % of body weight each, and trials used 5 to 10 feedings a day (Table X, p. 37). Inflow water was aerated to about 85-95 % of saturation (p. 14) and outflow oxygen was kept above 2.1 ml/l (pp. 37-40), which is about 3.0 mg/L.

## Context

- system: running-water tanks (aquaria), controlled temperature

## Source

- Source ID: `huisman_1974_carp_thesis_wageningen`
- Section: `unknown`
- Source type: `doctoral_thesis`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Doctoral thesis from Wageningen Agricultural University with controlled tank trials; 1970s feed (Trouvit pellets) and running-water aquaria.)
- Confidence: medium. Reason: Methods text of a controlled study. Meal count is corroborated in direction by Hama Amin et al. 2018 (3 meals better than 1 or 2 at 4 %, FEED_0011). The ml/l to mg/L step (x 1.43) is our arithmetic.
- Corroboration: corroborated; `huisman_1974_carp_thesis_wageningen`, `hama_amin_2018_iraqi_j_vet_sci_32_1`
- Certainty (GRADE): moderate; downgraded for indirectness (trial method, not a tested meal-count or oxygen rule)
- Rank: not recorded
- Qualifiers: species common_carp, temperature c 17; 23, life stage 1.5-100 g, system type flow-through tanks

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 047: accept FEED_0015
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Species/Common Carp|Common Carp]]
