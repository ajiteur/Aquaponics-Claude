---
fact_id: "DIS_0006"
domain: "fish"
topic: "Fish Growth and Feed"
type: "guidance"
confidence: "medium"
status: "accepted"
source_id: "srac_4700_saprolegnia"
source_tier: "tier_1"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/disease_facts.json"
approved_by: "Ajit"
approved_date: "2026-12-08"
tags:
  - truth
  - fish
  - accepted
  - topic/fish-growth-feed
  - concept/fish-diseases
---

# DIS_0006

> SRAC 4700 (Durborow, Wise and Terhune, 2003), saprolegniasis (winter fungus) of channel catfish: sign is 'brownish patches of cottony fungal growth on the skin'; it usually occurs when 'water temperatures are below 15 oC (59 oF)', with more risk after 'sudden decreases in temperature'; predisposing factors are 'Physical injuries caused by seining, handling or crowding' and 'Any condition that causes a loss of mucus'; 'Optimizing water quality and reducing stress' lessens it.

## Context

- system: catfish ponds

## Source

- Source ID: `srac_4700_saprolegnia`
- Section: `unknown`
- Source type: `extension_fact_sheet`

## Reliability

- Source tier: tier_1
- Source gate: trusted (SRAC fact sheet (Tier 1), quoted.)
- Confidence: medium. Reason: Written for catfish. UF/IFAS FA213 lists water molds among tilapia pathogens, and FAO TP 589 names 'cotton-like lesions on the body' as a disease sign (DIS_0001). The 15 C trigger is below the tilapia feeding range (OWQ_0036), so in tilapia it is a cold-snap risk.
- Corroboration: corroborated; `srac_4700_saprolegnia`, `ufifas_fa213_tilv`, `fao_tp589_somerville_2014`
- Certainty (GRADE): not recorded
- Rank: not recorded
- Qualifiers: temperature c <15

## Approval

- Accepted. Approved by Ajit on 2026-12-08.
- Scope: Approval Batch 053 A6: accept DIS_0006
- Record: Approval Batches 051 to 055, approved as recommended (project chat 2026-12-08 16:56 Europe/Amsterdam)

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Diseases and Parasites|Fish Diseases and Parasites]]
