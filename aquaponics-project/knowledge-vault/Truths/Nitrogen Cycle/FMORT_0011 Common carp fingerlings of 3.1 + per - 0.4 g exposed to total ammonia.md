---
fact_id: "FMORT_0011"
domain: "biology"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "gau_japu_article_4030_carp_nh3"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/nitrogen-cycle
  - topic/fish-growth-feed
  - concept/ammonia-toxicity
  - concept/fish-survival
  - species/common_carp
---

# FMORT_0011

> Common carp fingerlings of 3.1 +/- 0.4 g exposed to total ammonia of 1.25-6.25 mg/L had a 96-hour median lethal concentration of 1.17 mg/L un-ionised ammonia; first deaths came 16 hours after exposure in the highest group, and the maximum sub-lethal concentration was 0.12 mg/L [[Reference/Explainers/Unionized Ammonia NH3|NH3]].

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: laboratory acute toxicity test, aquaria

## Source

- Source ID: `gau_japu_article_4030_carp_nh3`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_3
- Source gate: conditional (University journal; authors, year, pH and temperature are not on the English abstract page.)
- Confidence: low. Reason: Within Boyd's 1.0-3.0 mg/L warmwater band (FMORT_0008) after conversion to NH3-N (1.17 x 14/17 = 0.96).
- Corroboration: corroborated; `gau_japu_article_4030_carp_nh3`, `boyd_2013_gsa_ammonia_toxicity`
- Certainty (GRADE): low; downgraded for imprecision (one test, abstract only), indirectness (unit form inferred)
- Rank: not recorded
- Qualifiers: species common_carp, life stage fingerling

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Common Carp|Common Carp]]
