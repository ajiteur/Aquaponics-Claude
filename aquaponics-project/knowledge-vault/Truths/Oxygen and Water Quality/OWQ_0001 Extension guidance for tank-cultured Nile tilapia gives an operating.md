---
fact_id: "OWQ_0001"
domain: "water_quality"
topic: "Oxygen and Water Quality"
type: "parameter"
confidence: "high"
status: "accepted"
source_id: "srac_282"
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
  - species/tilapia
---

# OWQ_0001

> Extension guidance for tank-cultured Nile tilapia gives an operating dissolved oxygen range of 5.0-7.5 mg/L; chronic DO below 3.5 mg/L reduces growth and feed conversion, and fish survive under 10 minutes at 0.8 mg/L.

## Context

- system: tank or RAS culture

## Source

- Source ID: `srac_282`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Official extension fact sheet (SRAC), Tier 1.)
- Confidence: high. Reason: Extension range agrees with Tran-Duy 2008 (intake higher at 5.6 than 3.0 mg/L), Tsadik & Kutty 1987 and SRAC 453 (5-6 mg/L for warm-water RAS). DO context only, not fish safety.
- Corroboration: corroborated; `srac_282`, `tran_duy_2008_aquaculture_275_152`, `tsadik_kutty_1987_fao_arac_87_wp_10`, `srac_453`
- Certainty (GRADE): high
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, system type tank_ras

## Approval

- Accepted. Approved by Ajit on 2026-12-02.
- Scope: Approval Batch 013 C1: accepted as a truth
- Record: Approval Batch 013, approved as recommended (project chat 2026-12-02 16:53 Europe/Amsterdam)

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Species/Tilapia|Tilapia]]
