---
fact_id: "GM_0010"
domain: "fish_feed"
topic: "Fish Growth and Feed"
type: "finding"
confidence: "low"
status: "provisional"
source_id: "munguti_2024_sar_13_40"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/growing_methods_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - fish_feed
  - candidate
  - topic/fish-growth-feed
  - topic/costs-economics
  - concept/fish-feeding-ration
  - concept/growing-methods
  - species/tilapia
---

# GM_0010

> In tilapia feeding trials, replacing 25-75% of fishmeal protein with black soldier fly larvae meal (26 weeks, cages, Kenya) and replacing up to 75% of a commercial feed with BSF larvae meal (42 days, tanks, Sri Lanka) gave no significant difference in growth from the control, while 100% replacement of the commercial feed reduced growth; the Sri Lanka study calculated a feed cost saving of LKR 150 per kg at 75% substitution (commercial feed LKR 600/kg, BSF meal LKR 400/kg).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: cage and tank culture

## Source

- Source ID: `munguti_2024_sar_13_40`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Peer-reviewed but lower-tier journals; small trials.)
- Confidence: low. Reason: Two independent trials agree on 50-75% replacement without growth loss; the Sri Lanka trial is very small (8 tanks) and its cost saving is calculated, not measured. Prices are Sri Lankan and do not transfer to other markets.
- Corroboration: corroborated; `munguti_2024_sar_13_40`, `safrana_2025_ejabf_29_191`
- Certainty (GRADE): low; downgraded for imprecision (small trials), indirectness (not in aquaponics; local prices)
- Rank: not recorded
- Qualifiers: species Oreochromis niloticus, system type cage_and_tank

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Truths/Costs and Economics/Costs and Economics|Costs and Economics]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]
- [[Species/Tilapia|Tilapia]]
