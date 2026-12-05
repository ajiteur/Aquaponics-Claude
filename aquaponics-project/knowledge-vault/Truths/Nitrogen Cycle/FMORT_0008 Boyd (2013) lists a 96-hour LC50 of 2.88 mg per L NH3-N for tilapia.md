---
fact_id: "FMORT_0008"
domain: "biology"
topic: "Nitrogen Cycle"
type: "range"
confidence: "low"
status: "provisional"
source_id: "boyd_2013_gsa_ammonia_toxicity"
source_tier: "tier_2"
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

# FMORT_0008

> Boyd (2013) lists a 96-hour LC50 of 2.88 mg/L [[Reference/Explainers/Unionized Ammonia NH3|NH3]]-N for tilapia and states that NH3-N LC50s are typically 1.0-3.0 mg/L for warmwater species; safe long-term levels are often taken as 0.05-0.1 times the 96-hour LC50 (0.050-0.150 mg/L NH3-N for warmwater fish at 0.05).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: acute toxicity tests, review

## Source

- Source ID: `boyd_2013_gsa_ammonia_toxicity`
- Section: `unknown`
- Source type: `trade_article_by_researcher`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Expert review in a trade magazine; the tilapia value is a table entry without the test conditions.)
- Confidence: low. Reason: The tilapia LC50 sits inside the warmwater band; a recent juvenile test found 0.86 mg/L ammonia-N (FMORT_0009), so the value is uncertain by about 3 times.
- Corroboration: conflicting; `boyd_2013_gsa_ammonia_toxicity`, `motamedi_tehrani_2025_sci_rep_15_559`
- Certainty (GRADE): low; downgraded for indirectness (no test conditions printed), inconsistency (FMORT_0009 is about 3 times lower)
- Rank: not recorded
- Qualifiers: species tilapia

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
