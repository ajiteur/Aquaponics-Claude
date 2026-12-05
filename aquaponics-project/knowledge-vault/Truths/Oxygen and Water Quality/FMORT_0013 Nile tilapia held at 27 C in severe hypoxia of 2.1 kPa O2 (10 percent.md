---
fact_id: "FMORT_0013"
domain: "biology"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "bergstedt_2021_cbp_a_257_110956"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_mortality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/oxygen-water-quality
  - concept/dissolved-oxygen-needs
  - concept/fish-survival
  - species/tilapia
---

# FMORT_0013

> Nile tilapia held at 27 C in severe hypoxia of 2.1 kPa O2 (10 percent air saturation) for 2 to 24 hours survived by lowering their metabolism; loss of equilibrium did not occur until conditions became near-anoxic.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: laboratory respirometry

## Source

- Source ID: `bergstedt_2021_cbp_a_257_110956`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed; abstract read.)
- Confidence: medium. Reason: Agrees with SRAC 282 that tilapia survive short spells near 0.8 mg/L (OWQ_0001); gives no lethal concentration or death share, so the model keeps 0.8 mg/L.
- Corroboration: corroborated; `bergstedt_2021_cbp_a_257_110956`, `srac_282`
- Certainty (GRADE): moderate; downgraded for indirectness (laboratory hypoxia, no death count)
- Rank: not recorded
- Qualifiers: species tilapia, temperature c 27

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
- [[Species/Tilapia|Tilapia]]
