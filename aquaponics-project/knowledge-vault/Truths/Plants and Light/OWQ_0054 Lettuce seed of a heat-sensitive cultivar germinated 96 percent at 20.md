---
fact_id: "OWQ_0054"
domain: "water_quality"
topic: "Plants and Light"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "nascimento_2003_sci_agric_60_477"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-02"
tags:
  - truth
  - water_quality
  - accepted
  - topic/plants-light
  - concept/warm-water-lettuce
  - species/lettuce
---

# OWQ_0054

> Lettuce seed of a heat-sensitive cultivar germinated 96 percent at 20 C but 40 percent at 25 C and 0 percent at 30 C and above in the dark; soaking 16 hours at 20 C before 35 C gave 97 percent, and seed primed 3 days at 15 C (PEG, -1.2 MPa) germinated 100 percent at 35 C against 4 percent unprimed.

## Context

- system: germination tests in the laboratory, cultivar Dark Green Boston

## Source

- Source ID: `nascimento_2003_sci_agric_60_477`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed (Tier 1), with a university extension page (Tier 1) agreeing.)
- Confidence: medium. Reason: UF/IFAS extension independently says lettuce goes thermodormant above 25 C and that priming prevents it, but gives no numbers; one cultivar only, and some table values were hard to read in the PDF.
- Corroboration: corroborated; `nascimento_2003_sci_agric_60_477`, `ufifas_propg_thermodormancy`
- Certainty (GRADE): moderate; downgraded for indirectness (one heat-sensitive cultivar; others differ)
- Rank: not recorded
- Qualifiers: species Lactuca sativa, temperature c 20-35, life stage seed

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 015 A1: accepted as a truth
- Record: Approval Batch 015, approved as recommended (project chat 2026-12-02 23:14 Europe/Amsterdam)

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Lettuce in Warm Water|Lettuce in Warm Water]]
- [[Species/Lettuce|Lettuce]]
