---
fact_id: "LEG_0007"
domain: "regulation"
topic: "System Basics"
type: "legal_status"
confidence: "low"
status: "provisional"
source_id: "kkp_ikan_invasif_extract"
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
  - species/tilapia
---

# LEG_0007

> A Ministry of Marine Affairs and Fisheries (KKP) extract on invasive fish, based on Peraturan Menteri Kelautan dan Perikanan Nomor 19/PERMEN-KP/2020 (prohibits import, culture, circulation and export of harmful ('membahayakan') and detrimental ('merugikan') fish), does not list Clarias gariepinus or Oreochromis niloticus; it lists other tilapiines such as 'Tilapia sparrmanii (Smith, 1840)' and 'Coptodon zillii (Gervais, 1848)' as detrimental.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- jurisdiction: Indonesia

## Source

- Source ID: `kkp_ikan_invasif_extract`
- Section: `unknown`
- Source type: `official_document_extract`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Official extract only; the annex of the regulation itself came back empty in the fetched copy.)
- Confidence: low. Reason: Absence from a partial list. Read the full Lampiran of Permen KP 19/2020 before this is firm.
- Corroboration: single_source; `kkp_ikan_invasif_extract`
- Certainty (GRADE): low; downgraded for imprecision (partial list)
- Rank: not recorded
- Qualifiers: species Clarias gariepinus

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Species Legal Status by Market|Species Legal Status by Market]]
- [[Species/Tilapia|Tilapia]]
