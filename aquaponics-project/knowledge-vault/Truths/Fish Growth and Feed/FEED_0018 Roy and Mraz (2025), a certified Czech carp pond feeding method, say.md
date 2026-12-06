---
fact_id: "FEED_0018"
domain: "biology"
topic: "Fish Growth and Feed"
type: "range"
confidence: "low"
status: "provisional"
source_id: "roy_mraz_2025_frov_methodics_211"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/fish_feeding_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - biology
  - candidate
  - topic/fish-growth-feed
  - concept/fish-feeding-ration
  - concept/dissolved-oxygen-needs
  - species/common_carp
---

# FEED_0018

> Roy and Mraz (2025), a certified Czech carp pond feeding method, say to feed only 'At water temperatures >13 C, dissolved oxygen (DO) >3 mg.L-1' (300-1,500 g fish), to 'avoid supplementary feeding (i.e., 0% of BW) when water temperature extremes <10 C or >29 C' or when DO is at or below 2 mg/L (section 6.2), and to 'Stop feeding at low DO or heat wave episodes (surface water temperature >=28 C)'. Near 12 C and about 3 mg/L DO 'some caution is suggested' and feeding may drop to 1 % of body weight.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: European carp ponds, supplementary feeding

## Source

- Source ID: `roy_mraz_2025_frov_methodics_211`
- Section: `unknown`
- Source type: `certified_methodology`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Certified methodology from a university fisheries faculty; pond context with natural food.)
- Confidence: low. Reason: Only carp feeding rule with DO numbers found. Its DO levels differ inside the text (>3 mg/L to feed vs <=2 mg/L to stop). Huisman kept tank outflow DO above about 3.0 mg/L (FEED_0015), which supports the 3 mg/L level; the 1 % cut is tied to cold water.
- Corroboration: single_source; `roy_mraz_2025_frov_methodics_211`
- Certainty (GRADE): low; downgraded for indirectness (pond fish with natural food), inconsistency (two DO levels in one text)
- Rank: not recorded
- Qualifiers: species common_carp, life stage 300-1,500 g, system type earthen pond

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]]
- [[Concepts/Fish Feeding and Ration|Fish Feeding and Ration]]
- [[Concepts/Dissolved Oxygen Needs|Dissolved Oxygen Needs]]
- [[Species/Common Carp|Common Carp]]
