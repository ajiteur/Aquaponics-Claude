---
fact_id: "NCD_0008"
domain: "plants"
topic: "Plants and Light"
type: "range"
confidence: "medium"
status: "provisional"
source_id: "psu_extension_damping_off_2023"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/nursery_condition_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - plants
  - candidate
  - topic/plants-light
  - concept/seedling-nursery
---

# NCD_0008

> Penn State Extension (Moorman, updated 27 November 2023), damping-off: 'The fungi most often causing this disease belong to the genus Pythium'; Fusarium and Rhizoctonia also cause it; favoured by 'Excessive soil moisture and excessive overhead misting', 'Low soil temperatures before germination (below 20°C or 68°F)', 'High soil temperatures after emergence (above 25°C or 77°F)' and 'Overcrowded flats or seedbeds'; prevention: start seeds in pasteurized soil or a soilless mix in sterile flats, keep tools clean, give bottom heat to keep the medium at 70-75 F (22-24 C), and keep moisture even.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: greenhouse propagation

## Source

- Source ID: `psu_extension_damping_off_2023`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (University extension plant pathology fact sheet.)
- Confidence: medium. Reason: Standard plant pathology guidance; agrees with CAFRE on Pythium as a stress pathogen (NCD_0002) and Johnny's on Pythium in greenhouses (NCD_0006).
- Corroboration: corroborated; `psu_extension_damping_off_2023`, `cafre_hydroponic_leafy_salads_herbs`, `johnnys_cilantro_production_8306`
- Certainty (GRADE): moderate; downgraded for indirectness (soil and mix propagation, not aquaponic plugs)
- Rank: not recorded
- Qualifiers: system type greenhouse propagation

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Plants and Light/Plants and Light|Plants and Light]]
- [[Concepts/Seedling Nursery and Transplant Readiness|Seedling Nursery and Transplant Readiness]]
