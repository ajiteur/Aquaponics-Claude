---
fact_id: "OWQ_0002"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "tran_duy_2011_aquac_res_43_730"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/oxygen_water_quality_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-02"
tags:
  - truth
  - water_quality
  - accepted
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/dissolved-oxygen-needs
  - concept/fish-feeding-ration
  - species/tilapia
---

# OWQ_0002

> Nile tilapia feed intake keeps rising with dissolved oxygen up to an incipient level of about 5.5 mg/L in fish over 200 g; at about 3.0 versus 5.6 mg/L, 21 g and 147 g fish ate and grew less, and larger fish were more oxygen-limited.

## Context

- system: tank trials, satiation feeding

## Source

- Source ID: `tran_duy_2011_aquac_res_43_730`
- Section: `unknown`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed trials (Tier 1).)
- Confidence: medium. Reason: Two Wageningen trials agree; read from abstracts and the WUR record, temperature not on the pages read. A satiation-intake endpoint, a context split with SRAC's 3.5 mg/L chronic limit.
- Corroboration: corroborated; `tran_duy_2011_aquac_res_43_730`, `tran_duy_2008_aquaculture_275_152`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read from abstract, summary or secondary citation, full methods not checked)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, life stage over 200 g (2011); 21 and 147 g (2008)

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 013 C1: accepted as a truth
- Record: Approval Batch 013, approved as recommended (project chat 2026-12-02 16:53 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Species/Tilapia|Tilapia]]
