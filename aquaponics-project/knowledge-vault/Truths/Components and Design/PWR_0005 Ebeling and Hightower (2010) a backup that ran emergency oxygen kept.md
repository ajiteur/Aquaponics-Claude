---
fact_id: "PWR_0005"
domain: "economics"
topic: "Components and Design"
type: "measurement"
confidence: "low"
status: "provisional"
source_id: "ebeling_hightower_2010_gaa_backup"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/power_cut_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - economics
  - candidate
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/pumps-aeration
  - concept/fish-survival
---

# PWR_0005

> Ebeling and Hightower (2010): a backup that ran emergency oxygen kept fish alive through a 20-minute outage with DO 'actually higher than normal'; costs (US, 2010): automated phone dialer 'U.S. $100 to $500', emergency oxygen system (cylinders, solenoid valve, tank diffusers) 'about U.S. $250', air pressure switch and relay 'U.S. $30', float switches 'U.S $10 to $20'; a backup generator with transfer switch is 'often too expensive to purchase and requires routine maintenance and upkeep'; without adequate backup, stressed fish 'after several weeks ... suffer from stress-induced diseases'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small recirculating systems
- market: United States, 2010

## Source

- Source ID: `ebeling_hightower_2010_gaa_backup`
- Section: `unknown`
- Source type: `trade_magazine`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Trade magazine (Tier 3) written by a RAS engineer; US prices from 2010.)
- Confidence: low. Reason: Prices are old and US-only: context, not a local price. The measures agree with SRAC 452 (alarm, oxygen solenoid) and SRAC 282 (PRB_0006).
- Corroboration: corroborated; `ebeling_hightower_2010_gaa_backup`, `srac_452`, `srac_282_tank_culture_tilapia_2009`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: system type recirculating_aquaculture

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Pumps and Aeration|Pumps and Aeration]]
- [[Concepts/Fish Survival and Deaths|Fish Survival and Deaths]]
