---
fact_id: "SLM_0001"
domain: "climate_light"
topic: "Plants and Light"
type: "parameter"
confidence: "high"
status: "accepted"
source_id: "faust_logan_2018_dli_maps"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/site_model_facts.json"
approved_by: "Ajit"
approved_date: "2026-11-30"
tags:
  - truth
  - climate_light
  - accepted
  - topic/plants-light
  - concept/daylight-dli
---

# SLM_0001

> Daily global solar radiation converts to a PAR daily light integral at about 2.02 mol per MJ (45 percent of the solar spectrum in 400 to 700 nm at 4.484 umol/J, used for the 2018 US DLI maps); the older factor it replaced (42.9 percent at 4.57 umol/J) gives about 1.96 mol per MJ.

## Context

- scope: outdoor global (shortwave) radiation to PAR photons
- basis: Faust and Logan 2018 p. 1251 give 0.0072664 mol per Wh; mol per MJ is our arithmetic (x 277.8)

## Source

- Source ID: `faust_logan_2018_dli_maps`
- Section: `Materials and Methods, Results p. 1251`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed review used for national DLI maps.)
- Confidence: high. Reason: Physical conversion; the old and new published factors differ by 3 percent. The paper prints 'mmol/J', which must be umol/J to match its own 0.0072664 mol/Wh.
- Corroboration: corroborated; `faust_logan_2018_dli_maps`, `runkle_faust_2018_gpn_dli`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Accepted. Approved by Ajit on 2026-11-30.
- Scope: truth SLM_0001 (B1: Tier 1, high, corroborated)
- Record: Approval Batch 007, approved as recommended (Ajit's 'Yes' to the Batch 007 list, project chat 2026-11-30 06:30 Europe/Amsterdam)

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Daylight and DLI|Daylight and DLI]]
