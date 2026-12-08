---
fact_id: "DIS_0014"
domain: "plants"
topic: "Plants and Light"
type: "measurement"
confidence: "medium"
status: "accepted"
source_id: "moosavinezhad_meng_2025_tipburn"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/disease_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - plants
  - accepted
  - topic/plants-light
  - concept/plant-pests-diseases
  - concept/warm-water-lettuce
  - species/lettuce
---

# DIS_0014

> Moosavi-Nezhad and Meng (2025), Frontiers in Plant Science, greenhouse hydroponic lettuce 'Rex': tipburn's 'underlying cause is localized calcium deficiency in the actively growing region'; calcium movement is 'largely dependent on transpiration', and 'young, enclosed leaves' are most at risk; without fans tipburn reached a rating of 5.0 with 39 % of leaves affected at 28 days after transplant, while 'VAFs consistently minimized tipburn (by up to 100%)', with '≤7% burnt leaves in the central enclosed head'; a calcium-mobilizing biostimulant 'provided comparable tipburn mitigation' without a yield penalty.

## Context

- system: greenhouse hydroponic lettuce

## Source

- Source ID: `moosavinezhad_meng_2025_tipburn`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed open-access article (Tier 2), quoted.)
- Confidence: medium. Reason: Cornell CEA (in the in-repo greenhouse climate report) gives the same cause: a humid head blocks airflow, cuts transpiration and calcium supply. One cultivar, one greenhouse; aquaponic water often has low calcium, which may raise the risk (not measured here).
- Corroboration: corroborated; `moosavinezhad_meng_2025_tipburn`, `layer1_greenhouse_climate_disease_corroboration_report`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: species lettuce, system type hydroponic

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 053 A14: accept DIS_0014
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Plant Pests and Diseases|Plant Pests and Diseases]]
- [[Concepts/Lettuce in Warm Water|Lettuce in Warm Water]]
- [[Species/Lettuce|Lettuce]]
