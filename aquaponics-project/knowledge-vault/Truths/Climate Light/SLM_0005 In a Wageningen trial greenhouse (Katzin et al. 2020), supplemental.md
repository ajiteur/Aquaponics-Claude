---
fact_id: "SLM_0005"
domain: "climate_light"
type: "observation"
confidence: "low"
status: "provisional"
source_id: "katzin_2020_greenlight"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/site_model_facts.json"
tags:
  - truth
  - climate_light
  - candidate
---

# SLM_0005

> In a Wageningen trial greenhouse (Katzin et al. 2020), supplemental lamps rated at 187 umol/m2/s (LED, above the crop rows) and 198 umol/m2/s (HPS, above two paths) per m2 of floor gave 170 umol/m2/s measured above the crop in both compartments, i.e. about 91% (LED) and 86% (HPS layout) of the rated lamp photons reached the crop plane (our arithmetic). Nelson and Bugbee 2014 state that canopy photon capture can exceed 90% in large greenhouses with narrow aisles, whatever the fixture type.

**Candidate truth.** Not yet approved (`single_source_approved_for_scenario_use`).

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

## Related Notes

- [[Truths/Climate Light/Climate Light|Climate Light]]
- [[Truths/Truths|Truths]]
- [[Sources/Source Register|Source Register]]
