---
fact_id: "FEED_0010"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "low"
status: "provisional"
source_id: "cordeli_2021_sci_papers_animal_sci_64_2"
source_tier: "tier_2"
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
  - concept/feed-conversion
  - species/common_carp
---

# FEED_0010

> Cordeli et al. (2021) fed common carp juveniles (10.9 g start) in a pilot RAS (0.132 m3 units, about 23.3 C) at 3, 3.9, 4.9 and 6 percent of body weight per day in three meals (09:00, 14:00 and 18:00). The 3 percent group grew best (final 21.4 g, FCR 1.05, SGR 2.05 percent a day) against 18.7-18.9 g and FCR 1.83-2.82 for the higher rations; the authors conclude 'the optimum feeding rate for Cyprinus carpio (with the individual weight ranging from 11 g to 21 g)' 'was around 3% BW day-1'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: pilot recirculating aquaculture

## Source

- Source ID: `cordeli_2021_sci_papers_animal_sci_64_2`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed university journal; small pilot RAS, one size class, 720 fish in triplicate.)
- Confidence: low. Reason: One trial at one size and temperature; conflicts with the FAO experimental guide (FEED_0008). Hama Amin et al. 2018 fed 4 percent at about 23 g (FEED_0011), between the two.
- Corroboration: conflicting; `cordeli_2021_sci_papers_animal_sci_64_2`, `fao_s4314e_feeding_tables_carp_t12`
- Certainty (GRADE): low; downgraded for imprecision (one size class, one temperature)
- Rank: not recorded
- Qualifiers: species common_carp, temperature c 23.3, life stage juvenile 11-21 g, system type recirculating aquaculture

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Species/Common Carp|Common Carp]]
