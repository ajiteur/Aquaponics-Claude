---
fact_id: "MNT_0003"
domain: "operations"
topic: "Components and Design"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "nih_orf_tb_aquatic_facilities_water_2012"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/maintenance_materials_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-06"
tags:
  - truth
  - operations
  - accepted
  - topic/components-design
  - concept/maintenance-materials
---

# MNT_0003

> NIH Office of Research Facilities technical bulletin (Aquatic Facilities: Think Beyond 'The Guide' Part II: Water, June 2012) lists metal ions that leach from piping into fish water: 'Zinc from galvanized iron piping', 'Copper from copper piping and brass fittings if levels exceed 5μg/L', 'Cadmium from solder used in copper fittings'; 'Porous materials, organic materials and materials prone to delamination should be avoided'; materials should be chosen to 'prevent corrosion and galvanic reactions', because 'Slight variations in water quality may be toxic to the fish'.

## Context

- system: research fish facility (transferred)

## Source

- Source ID: `nih_orf_tb_aquatic_facilities_water_2012`
- Section: `unknown`
- Source type: `government_technical_bulletin`

## Reliability

- Source tier: tier_2
- Source gate: trusted (US government facility design bulletin for research fish rooms.)
- Confidence: medium. Reason: Agrees with Aqu@teach on zinc from galvanised parts; UF/IFAS FA-13 (Watson and Yanong) confirms copper can kill fish at low alkalinity. Written for lab fish rooms, so it is indirect for farms.
- Corroboration: corroborated; `nih_orf_tb_aquatic_facilities_water_2012`, `aquateach_farmhub_fish_tank`, `ufifas_fa13_copper_watson_yanong`
- Certainty (GRADE): moderate; downgraded for indirectness (laboratory fish rooms, not farms)
- Rank: not recorded
- Qualifiers: system type research fish facility (transferred)

## Approval

- Accepted. Approved by Ajit on 2026-12-06.
- Scope: Approval Batch 044: accept MNT_0003
- Record: Approval Batches 043 to 047, approved as recommended (project chat 2026-12-06 21:24 Europe/Amsterdam)

## Contributes to

- [[Truths/Components and Design/Components and Design|Components and Design]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]
