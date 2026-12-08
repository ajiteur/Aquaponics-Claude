---
fact_id: "BFS_0007"
domain: "water_quality"
topic: "Nitrogen Cycle"
type: "measurement"
confidence: "medium"
status: "provisional"
source_id: "van_hulle_2007_jctb"
source_tier: "tier_1"
source_gate: "trusted"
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

# BFS_0007

> Van Hulle et al. (2007, J Chem Technol Biotechnol 82:471-480), ammonium oxidisers: chemostat maximum growth rate 1.0 +/- 0.2 per day (literature 1.5 per day at 35 C, pH 7); literature activation energies of 60-72 kJ/mol 'give' an Arrhenius coefficient between 0.085 and 0.1 per C; ammonia half-saturation 0.75 mg [[Reference/Explainers/Unionized Ammonia NH3|NH3]]-N/L; nitrous acid inhibition 2.04 mg HNO2-N/L.

**Candidate truth.** Not yet approved (`candidate_pending_user_review`).

## Context

- system: Sharon nitritation reactor
- phase: kinetics

## Source

- Source ID: `van_hulle_2007_jctb`
- Section: `unknown`
- Source type: `peer_reviewed_article`

## Reliability

- Source tier: tier_1
- Source gate: trusted (Peer-reviewed kinetics paper; full text read.)
- Confidence: medium. Reason: The coefficient is a literature range the authors cite (Hao et al. 2002), not their own fit. A warm wastewater reactor, not an aquaponic biofilm: used only for how growth speed changes with temperature. Bischoff et al. 10 weeks at 14.5-16 C (BFS_0012) against 3-5 weeks warm is in line with it.
- Corroboration: single_source; `van_hulle_2007_jctb`
- Certainty (GRADE): moderate; downgraded for indirectness (wastewater reactor)
- Rank: not recorded
- Qualifiers: temperature c about 30-40, system type wastewater reactor

## Approval

- Not yet approved.

## Contributes to

- [[Truths/Nitrogen Cycle/Nitrogen Cycle|Nitrogen Cycle]]
- [[Concepts/Nitrification Rate and Biofilter Sizing|Nitrification Rate and Biofilter Sizing]]
