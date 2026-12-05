---
fact_id: "FFP_0005"
domain: "operations"
topic: "Fish Growth and Feed"
type: "requirement"
confidence: "medium"
status: "provisional"
source_id: "asc_tilapia_standard_v1_2"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_farm_practice_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - operations
  - candidate
  - topic/fish-growth-feed
  - concept/farm-routines-records
  - species/tilapia
---

# FFP_0005

> The ASC Tilapia Standard v1.2 requires a certified farm to record survival of stocked fish after they reach 100 g, with a limit of at least 65 percent per production cycle (6.1.1), to keep records that dead fish are disposed of every day (6.3.1), to keep health records for every therapeutic treatment (6.2.4), to use no more than 3 antibiotic treatments in the last production cycle (6.2.7), to have at least 95 percent male or sterile fish in each production unit (4.1.5), and to add no more than 27 kg phosphorus per tonne of fish a year (3.1.1).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: certified tilapia farms (ponds, cages, tanks)

## Source

- Source ID: `asc_tilapia_standard_v1_2`
- Section: `unknown`
- Source type: `certification_standard`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Industry certification standard: the limits are audit thresholds, not biology.)
- Confidence: medium. Reason: Quoted from the standard itself; the 65 percent survival is a floor for certification, not a typical result (UVI reported 98 percent in FISH_0006, NFDB plans 90 percent in FST_0008).
- Corroboration: single_source; `asc_tilapia_standard_v1_2`
- Certainty (GRADE): low; downgraded for indirectness (audit floors, not farm performance), imprecision (one standard)
- Rank: not recorded
- Qualifiers: species tilapia

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Farm Routines and Records|Farm Routines and Records]]
- [[Species/Tilapia|Tilapia]]
