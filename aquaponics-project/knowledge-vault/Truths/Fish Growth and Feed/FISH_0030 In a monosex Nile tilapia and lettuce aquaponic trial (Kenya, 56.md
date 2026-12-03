---
fact_id: "FISH_0030"
domain: "biology"
topic: "Fish Growth and Feed"
type: "observation"
confidence: "medium"
status: "provisional"
source_id: "ani_2022_aquac_fish"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - topic/published-systems
  - concept/fish-production-density
  - species/tilapia
---

# FISH_0030

> In a monosex Nile tilapia and lettuce aquaponic trial (Kenya, 56 days) at 150, 300 and 450 fish/m3, fish ended at 42.6, 32.0 and 25.2 g while water quality stayed at DO 3.83 to 5.35 mg/L, pH 7.44 to 7.6, [[Reference/Explainers/TAN|TAN]] 0.014 to 0.032 mg/L, nitrite 0.01 to 0.08 mg/L and nitrate 1.11 to 1.34 mg/L.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia (monosex)
- system: aquaponics with lettuce, Kenya

## Source

- Source ID: `ani_2022_aquac_fish`
- Section: `abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Aquaculture and Fisheries (Elsevier), five replicates per density.)
- Confidence: medium. Reason: Abstract only; ranges, not per-treatment values; fish size and ration not in the abstract.
- Corroboration: corroborated; `ani_2022_aquac_fish`, `hadjeb_2026_annals_arid_zone`
- Certainty (GRADE): moderate; downgraded for indirectness (abstract ranges only)
- Rank: not recorded
- Qualifiers: species Nile tilapia, life stage juvenile, system type aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Published Systems/Published Systems|Published Systems]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
