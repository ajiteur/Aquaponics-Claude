---
fact_id: "FISH_0018"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "ani_2022_aquac_fish"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - topic/published-systems
  - concept/fish-production-density
  - concept/dissolved-oxygen-needs
  - species/tilapia
---

# FISH_0018

> In a tilapia and lettuce aquaponic system (56 days), monosex Nile tilapia stocked at 150, 300 and 450 fish/m3 reached 42.6, 32.0 and 25.2 g, and water quality (DO 3.83 to 5.35 mg/L over the trial) fell as density rose.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia, monosex
- system: aquaponics with lettuce at 16 plants/m2, five replicates

## Source

- Source ID: `ani_2022_aquac_fish`
- Section: `Abstract`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Aquaculture and Fisheries, replicated aquaponic trial.)
- Confidence: medium. Reason: Abstract only; per-density DO, start size and feeding not printed there. Same pattern as Hadjeb 2026 (aquaponics, 1.5 to 4.5 kg/m3), so growth loss at low densities in small aquaponic units is corroborated, but its cause is not separated from water quality.
- Corroboration: corroborated; `ani_2022_aquac_fish`, `hadjeb_2026_annals_arid_zone`
- Certainty (GRADE): moderate; downgraded for imprecision (abstract only), indirectness (density and water quality confounded)
- Rank: not recorded
- Qualifiers: species Nile tilapia, system type aquaponics

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Published Systems/Published Systems|Published Systems]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Species/Tilapia|Tilapia]]
