---
fact_id: "LEG_0015"
domain: "regulation"
topic: "System Basics"
type: "legal_status"
confidence: "medium"
status: "provisional"
source_id: "dof_annual_report_2025"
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
  - market/india
---

# LEG_0015

> The Department of Fisheries (Government of India) Annual Report 2025 names 'catfishes (Pangasius, Magur)' and 'Indian Major Carps (Catla, Rohu, Mrigal)' among major culture species (section 2.3.5), says 'Commercial farming of high value cold water species like exotic rain bow trout has been taken up successfully' (2.3.8), and names sea bass for brackish and saline culture (2.3.2, 2.3.9). It also states: 'Government of India has permitted only culture of Genetically Improved Farmed Tilapia in closed or confined water resources' (3.1.10).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- jurisdiction: India (national)
- year: 2025

## Source

- Source ID: `dof_annual_report_2025`
- Section: `unknown`
- Source type: `official_report`

## Reliability

- Source tier: tier_1
- Source gate: conditional (Official annual report, read through the web-fetch tool (pages 16-31). It names species under culture; it is not a legal list of permitted species.)
- Confidence: medium. Reason: Official, and trout is corroborated by PIB (LEG_0016). No ban on these four species was found. The tilapia sentence ('only GIFT') differs from the 2020 guideline (LEG_0002, 'Nile tilapia or improved strains'): flagged as a wording conflict, tilapia row not changed.
- Corroboration: corroborated; `dof_annual_report_2025`, `pib_coldwater_trout_2026`, `globalseafood_2016_non_native_india`
- Certainty (GRADE): low; downgraded for indirectness (names culture species; not a list of legally permitted species)
- Rank: not recorded
- Qualifiers: species Pangasianodon hypophthalmus; Labeo rohita; Oncorhynchus mykiss; Lates calcarifer

## Approval

- Not yet approved.

## Contributes to

- [[Truths/System Basics/System Basics|System Basics]]
- [[Concepts/Species Legal Status by Market|Species Legal Status by Market]]
- [[Markets/India|India]]
