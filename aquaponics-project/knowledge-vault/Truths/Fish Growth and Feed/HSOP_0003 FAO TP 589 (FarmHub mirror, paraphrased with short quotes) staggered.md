---
fact_id: "HSOP_0003"
domain: "operations"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/harvest_stocking_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - concept/fish-life-stages
  - species/tilapia
---

# HSOP_0003

> FAO TP 589 (FarmHub mirror, paraphrased with short quotes): staggered stocking keeps 'three age classes, or cohorts, within the same tank'. In its example, about 30 fingerlings of about 50 g are stocked and the mature fish (about 500 g) are harvested and restocked about every three months, so the tank's total fish mass stays between about 10 and 25 kg (mean 17 kg). In a progressive-harvest example, fish are taken out over the season so total biomass stays below 20 kg/m3. With mixed-sex tilapia, harvest the females first, because they breed from about five months.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics, one fish tank

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `un_agency_technical_paper`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO TP 589 is Tier 1, but it was read on a mirror, and the tool gave paraphrase for most of the section, not word-for-word text.)
- Confidence: medium. Reason: SRAC 454 describes the same multi-cohort method as sequential rearing (HSOP_0001). The time to 500 g came back inconsistent from the mirror read (months against weeks), so it is not used.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `srac_454_rakocy_masser_losordo_aquaponics`
- Certainty (GRADE): moderate; downgraded for indirectness (read through a mirror, partly paraphrased)
- Rank: not recorded
- Qualifiers: species tilapia, system type small-scale aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Life Stages and Tank Moves|Fish Life Stages and Tank Moves]]
- [[Species/Tilapia|Tilapia]]
