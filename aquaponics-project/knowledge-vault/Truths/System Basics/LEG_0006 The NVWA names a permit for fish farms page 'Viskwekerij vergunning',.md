---
fact_id: "LEG_0006"
domain: "regulation"
topic: "System Basics"
type: "legal_status"
confidence: "medium"
status: "provisional"
source_id: "nvwa_viskwekerij_vergunning"
source_tier: "tier_1"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/species_legal_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - regulation
  - candidate
  - topic/system-basics
  - concept/species-legal-status
  - market/netherlands
---

# LEG_0006

> The NVWA names a permit for fish farms: page 'Viskwekerij: vergunning', pointing to 'Vergunning aanvragen aquacultuurproductiebedrijven', and keeps a 'register vergunninghoudende aquacultuurproductiebedrijven'.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- jurisdiction: Netherlands

## Source

- Source ID: `nvwa_viskwekerij_vergunning`
- Section: `unknown`
- Source type: `official_web_page`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Official page, but only its heading and pointer could be read; the permit scope and any small-unit exemption are gaps.)
- Confidence: medium. Reason: The permit exists (page title plus register name); its conditions are not read.
- Corroboration: corroborated; `nvwa_viskwekerij_vergunning`, `nvwa_exoten_aquacultuur_2017`
- Certainty (GRADE): low; downgraded for indirectness (permit conditions not read)
- Rank: not recorded
- Qualifiers: not recorded

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Species Legal Status by Market|Species Legal Status by Market]]
- [[Markets/Netherlands|Netherlands]]
