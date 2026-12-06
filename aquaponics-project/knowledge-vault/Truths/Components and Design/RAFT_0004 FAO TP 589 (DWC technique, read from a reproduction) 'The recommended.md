---
fact_id: "RAFT_0004"
domain: "operations"
topic: "Components and Design"
type: "design_reference"
confidence: "medium"
status: "provisional"
source_id: "fao_tp589_dwc_reproduction"
source_tier: "tier_1"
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
  - concept/system-sizing
  - species/tilapia
  - species/common_carp
---

# RAFT_0004

> FAO TP 589 (DWC technique, read from a reproduction): 'The recommended depth is 30 cm to allow for adequate plant root space'; canal width is 'generally recommended to be the standard width of a sheet of polystyrene'; 'the retention time for each canal in a unit is 1-4 hours'; 'The air stones should release about 4 liters of air per minute, and be arranged every 2-4 m2 of canal area'; 'Any decomposing solid waste present in the canal would exacerbate this problem, further diminishing DO'; 'Large scale units should clean the rafts with water to remove dirt and plant residues'; 'The remaining space in the net cup should be filled with hydroponic media' (volcanic gravel, rockwool or LECA); 'Do not add any fish into the canals that could eat the plant roots, e.g. herbivorous fish such as tilapia and carp'; small carnivorous fish 'can be used successfully to manage mosquito larvae'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: small-scale aquaponics DWC canals

## Source

- Source ID: `fao_tp589_dwc_reproduction`
- Section: `unknown`
- Source type: `un_agency_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: conditional (FAO technical paper, read from a FarmHub reproduction, not the FAO PDF (blocked in the cloud). Keep as candidate until the FAO PDF is read (Batch 039/045 rule).)
- Confidence: medium. Reason: Depth agrees with SRAC 454 (12 in water); the root-eating fish warning agrees with SRAC 454 (RAFT_0002).
- Corroboration: corroborated; `fao_tp589_dwc_reproduction`, `srac_454_rakocy_masser_losordo`
- Certainty (GRADE): moderate; downgraded for indirectness (read from a reproduction of the FAO text)
- Rank: not recorded
- Qualifiers: system type small-scale aquaponics DWC, scale household to small commercial

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Truths/Oxygen and Water Quality/Oxygen and Water Quality|Oxygen and Water Quality]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
- [[Species/Tilapia|Tilapia]]
- [[Species/Common Carp|Common Carp]]
