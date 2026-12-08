---
fact_id: "BFS_0013"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "range"
confidence: "low"
status: "provisional"
source_id: "kuhn_drahos_2011_gaa_advocate"
source_tier: "tier_2"
source_gate: "conditional"
source_file: "data/knowledge/atomic_facts/biofilter_startup_facts.json"
approved_by: null
approved_date: null
tags:
  - truth
  - water_quality
  - candidate
  - topic/nitrogen-cycle
  - concept/nitrification
---

# BFS_0013

> Kuhn and Drahos (2011, Global Aquaculture Advocate): 'It typically takes four to eight weeks to initiate a new biofilter using earlier techniques'; in a bench study of six 150 L RAS with new biofilters (white shrimp, 10-15 g/L salinity) a nitrifying bacteria product improved [[Reference/Explainers/Nitrification|nitrification]] (no day counts in the article text).

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: recirculating aquaculture
- phase: start-up

## Source

- Source ID: `kuhn_drahos_2011_gaa_advocate`
- Section: `unknown`
- Source type: `trade_magazine_research_summary`

## Reliability

- Source tier: tier_2
- Source gate: conditional (Trade article; the second author works for the product's maker (conflict of interest).)
- Confidence: low. Reason: The 4-8 weeks is longer than the aquaponics guides (3-6 weeks, BFS_0001) and fits a mix of temperatures. The product claim conflicts with Bischoff et al. (BFS_0012) and Scagnelli et al. (BFS_0014), so no product effect is modelled.
- Corroboration: conflicting; `kuhn_drahos_2011_gaa_advocate`, `bischoff_2015_gaa_advocate`, `scagnelli_2023_jepm_via_wikipedia`
- Certainty (GRADE): low; downgraded for risk_of_bias (maker's co-author)
- Rank: not recorded
- Qualifiers: system type RAS, species Litopenaeus vannamei

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
