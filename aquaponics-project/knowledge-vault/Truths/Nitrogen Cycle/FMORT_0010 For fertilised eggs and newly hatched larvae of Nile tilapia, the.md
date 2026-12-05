---
fact_id: "FMORT_0010"
domain: "biology"
topic: "Nitrogen Cycle"
type: "range"
confidence: "low"
status: "provisional"
source_id: "el_greisy_2016_ejar_42_215"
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
  - concept/ammonia-toxicity
  - species/tilapia
---

# FMORT_0010

> For fertilised eggs and newly hatched larvae of Nile tilapia, the lethal dose of un-ionised ammonia ranged from 0.06 to 1.5 mg/L [[Reference/Explainers/Unionized Ammonia NH3|NH3]]-N and the 96-hour LC50 was 0.8 mg/L.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: hatchery, eggs and larvae

## Source

- Source ID: `el_greisy_2016_ejar_42_215`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed; abstract read only.)
- Confidence: low. Reason: Larval stage only; the engine starts fish at 1 g, so this value is kept as context, not used.
- Corroboration: single_source; `el_greisy_2016_ejar_42_215`
- Certainty (GRADE): low; downgraded for indirectness (eggs and larvae), imprecision (abstract only)
- Rank: not recorded
- Qualifiers: species tilapia, life stage larva

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Species/Tilapia|Tilapia]]
