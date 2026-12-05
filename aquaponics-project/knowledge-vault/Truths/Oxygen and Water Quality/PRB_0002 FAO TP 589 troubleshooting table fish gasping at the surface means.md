---
fact_id: "PRB_0002"
domain: "operations"
topic: "Oxygen and Water Quality"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_somerville_2014_farmhub"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/operating_problem_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/oxygen-water-quality
  - topic/fish-growth-feed
  - concept/dissolved-oxygen-needs
  - concept/fish-feeding-ration
---

# PRB_0002

> FAO TP 589 troubleshooting table: fish gasping at the surface means oxygen is too low; check power, the pump, the bell siphon and the air pumps, cover tanks to limit temperature rise, and add aeration. Low dissolved oxygen, including from accidental leaks, is called 'the number one killer in aquaponic units'. Fish not eating: possible causes are low oxygen, high ammonia or nitrite, abnormal pH or disease; test ammonia, pH, nitrite and nitrate, then find and fix the stressor. Pooled water or a low water level means a leak: repair it, use a standpipe so the fish tank cannot drain, and top up.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014_farmhub`
- Section: `unknown`
- Source type: `official_manual`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO Fisheries and Aquaculture Technical Paper 589 (Somerville et al. 2014), read through the FarmHub reproduction ('reproduced with permission') because the FAO host is blocked from the cloud container; wording not checked line by line against the FAO PDF.)
- Confidence: medium. Reason: FAO manual; the appetite-as-warning sign agrees with NCRAC 114 (FEED_0002) and FAO's own fish management section (FEED_0005).
- Corroboration: corroborated; `fao_tp589_somerville_2014_farmhub`, `ncrac_114_riche_garling_2003`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (read through a reproduction, not the FAO PDF)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
