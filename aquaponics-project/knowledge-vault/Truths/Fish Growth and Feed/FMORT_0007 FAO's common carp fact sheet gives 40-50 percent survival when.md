---
fact_id: "FMORT_0007"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "fao_casip_common_carp"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-survival
  - species/common_carp
---

# FMORT_0007

> FAO's common carp fact sheet gives 40-50 percent survival when 50,000-70,000 nursed fry/ha are grown to large fingerlings in semi-intensive warm-climate ponds, and 25-30 percent when ponds are stocked with 400,000 small (15 mm) nursed fry.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: semi-intensive ponds

## Source

- Source ID: `fao_casip_common_carp`
- Section: `unknown`
- Source type: `official_species_profile`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official species fact sheet, quoted.)
- Confidence: medium. Reason: Pond values; tanks without predators keep far more fish (80 percent in the RAS nursery, FMORT_0006), so the model does not use them.
- Corroboration: single_source; `fao_casip_common_carp`
- Certainty (GRADE): low; downgraded for indirectness (ponds, not tanks)
- Rank: not recorded
- Qualifiers: species common_carp, life stage fingerling

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Common Carp|Common Carp]]
