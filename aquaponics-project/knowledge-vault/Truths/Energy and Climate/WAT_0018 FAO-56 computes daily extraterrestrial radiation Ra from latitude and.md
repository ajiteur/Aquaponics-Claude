---
fact_id: "WAT_0018"
domain: "climate"
topic: "Energy and Climate"
type: "model"
confidence: "medium"
status: "provisional"
source_id: "fao_56_allen_1998"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/water_use_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - climate
  - candidate
  - topic/energy-climate
  - concept/site-climate
  - concept/water-use
---

# WAT_0018

> FAO-56 computes daily extraterrestrial radiation Ra from latitude and day of year: inverse relative Earth-Sun distance dr = 1 + 0.033 cos(2πJ/365) (Eq. 23), solar declination δ = 0.409 sin(2πJ/365 - 1.39) (Eq. 24), sunset hour angle ωs = arccos[-tan(φ) tan(δ)] (Eq. 25), solar constant Gsc = 0.0820 MJ m-2 min-1, and radiation converts to equivalent evaporation as mm/day = 0.408 x MJ m-2 day-1 (Eq. 20).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: astronomy input to reference evapotranspiration

## Source

- Source ID: `fao_56_allen_1998`
- Section: `unknown`
- Source type: `un_agency_technical_manual`

## Reliability

- Source tier: tier_1
- Source gate: trusted (FAO technical standard (Tier 1).)
- Confidence: medium. Reason: The sub-equations and Gsc were read; Eq. 21 itself is an image on the FAO page and was not read as text, so the code uses its standard form and is tested against the FAO worked example (Example 8). Gsc read word for word; the others from an extracted summary.
- Corroboration: single_source; `fao_56_allen_1998`
- Certainty (GRADE): moderate; downgraded for imprecision (equation form partly read from a summary)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Energy and Climate/Energy and Climate|Energy and Climate]]
- [[Concepts/Site Climate Data|Site Climate Data]]
- [[Concepts/Water Use per kg|Water Use per kg]]
