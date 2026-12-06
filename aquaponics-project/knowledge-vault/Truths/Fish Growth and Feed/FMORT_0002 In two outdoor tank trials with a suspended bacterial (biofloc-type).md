---
fact_id: "FMORT_0002"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "rakocy_ista6_tank_biofloc"
source_tier: "tier_2"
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
  - species/tilapia
---

# FMORT_0002

> In two outdoor tank trials with a suspended bacterial (biofloc-type) treatment process, tilapia survival was 78.9 percent (20 fish/m3, 175 days) and 81.0 percent (25 fish/m3, 201 days); the authors attribute the low survival to heron predation early in the cycle and call for bird protection.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: outdoor tank culture, suspended bacterial treatment, St Croix

## Source

- Source ID: `rakocy_ista6_tank_biofloc`
- Section: `unknown`
- Source type: `conference_proceedings`

## Reliability

- Source tier: tier_2
- Source gate: trusted (System operator's trial records, quoted.)
- Confidence: medium. Reason: Measured, but the losses came from birds, a cause that a covered tank removes; it shows what open tanks can lose, not a background rate.
- Corroboration: single_source; `rakocy_ista6_tank_biofloc`
- Certainty (GRADE): low; downgraded for indirectness (predation, not tank biology), imprecision (two trials)
- Rank: not recorded
- Qualifiers: species tilapia, system type tank_biofloc

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
