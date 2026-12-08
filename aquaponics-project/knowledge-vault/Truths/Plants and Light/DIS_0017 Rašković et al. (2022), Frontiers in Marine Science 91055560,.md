---
fact_id: "DIS_0017"
domain: "operations"
topic: "Plants and Light"
type: "measurement"
confidence: "medium"
status: "provisional"
source_id: "raskovic_2022_insecticides_aquaponics"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/disease_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/plants-light
  - topic/fish-growth-feed
  - concept/plant-pests-diseases
  - concept/fish-diseases
  - species/tilapia
---

# DIS_0017

> Rašković et al. (2022), Frontiers in Marine Science 9:1055560, 'Botanical and microbial insecticides application in aquaponics - is there a risk for biofilter bacteria and fish?': pyrethrum, azadirachtin (neem) and spinosad were sprayed on plants in aquaponics; pyrethrum and spinosad were barely found in the water, and 'The results indicate a safe use of pyrethrum and spinosad in aquaponics setup'; azadirachtin reached the water, 'reduced nitrifying bacteria but not enough to stop [[Reference/Explainers/Nitrification|nitrification]]', and in Nile tilapia caused liver lipid peroxidation and fewer white blood cells even at the lowest level, so 'azadirachtin has to be used with care, especially in coupled aquaponics systems.'

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: coupled aquaponics, experimental

## Source

- Source ID: `raskovic_2022_insecticides_aquaponics`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed open-access article (Tier 2), quoted.)
- Confidence: medium. Reason: The only aquaponics trial found. It conflicts with KSU (DIS_0018), which lists neem as permitted and gives pyrethrum as an example of a poor choice: see UQ-026. Pyrethrum and spinosad were not tested on fish directly.
- Corroboration: conflicting; `raskovic_2022_insecticides_aquaponics`, `ksu_aquaponics_production_manual_2021`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: species tilapia, system type aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Plant Pests and Diseases|Plant Pests and Diseases]]
- [[Concepts/Fish Diseases and Parasites|Fish Diseases and Parasites]]
- [[Species/Tilapia|Tilapia]]
