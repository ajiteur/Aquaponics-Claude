# Approval Batch 036

Status: approved as recommended by Ajit on 2026-12-05 ("Merged 119. Approve batches", project chat 01:56 Europe/Amsterdam), after he merged PR #119. See [[Project/Approvals/Approval Batches 036, 037 and 038 (one reply)|the one-reply note]]. Opened 2026-12-04 in the thread "Add fish life stages and tank moves". Ajit asked for the smallest fingerling size, the market size, tank size per stage, when to move fish, and oxygen use. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates; approve sourced and labelled values for scenario use only. Results are scenario estimates, not validated.

Evidence: `data/knowledge/atomic_facts/fish_stage_facts.json`. Model: `data/knowledge/models/fish_stage_models.json`, `src/fish_stages.py`. Answer note: [[Learnings/Fish Life Stages|Fish Life Stages]]. Findings: [[Learnings/Simulation Findings Log|Simulation Findings Log]] (2026-12-04 entry "Fish life stages and tank moves").

## A. Truths (15 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | FST_0001: SRAC 282: nursery tanks first, then bigger tanks; grade at each transfer | Tier 1, high, corroborated | **Accept** |
| A2 | FST_0002: SRAC 282: limit 30 kg/m³ aerated; over 60, up to 90-120 kg/m³ with pure oxygen | Tier 1, medium, conflicting (UVI 61.5 kg/m³ on air) | **Keep as candidate** (context split) |
| A3 | FST_0003: SRAC 282: US live market 680 g; 340-908 g accepted | Tier 1, medium, corroborated | **Accept** |
| A4 | FST_0004: FAO TP 589: 10-20 kg per 1,000 L, max 20 kg/m³ | Tier 1, medium, corroborated | **Accept** |
| A5 | FST_0005: FAO TP 589: 50 g fingerlings to 500 g in 6-8 months at 25 °C; 3 staggered cohorts | Tier 1, medium, corroborated | **Accept** |
| A6 | FST_0006: UVI nursery: 1 g to 50 g in 12 weeks at 1,000 fry/m² | Tier 2, medium, single source | **Keep as candidate** |
| A7 | FST_0007: FAO AFFRIS: tilapia stage weight bands and feed rates | Tier 1, medium, corroborated | **Accept** |
| A8 | FST_0008: NFDB RAS plan: 6,000 fish per 90 m³, 500 g in 6 months, about 30 kg/m³ | Tier 1, low, corroborated | **Keep as candidate** |
| A9 | FST_0009: tilapia O2 use by weight (4-400 g) and temperature (20-30 °C) | Tier 1, low, corroborated | **Keep as candidate** |
| A10 | FST_0010: tilapia standard metabolic rate 18-38 °C, Q10 1.79 | Tier 1, medium, corroborated | **Accept** |
| A11 | FST_0011: Boyd: adult fish 200-500 mg O2/kg/h; small fish and fed fish use more | Tier 2, medium, corroborated | **Accept** |
| A12 | FST_0012: FAO carp: nursery 0.2-0.5 g in 3-4 weeks; fingerlings 30-100 g | Tier 1, medium, corroborated | **Accept** |
| A13 | FST_0013: carp O2 use about 50-80 mg/kg/h at 12-20 °C (second-hand) | Tier 1, low, single source | **Keep as candidate** |
| A14 | FST_0014: carp fingerling O2 use, Q10 1.53 at 25-35 °C | Tier 1, low, single source | **Keep as candidate** |
| A15 | FST_0015: India GIFT 200-250 fish/m³ optimum, 350 in biofloc (no fish size) | Tier 2, low, single source | **Keep as candidate** |
| A16 | GRADE certainty for the 15 as recorded | | **Approve** |

## B. Model for scenario use

| # | Item | Recommendation |
|---|---|---|
| B1 | Fish stage model (stages, phases, market size by channel, density limits, move rule) | **Approve for scenario use** |
| B2 | Default density context for the starter units: small-scale aquaponics, 20 kg/m³ (FAO TP 589). Other choice: aerated tank, 30 kg/m³ (SRAC 282) | **Approve small-scale aquaponics** (the starter fish tanks are 1-2 m³) |
| B3 | Tilapia O2 use by size and temperature table (FST_0009) for scenario use, low confidence; the motors model may use it in place of even feed-based use | **Approve for scenario use, low confidence** |
| B4 | Carp O2 use stays a gap; carp uses the per-feed oxygen path | **Approve** |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Fish Life Stages|Fish Life Stages]]
