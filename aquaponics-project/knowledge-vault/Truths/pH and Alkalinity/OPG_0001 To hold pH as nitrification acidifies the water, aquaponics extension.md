---
fact_id: "OPG_0001"
domain: "operations"
topic: "pH and Alkalinity"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "srac_454"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/operational_guidance.json"
approved_by: "Ajit"
approved_date: "2026-12-03"
tags:
  - truth
  - operations
  - accepted
  - topic/ph-alkalinity
  - concept/base-dosing
  - concept/nitrification-acidity
---

# OPG_0001

> To hold pH as [[Reference/Explainers/Nitrification|nitrification]] acidifies the water, aquaponics extension guidance doses calcium hydroxide and potassium hydroxide in alternation (SRAC 454: 500 to 1,000 g of each base, alternated several times a week in the UVI-sized system); UVI dosed through a 189 L base tank and checked pH daily to hold 7.0 to 7.5.

## Context

- system: UVI commercial raft aquaponics, 111 m3, tilapia and basil

## Source

- Source ID: `srac_454`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Tier 1 extension fact sheet written by the UVI system operators.)
- Confidence: medium. Reason: Two sources from the same UVI team agree on the practice; the dose size is for one 111 m3 system and scales with feed, so it is not a general dose rule.
- Corroboration: corroborated; `srac_454`, `rakocy_ista6_uvi_update`, `osu_nitrification_media_bed_hla_6729`
- Certainty (GRADE): moderate; downgraded for indirectness (guidance or extension advice, not a measured trial result (see confidence_reason))
- Rank: not recorded
- Qualifiers: not recorded
- Cross-check: Checked against canon PHB_0002 (UVI dose totals, accepted), PROV_GUIDE_0001/0002 (OSU: base is often needed; KOH and Ca(OH)2) and PHB_0001 (nitrification uses about 7 g alkalinity per g TAN-N).

## Approval

- Accepted. Approved by Ajit on 2026-12-03.
- Scope: Approval Batch 020 A1: accepted as a truth
- Record: Approval Batches 019 and 020, approved as recommended (project chat 2026-12-03 04:20 Europe/Amsterdam)

## Contributes to

- [[Truths/pH and Alkalinity/pH and Alkalinity|pH and Alkalinity]]
- [[Concepts/Alkalinity and Base Dosing|Alkalinity and Base Dosing]]
- [[Concepts/Acid from Nitrification|Acid from Nitrification]]
