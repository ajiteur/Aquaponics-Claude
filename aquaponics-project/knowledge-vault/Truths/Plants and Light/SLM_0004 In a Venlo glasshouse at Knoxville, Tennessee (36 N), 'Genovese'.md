---
fact_id: "SLM_0004"
domain: "climate_light"
topic: "Plants and Light"
type: "observation"
confidence: "medium"
status: "provisional"
source_id: "hammock_kopsell_sams_2023_basil_supplemental_light"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/site_model_facts.json"
approved_by: "Ajit"
approved_date: "2026-11-30"
tags:
  - truth
  - climate_light
  - candidate
  - topic/plants-light
  - topic/energy-climate
  - concept/supplemental-lighting
  - species/basil
---

# SLM_0004

> In a Venlo glasshouse at Knoxville, Tennessee (36 N), 'Genovese' basil given 100 umol/m2/s of supplemental LED or HPS light for 3 to 24 h a day over four seasons (natural DLI 6.9 to 13.9 mol/m2/d by season) did not always out-yield the unlit control: the authors report that 'some SL treatments had lower yields than the non-supplemented NL control'.

**Candidate truth, approved for scenario use.** Approved by Ajit on 2026-11-30. It stays a candidate until it is accepted as a truth (`single_source_approved_for_scenario_use`).

## Context

- location: Knoxville, Tennessee, USA (35.9 N)
- structure: Venlo glass greenhouse, ebb-and-flow hydroponics
- species: basil (Ocimum basilicum 'Genovese')
- period: September 2016 to June 2017
- supplemental light: 100 umol/m2/s; HPS 6 and 12 h, 20B/80R LED 3, 6, 9, 12, 18 and 24 h per day

## Source

- Source ID: `hammock_kopsell_sams_2023_basil_supplemental_light`
- Section: `Abstract, Methods (light treatments), Table 1 (natural DLI by season)`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Peer-reviewed university greenhouse trial.)
- Confidence: medium. Reason: Treatments and natural DLI read from the paper text; per-treatment yield changes were only read from a summary of Table 7, so they are not recorded here. One site, one cultivar, a red-blue LED spectrum and night-time lamp timing (lamps started 1 h before sunset), so it may not transfer to full-spectrum daytime top-up.
- Corroboration: single_source; `hammock_kopsell_sams_2023_basil_supplemental_light`
- Certainty (GRADE): moderate; downgraded for imprecision (few data points or wide range)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Approved for scenario use only, still a candidate. Approved by Ajit on 2026-11-30.
- Scope: truth SLM_0004 for scenario use (caveat on grow-light results); stays provisional as a single source (AGENTS.md 6A) until a second Tier 1 or 2 source corroborates it
- Record: Ajit's 'Sounds good' to the grow-lights summary (PR #43), project chat 2026-11-30 19:08 Europe/Amsterdam

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Supplemental Lighting|Supplemental Lighting]]
- [[Species/Basil|Basil]]
