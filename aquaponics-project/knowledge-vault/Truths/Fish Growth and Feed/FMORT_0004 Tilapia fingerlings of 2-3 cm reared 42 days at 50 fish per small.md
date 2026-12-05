---
fact_id: "FMORT_0004"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "suryadi_2019_wnofns_27_85"
source_tier: "tier_3"
source_gate: "conditional"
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

# FMORT_0004

> Tilapia fingerlings of 2-3 cm reared 42 days at 50 fish per small circular tank had 92 percent survival with a current-generating design, 86.5 percent with a second design and 52 percent in the still-water control.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: nursery, 30 cm circular tanks (reused buckets), Indonesia

## Source

- Source ID: `suryadi_2019_wnofns_27_85`
- Section: `unknown`
- Source type: `journal_article`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Small trial in a low-impact journal; the text gives both 42 and 45 days.)
- Confidence: low. Reason: The only tank nursery survival found for tilapia; tiny tanks and one site. Common carp RAS nursery survival of 80 percent (CARP_0004) is of the same order but another species.
- Corroboration: single_source; `suryadi_2019_wnofns_27_85`
- Certainty (GRADE): very low; downgraded for imprecision (one small trial), indirectness (bucket-size tanks), risk_of_bias (duration printed two ways)
- Rank: not recorded
- Qualifiers: species tilapia, life stage fingerling

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
