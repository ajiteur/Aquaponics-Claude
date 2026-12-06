---
fact_id: "FEED_0013"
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
  - concept/fish-temperature-response
  - species/common_carp
---

# FEED_0013

> Huisman (1974) grew common carp in running-water tanks and gives the feeding level 'voor visteelt optimale' (optimal for fish farming) at 23 C as: 1.5 to 7.5 g: 10 %; 7.5 to 17 g: 8 %; 30 to 100 g: 5 %; 100 to 1,000 g: 4 % of body weight per day (p. 45). For 30-100 g fish he concludes that 'een voedering van 5% van het lichaamsgewicht bij 23 C en van 3 % bij 17 C een voor visteelt optimale voedergift is' (p. 45).

## Context

- system: running-water tanks (aquaria), controlled temperature

## Source

- Source ID: `huisman_1974_carp_thesis_wageningen`
- Section: `unknown`
- Source type: `doctoral_thesis`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Doctoral thesis from Wageningen Agricultural University with controlled tank trials; 1970s feed (Trouvit pellets) and running-water aquaria.)
- Confidence: medium. Reason: Controlled multi-size tank trials. At 23-26 C the FAO experimental table (FEED_0008) gives 12, 10, 8, 6, 5 and 4 % for the same size range, within 2 points of these levels; the 17 C level of 3 % for 30-100 g lies inside the FAO cool rows (3-5 %). No temperatures above 23 C were tested.
- Corroboration: corroborated; `huisman_1974_carp_thesis_wageningen`, `fao_s4314e_feeding_tables_carp_t12`
- Certainty (GRADE): moderate; downgraded for indirectness (1970s feed and flow-through aquaria, not aquaponics; two temperatures only)
- Rank: not recorded
- Qualifiers: species common_carp, temperature c 17; 23, life stage 1.5-1,000 g, system type flow-through tanks

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 047: accept FEED_0013
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Common Carp|Common Carp]]
