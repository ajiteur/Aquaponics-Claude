---
fact_id: "FISH_0022"
domain: "biology"
topic: "Fish Growth and Feed"
type: "parameter"
confidence: "medium"
status: "provisional"
source_id: "likongwe_1996"
source_tier: "tier_2"
source_gate: "trusted"
source_file: "data/knowledge/atomic_facts/fish_growth_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-temperature-response
  - concept/feed-conversion
  - species/tilapia
---

# FISH_0022

> Juvenile Nile tilapia (about 4.7 g, 56 days) fed a fixed 3 percent of body weight a day grew at 2.03, 2.60 and 2.62 percent a day at 24, 28 and 32 C, and converted feed better as temperature rose (feed conversion efficiency 14.2, 18.8 and 25.0 percent, wet gain on dry feed).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- species: Nile tilapia
- system: 75 L glass tanks, static with partial exchange, salinity 0 to 16 g/L averaged

## Source

- Source ID: `likongwe_1996`
- Section: `Table 5`
- Source type: `peer_reviewed_journal`

## Reliability

- Source tier: tier_2
- Source gate: trusted (Aquaculture, factorial trial; full text read (OCR).)
- Confidence: medium. Reason: Full text read but the PDF is OCR and some numbers are garbled; values averaged over salinities. Conflicts with the model's rule that cool water lowers appetite but not conversion (UQ-017).
- Corroboration: conflicting; `likongwe_1996`, `mirea_2013`, `hamed_2024_bmc_vet_res`
- Certainty (GRADE): moderate; downgraded for indirectness (salinity factorial averaged; OCR)
- Rank: not recorded
- Qualifiers: temperature c 24, 28, 32, species Nile tilapia, life stage juvenile

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]
- [[Concepts/Feed Conversion (FCR)|Feed Conversion (FCR)]]
- [[Species/Tilapia|Tilapia]]
