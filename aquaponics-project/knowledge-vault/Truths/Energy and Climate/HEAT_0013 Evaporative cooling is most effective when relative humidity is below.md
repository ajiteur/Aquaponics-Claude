---
fact_id: "HEAT_0013"
domain: "environment"
topic: "Energy and Climate"
type: "parameter"
confidence: "medium"
status: "accepted"
source_id: "nsw_dpi_evap_cooling"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/heating_climate_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-04"
tags:
  - truth
  - environment
  - accepted
  - topic/energy-climate
  - concept/greenhouse-cooling
---

# HEAT_0013

> Evaporative cooling is most effective when relative humidity is below 60%; at 30 C and 50% RH the potential cooling is about 8 C and at 40 C about 10 C at 48% RH; high-pressure fogging (10-20 micron droplets) can cool up to 10 C on a hot day, while misting (100-200 micron) wets the canopy.

## Context

- system: greenhouse evaporative cooling (pads, fog, mist), general guidance

## Source

- Source ID: `nsw_dpi_evap_cooling`
- Section: `unknown`
- Source type: `government_extension`

## Reliability

- Source tier: tier_2
- Source gate: trusted (State government extension page (Tier 2).)
- Confidence: medium. Reason: Extension guidance, consistent with UF/IFAS AE069 (pad air within 3-4 F of wet bulb, up to 85% pad efficiency) and SRAC 5008 (evaporative cooling is more efficient in arid regions). Cooling values were read from a table, not measured trials.
- Corroboration: corroborated; `nsw_dpi_evap_cooling`, `ufifas_ae069`, `srac_5008_2016`
- Certainty (GRADE): moderate; downgraded for indirectness (general guidance, not a trial)
- Rank: not recorded
- Qualifiers: system type greenhouse

## Approval

- Accepted. Approved by Ajit on 2026-12-04.
- Scope: Approval Batch 032 A7: accept HEAT_0013
- Record: Approval Batches 032 and 034, approved as recommended (project chat 2026-12-04 17:35 Europe/Amsterdam)

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Greenhouse Cooling|Greenhouse Cooling]]
