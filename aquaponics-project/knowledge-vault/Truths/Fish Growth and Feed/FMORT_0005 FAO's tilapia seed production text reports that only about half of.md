---
fact_id: "FMORT_0005"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "fao_ac182e_tilapia_seed_production"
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
  - species/tilapia
---

# FMORT_0005

> FAO's tilapia seed production text reports that only about half of the fry survived a 28-29 day hormone sex-reversal treatment in Israel (losses from crowding and ectoparasites), that mortality in first-stage fry ponds in Cote d'Ivoire was at least 50 percent (cannibalism and frogs), and that fingerlings (about 14 g) held in cages for one year had 12.93 percent mortality.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: hatchery and fry/fingerling rearing, ponds, tanks and cages

## Source

- Source ID: `fao_ac182e_tilapia_seed_production`
- Section: `unknown`
- Source type: `official_technical_document`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO technical text; author and year are not printed on the page.)
- Confidence: low. Reason: Case reports from the 1980s-90s; shows that fry losses are far higher than grow-out losses, which is why the model starts its nursery at 1 g.
- Corroboration: single_source; `fao_ac182e_tilapia_seed_production`
- Certainty (GRADE): low; downgraded for indirectness (ponds and cages, old cases)
- Rank: not recorded
- Qualifiers: species tilapia, life stage fry

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
