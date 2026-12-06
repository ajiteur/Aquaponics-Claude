---
fact_id: "FEED_0008"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_s4314e_feeding_tables_carp_t12"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - concept/fish-temperature-response
  - species/common_carp
---

# FEED_0008

> An FAO feeding-tables appendix gives an 'Experimental Feeding Guide For Carp' (A. Coche, pers. comm.) as percent of body weight per day by fish weight (g) and water temperature: below 17 C: 6, 5, 4, 3, 2, 1.5; 17-20 C: 7, 6, 5, 4, 3, 2; 20-23 C: 9, 7, 6, 5, 4, 3; 23-26 C: 12, 10, 8, 6, 5, 4; above 26 C: 19, 12, 11, 8, 6, 5, for weight classes read as '>5' (taken as under 5 g), 5-20, 20-50, 50-100, 100-300 and 300-1,000 g. The table also lists pellet sizes of 1.5 to 5 mm.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: carp culture, context not stated

## Source

- Source ID: `fao_s4314e_feeding_tables_carp_t12`
- Section: `unknown`
- Source type: `official_reference_table`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO document, but the table's own source is a personal communication marked 'experimental'; the first weight class label is read as a typo for under 5 g.)
- Confidence: medium. Reason: Raised from low to medium by Approval Batch 047 A10: Huisman 1974 tank trials (FEED_0013) match the table as a production-optimal ration. The RAS trial (FEED_0010) gives the feed-efficient ration, a context split (UQ-025), not a conflict. Earlier reason: Single table; it conflicts with a carp RAS trial at 23 C where 3 percent beat 3.9-6 percent (FEED_0010) while the table gives 8-10 percent at that size and temperature. Used as an upper bound of appetite, not as an offered ration.
- Corroboration: corroborated; `fao_s4314e_feeding_tables_carp_t12`, `cordeli_2021_sci_papers_animal_sci_64_2`, `huisman_1974_carp_thesis_wageningen`
- Certainty (GRADE): low; downgraded for risk_of_bias (personal communication, marked experimental), inconsistency (conflicts with a RAS ration trial)
- Rank: not recorded
- Qualifiers: species common_carp

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Common Carp|Common Carp]]
