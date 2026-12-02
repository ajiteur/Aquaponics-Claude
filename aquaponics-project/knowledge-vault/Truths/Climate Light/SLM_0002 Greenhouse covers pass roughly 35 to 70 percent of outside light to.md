---
fact_id: "SLM_0002"
domain: "climate_light"
type: "parameter"
confidence: "low"
status: "provisional"
source_id: "faust_logan_2018_dli_maps"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/site_model_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - climate_light
  - candidate
---

# SLM_0002

> Greenhouse covers pass roughly 35 to 70 percent of outside light to the crop, varying through the year at one site (Faust and Logan 2018); a trade column by the same group gives typically 40 to 65 percent. Measured transmission is needed for an accurate inside DLI.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: generic greenhouses (US); not a measured Venlo glasshouse value

## Source

- Source ID: `faust_logan_2018_dli_maps`
- Section: `Results p. 1251`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Peer-reviewed but generic; not specific to modern Dutch glass with screens.)
- Confidence: low. Reason: Two sources from one group agree on the band; no Dutch Venlo measurement was read, and diffuse glass may sit higher.
- Corroboration: corroborated; `faust_logan_2018_dli_maps`, `runkle_faust_2018_gpn_dli`

## Approval

- Not yet approved.

## Related Notes

- [[Truths/Climate Light/Climate Light|Climate Light]]
- [[Truths/Truths|Truths]]
- [[Sources/Source Register|Source Register]]
