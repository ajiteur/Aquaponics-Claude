---
fact_id: "FISH_0010"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "fao_w5268e_annex3"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - concept/fish-temperature-response
  - species/tilapia
---

# FISH_0010

> In the FAO bioenergetic growth model for Nile tilapia, growth is food assimilated for growth (b(1 - a) = 0.7108 x 0.9441) minus fasting catabolism; temperature scales food consumption and catabolism (catabolism rises by exp(0.0288 per C)), not the conversion terms b and a.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- system: fertilised and fed earthen ponds (Honduras), model calibration

## Source

- Source ID: `fao_w5268e_annex3`
- Section: `Annex 3, Table A3.1, Eq. A3.5-A3.6`
- Source type: `fao_technical_paper`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO technical paper; model by Bolte, Nath and Ernst 1995.)
- Confidence: medium. Reason: Published model parameters read from the FAO page (equation images unreadable, terms quoted in text). Pond-calibrated; the structure (temperature on intake and upkeep) agrees with Mirea 2013 and Hamed 2024 on conversion, but Workagegn 2014 and Azaza 2008 disagree.
- Corroboration: conflicting; `fao_w5268e_annex3`, `mirea_2013`, `hamed_2024_bmc_vet_res`, `workagegn_2014`, `azaza_2008`
- Certainty (GRADE): moderate; downgraded for inconsistency (sources disagree)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Species/Tilapia|Tilapia]]
