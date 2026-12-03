---
fact_id: "FISH_0029"
domain: "biology"
topic: "Fish Growth and Feed"
type: "observation"
confidence: "medium"
status: "accepted"
source_id: "hadjeb_2026_annals_arid_zone"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - biology
  - accepted
  - topic/fish-growth-feed
  - topic/published-systems
  - concept/fish-production-density
  - concept/ammonia-toxicity
  - species/tilapia
---

# FISH_0029

> In a tilapia and lettuce NFT aquaponic trial (800 L fish tanks, 28 to 30 C, 56 days), measured fish-tank water quality at 1.5, 3.0 and 4.5 kg/m3 was: [[Reference/Explainers/TAN|TAN]] 0.034, 0.036 and 0.037 mg/L; nitrite 0.011, 0.038 and 0.075 mg/L; nitrate 1.15, 1.18 and 1.35 mg/L; pH 7.80, 7.35 and 6.75; DO 5.6, 4.7 and 3.95 mg/L; while fish ended at 57.2, 36.1 and 29.0 g.

## Context

- species: Nile tilapia
- system: coupled NFT aquaponics, Biskra, Algeria, greenhouse

## Source

- Source ID: `hadjeb_2026_annals_arid_zone`
- Section: `Tables 1 and 2`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed regional journal (ICAR); small replicated trial; weekly photometer readings.)
- Confidence: medium. Reason: Read from the open-access PDF via an extract. Ammonia and nitrite are far below harmful levels, so they do not explain the growth loss; nitrate this low is odd for a fed system, so the readings carry some doubt.
- Corroboration: corroborated; `hadjeb_2026_annals_arid_zone`, `ani_2022_aquac_fish`
- Certainty (GRADE): moderate; downgraded for risk_of_bias (internal inconsistencies in fish count and SGR)
- Rank: not recorded
- Qualifiers: species Nile tilapia, life stage juvenile, temperature c 28-30, system type aquaponics NFT

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 021 B6: accepted as a truth
- Record: Approval Batch 021, approved as recommended (project chat 2026-12-03 04:34 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Published Systems/Published Systems|Published Systems]]
- [[Concepts/Fish Production per Tank Volume|Fish Production per Tank Volume]]
- [[Concepts/Ammonia Toxicity (NH3 and TAN)|Ammonia Toxicity (NH3 and TAN)]]
- [[Species/Tilapia|Tilapia]]
