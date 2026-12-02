---
fact_id: "SLM_0005"
domain: "climate_light"
topic: "Plants and Light"
type: "observation"
confidence: "low"
status: "provisional"
source_id: "katzin_2020_greenlight"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/site_model_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-01"
tags:
  - truth
  - climate_light
  - candidate
  - topic/plants-light
  - topic/energy-climate
  - concept/supplemental-lighting
  - market/netherlands
---

# SLM_0005

> In a Wageningen trial greenhouse (Katzin et al. 2020), supplemental lamps rated at 187 umol/m2/s (LED, above the crop rows) and 198 umol/m2/s (HPS, above two paths) per m2 of floor gave 170 umol/m2/s measured above the crop in both compartments, i.e. about 91% (LED) and 86% (HPS layout) of the rated lamp photons reached the crop plane (our arithmetic). Nelson and Bugbee 2014 state that canopy photon capture can exceed 90% in large greenhouses with narrow aisles, whatever the fixture type.

**Candidate truth, approved for scenario use.** Approved by Ajit on 2026-12-01. It stays a candidate until it is accepted as a truth (`single_source_approved_for_scenario_use`).

## Context

- location: Bleiswijk-type Dutch trial greenhouse compartments (Wageningen University & Research)
- structure: Venlo glass greenhouse compartments, ceiling-hung top-lights
- species: tomato (the trial crop; the fraction is a geometry and lamp property, not a crop property)
- supplemental light: LED 116 W/m2 and HPS 110 W/m2 electrical input; target 170 umol/m2/s above the crop

## Source

- Source ID: `katzin_2020_greenlight`
- Section: `Table 2 (lamp parameters) and its note; Section 2.2 (lamp layout)`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed, but the fraction is derived (rated vs measured intensity), not measured as such; the paper does not explain the gap.)
- Confidence: low. Reason: One greenhouse and two lamp layouts; the gap may also include lamp output loss or measurement differences. Nelson and Bugbee 2014 give only an achievable bound (above 90%), not a measured value, and their Tables 3-4 were not read.
- Corroboration: single_source; `katzin_2020_greenlight`, `nelson_bugbee_2014_greenhouse_lighting`
- Certainty (GRADE): low; downgraded for inconsistency (sources disagree), imprecision (few data points or wide range)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Approved for scenario use only, still a candidate. Approved by Ajit on 2026-12-01.
- Scope: lamp_photon_utilisation_fraction 0.86-0.91 (truth SLM_0005), scenario use only; stays a low-confidence, single-source provisional value (AGENTS.md 6A)
- Record: Ajit's 'Then lets go ahead with it' after asking whether a low-confidence value should be used, project chat 2026-12-01 22:25 Europe/Amsterdam

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Supplemental Lighting|Supplemental Lighting]]
- [[Markets/Netherlands|Netherlands]]
