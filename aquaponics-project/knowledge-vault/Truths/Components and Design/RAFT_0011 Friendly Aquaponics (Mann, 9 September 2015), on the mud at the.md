---
fact_id: "RAFT_0011"
domain: "operations"
topic: "Components and Design"
type: "operating_practice"
confidence: "low"
status: "provisional"
source_id: "friendly_aquaponics_2015_cleaning"
source_tier: "tier_3"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/raft_bed_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/components-design
  - topic/oxygen-water-quality
  - concept/maintenance-materials
---

# RAFT_0011

> Friendly Aquaponics (Mann, 9 September 2015), on the mud at the bottom of raft troughs: 'You don't have to remove or "clean" the crud!'; 'The crud is part of a healthy system!'; 'you really don't need to do anything about it until it gets 4 inches deep in all your troughs (this usually takes from 4 to 6 years)'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: commercial raft aquaponics without a separate solids filter

## Source

- Source ID: `friendly_aquaponics_2015_cleaning`
- Section: `unknown`
- Source type: `trade_article`

## Reliability

- Source tier: tier_3
- Source gate: conditional (Commercial grower blog (Tier 3); a design that lets solids settle in the troughs.)
- Confidence: low. Reason: Conflicts with FAO TP 589 (decomposing solids in canals lower DO, RAFT_0004) and SRAC 454 (solids on roots make anaerobic zones, RAFT_0002). Treat as a context split by design: troughs as a settling and mineralisation zone versus troughs fed after solids removal (UVI, this model). Not used for the base schedule.
- Corroboration: conflicting; `friendly_aquaponics_2015_cleaning`, `fao_tp589_dwc_reproduction`, `srac_454_rakocy_masser_losordo`
- Certainty (GRADE): very low; downgraded for indirectness (single grower's practice), inconsistency (conflicts with FAO and SRAC)
- Rank: not recorded
- Qualifiers: system type raft aquaponics, troughs as settling zone, location Hawaii, US

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
