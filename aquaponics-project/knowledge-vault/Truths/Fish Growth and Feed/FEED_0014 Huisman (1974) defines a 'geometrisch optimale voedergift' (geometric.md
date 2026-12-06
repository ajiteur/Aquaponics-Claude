---
fact_id: "FEED_0014"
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
  - concept/feed-conversion
  - species/common_carp
---

# FEED_0014

> Huisman (1974) defines a 'geometrisch optimale voedergift' (geometric optimum, best gross conversion) and a maximum-growth level. For about 30 g carp he found 'bij 23 C ... een optimale voedergift van 3% ... en een maximale van 9%', and about 2 % (maximum 4 %) at 17 C (pp. 43-44). Feed conversion at about 5 % a day and 23 C was 1.18 to 1.38 g feed per g gain (Table X, p. 37); at 17 C it was 3.45 at 5 %, 2.12 at 3 % and 3.25 at 1 % (Table XII, p. 40).

## Context

- system: running-water tanks (aquaria), controlled temperature

## Source

- Source ID: `huisman_1974_carp_thesis_wageningen`
- Section: `unknown`
- Source type: `doctoral_thesis`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Doctoral thesis from Wageningen Agricultural University with controlled tank trials; 1970s feed (Trouvit pellets) and running-water aquaria.)
- Confidence: medium. Reason: The 3 % best-conversion level at 23 C agrees with the carp RAS trial of Cordeli et al. 2021 (3 % best for 11-21 g at 23.3 C, FEED_0010). One size class for the geometric optimum.
- Corroboration: corroborated; `huisman_1974_carp_thesis_wageningen`, `cordeli_2021_sci_papers_animal_sci_64_2`
- Certainty (GRADE): moderate; downgraded for imprecision (geometric optimum measured for one size class (about 30 g))
- Rank: not recorded
- Qualifiers: species common_carp, temperature c 17; 23, life stage about 30 g, system type flow-through tanks

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 047: accept FEED_0014
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Species/Common Carp|Common Carp]]
