---
fact_id: "SLM_0003"
domain: "climate_light"
topic: "Plants and Light"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "uas_bangalore_gkvk_normals"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/site_model_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - climate_light
  - candidate
  - topic/plants-light
  - concept/daylight-dli
  - market/india
---

# SLM_0003

> At GKVK (UAS Bangalore) mean bright sunshine runs about 8.8 to 9.6 hours from January to April and falls to 4.5 to 4.7 in July and August (1976 to 2022 normals; unit not printed, read as hours per day); no Bengaluru global radiation series was found.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- location: GKVK campus, Bengaluru, Karnataka
- period: 1976-2022

## Source

- Source ID: `uas_bangalore_gkvk_normals`
- Section: `Mean monthly normals table, Sunshine Hours row`
- Source type: `university_agromet_station_record`

## Reliability

- Source tier: tier_2
- Source gate: conditional (University agromet station table; no authors or units printed, filename period differs from the row label.)
- Confidence: medium. Reason: Station record, plausible values; units inferred. Not yet turned into radiation (would need Angstrom coefficients, not sourced).
- Corroboration: single_source; `uas_bangalore_gkvk_normals`
- Certainty (GRADE): moderate; downgraded for imprecision (reason not classified; see confidence reason)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Daylight and DLI|Daylight and DLI]]
- [[Markets/India|India]]
