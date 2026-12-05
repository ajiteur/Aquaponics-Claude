---
fact_id: "FMORT_0009"
domain: "biology"
topic: "Nitrogen Cycle"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "motamedi_tehrani_2025_sci_rep_15_559"
source_tier: "tier_1"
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
  - species/tilapia
---

# FMORT_0009

> In a 96-hour static test (ammonium chloride) on Nile tilapia juveniles of 57.3 +/- 16.7 g, the LC50 of ammonia-N was 1.42, 1.365, 1.187 and 0.86 mg/L at 24, 48, 72 and 96 hours; the paper does not say whether the value is total ammonia or un-ionised ammonia.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: laboratory acute toxicity test

## Source

- Source ID: `motamedi_tehrani_2025_sci_rep_15_559`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed, but the ammonia form and the test pH and temperature are not in the text read.)
- Confidence: low. Reason: If the value is total ammonia-N, the NH3-N LC50 is much lower than 0.86; the model uses 0.86 as the high-deaths end with this warning.
- Corroboration: conflicting; `motamedi_tehrani_2025_sci_rep_15_559`, `boyd_2013_gsa_ammonia_toxicity`
- Certainty (GRADE): low; downgraded for indirectness (ammonia form not stated), inconsistency (FMORT_0008 is about 3 times higher)
- Rank: not recorded
- Qualifiers: species tilapia, life stage juvenile

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
