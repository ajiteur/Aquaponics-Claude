---
fact_id: "FISH_0028"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "metwaly_2025_fish_physiol_biochem"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-production-density
  - species/tilapia
---

# FISH_0028

> In clean water (96 L aquaria, 50 percent daily exchange, DO 6 to 7 mg/L, 3 percent body weight ration, 74 days), 25 g Nile tilapia grew more slowly as fish per aquarium rose: SGR 0.97, 0.87, 0.74 and 0.64 percent a day and final weight 45.0, 42.5, 39.1 and 36.7 g at 10, 15, 20 and 25 fish (about 2.6 to 6.5 kg/m3 at the start).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- system: 96 L aquaria

## Source

- Source ID: `metwaly_2025_fish_physiol_biochem`
- Section: `Table 8`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed, full text read; small aquaria, one trial.)
- Confidence: low. Reason: Clean-water design rules out ammonia and DO, so it supports a small-tank density effect; conflicts with El-Cafsi 2013 tanks, where crowding showed only at tens of kg/m3. Same paper's ammonia arm has measurement doubts.
- Corroboration: conflicting; `metwaly_2025_fish_physiol_biochem`, `hadjeb_2026_annals_arid_zone`, `ani_2022_aquac_fish`, `el_cafsi_2013_animal`
- Certainty (GRADE): low; downgraded for imprecision (one small trial), indirectness (aquaria, not production tanks)
- Rank: not recorded
- Qualifiers: species Nile tilapia, life stage juvenile, temperature c 26, system type aquarium

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Species/Tilapia|Tilapia]]
