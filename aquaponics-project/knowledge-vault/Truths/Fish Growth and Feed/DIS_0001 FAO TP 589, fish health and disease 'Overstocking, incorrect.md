---
fact_id: "DIS_0001"
domain: "fish"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_somerville_2014"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/disease_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - fish
  - candidate
  - topic/fish-growth-feed
  - concept/fish-diseases
  - concept/fish-survival
---

# DIS_0001

> FAO TP 589, fish health and disease: 'Overstocking, incorrect temperatures or pH, low DO and inappropriate feeding all cause stress'; 'Prevention is by far the best way to prevent disease in fish'; 'Antibacterial chemicals should never be added to an aquaponic unit', because antibacterial and antiparasite treatments harm the biofilter and the plants; sick fish go to 'a separate tank, sometimes called a quarantine or hospital tank'; a first salt bath of '1 kg of salt per 100 litres of water' for 20-30 minutes, then 1-2 g of salt per litre for 5-7 days in a second isolation tank, and salt water is not returned to the unit because it harms plants; new fish are quarantined 'in an isolation tank for 45 days'; 'In bad white-spot infections, all fish may need to be removed from the main aquaponic system', and treated for at least a week so the free parasites die without hosts.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics

## Source

- Source ID: `fao_tp589_somerville_2014`
- Section: `unknown`
- Source type: `official_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO Technical Paper (Tier 1); read from the FarmHub reproduction, quotes as returned by the web-fetch tool. Not yet checked against the FAO PDF pages.)
- Confidence: medium. Reason: Corroborated on the core rule (treat in a separate tank, no medicine in the unit) by Pattillo (DIS_0018) and on quarantine length by UF/IFAS FA213 (30 days, FFP_0009) and WOAH KHV (4 weeks to 2 months, DIS_0008). Medium because it was read from a mirror.
- Corroboration: corroborated; `fao_tp589_somerville_2014`, `pattillo_isu_aquaponics_pest`, `ufifas_fa213_tilv`, `woah_aquatic_manual_khv`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: system type aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Diseases and Parasites|Fish Diseases and Parasites]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
