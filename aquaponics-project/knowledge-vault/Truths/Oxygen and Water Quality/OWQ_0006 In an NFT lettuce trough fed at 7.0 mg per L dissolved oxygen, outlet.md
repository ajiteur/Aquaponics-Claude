---
fact_id: "OWQ_0006"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "stoica_2022_scientific_papers_horticulture"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/oxygen-water-quality
  - topic/components-design
  - concept/dissolved-oxygen-needs
  - species/lettuce
---

# OWQ_0006

> In an NFT lettuce trough fed at 7.0 mg/L dissolved oxygen, outlet DO fell to 4.10 mg/L at 1.0 L/min and to 5.08, 5.20 and 5.80 mg/L at 2.0, 2.5 and 3.0 L/min.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: NFT

## Source

- Source ID: `stoica_2022_scientific_papers_horticulture`
- Section: `unknown`
- Source type: `peer_reviewed_journal_regional`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Regional peer-reviewed journal, treated as Tier 2.)
- Confidence: low. Reason: One small regional study; shows DO falls along an NFT channel, no growth endpoint.
- Corroboration: single_source; `stoica_2022_scientific_papers_horticulture`
- Certainty (GRADE): low; downgraded for inconsistency (single source, consistency not checkable)
- Rank: not recorded
- Qualifiers: species Lactuca sativa, system type nft

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Species/Lettuce|Lettuce]]
