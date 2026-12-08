---
fact_id: "BFS_0009"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "measurement"
confidence: "high"
status: "provisional"
source_id: "nowka_daims_spieck_2015_aem"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
  - concept/nitrite-nitrate-limits
---

# BFS_0009

> Nowka, Daims and Spieck (2015, Appl Environ Microbiol 81:745-753), pure cultures of nitrite oxidisers: nitrite half-saturation Km 9 +/- 3 uM for 'Ca. Nitrospira defluvii' and N. moscoviensis and 27 +/- 11 uM for Nitrospira strain BS10, against 49-544 uM for Nitrobacter; generation times 32-37 h for Nitrospira and 13-43 h for Nitrobacter.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: pure cultures
- phase: kinetics

## Source

- Source ID: `nowka_daims_spieck_2015_aem`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed, open full text with tables.)
- Confidence: high. Reason: Measured values. 9-27 uM = 0.13-0.38 mg N/L. That Nitrospira, not Nitrobacter, dominates aquaculture biofilters is general knowledge in the field and not checked here.
- Corroboration: single_source; `nowka_daims_spieck_2015_aem`
- Certainty (GRADE): high
- Rank: not recorded
- Qualifiers: system type laboratory culture

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
- [[Concepts/Nitrite and Nitrate Limits|Nitrite and Nitrate Limits]]
