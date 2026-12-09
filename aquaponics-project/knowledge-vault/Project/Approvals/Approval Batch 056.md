# Approval Batch 056

Status: Approved as recommended by Ajit on 2026-12-09 (18:22 Europe/Amsterdam, "All recommended"); see [[Project/Approvals/Approval Batches 054 to 061 (one reply)|Approval Batches 054 to 061 (one reply)]]. Opened 2026-12-08 in the thread "List banned fish and crops by market". Ajit asked for a list of banned fish and seeds in India and the EU, used as a filter before economic ranking, and a check of where African catfish grows legally (plan B, approved by Ajit 2026-12-08).

Evidence: `data/knowledge/atomic_facts/species_legal_facts.json`. Register: `data/knowledge/regulatory/species_legal_status_v0.json`. Report: `data/sources/research_reports/markdown/Species legal status by market.md`. Answer note: [[Learnings/Species Legal Status|Species Legal Status]].

## A. Truths (11 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | LEG_0001: India bans breeding and culture of African catfish in all States and UTs (DoF affidavit to NGT, 2025) | Tier 1, high, corroborated | **Accept** |
| A2 | LEG_0002: India tilapia guidelines (April 2020): register, monosex, registered hatcheries, RAS max 150 fish/m³ | Tier 1, medium, single source | **Accept** (official, current version) |
| A3 | LEG_0003: EU invasive list: 12 fish; tilapia, carp, catfish, water spinach not listed | Tier 1, high, single source (closed official list) | **Accept** |
| A4 | LEG_0004: EU Reg 708/2007: catfish and carp in Annex IV; tilapia alien in mainland EU; closed-facility rule | Tier 1, high, corroborated | **Accept** |
| A5 | LEG_0005: NVWA 2017: 28 firms with exotics in closed facilities (catfish 12, tilapia 5, carp 5) | Tier 1, medium, single source | **Accept** as a 2017 snapshot |
| A6 | LEG_0006: NVWA names a fish farm permit; conditions not read | Tier 1, medium, corroborated | **Keep as candidate** until the permit conditions are read |
| A7 | LEG_0007: Indonesia list extract: catfish and Nile tilapia not listed | Tier 1 partial, low, single source | **Keep as candidate** |
| A8 | LEG_0008: FAO fact sheet: catfish native pan-African; Nigeria largest producer; RAS in Europe | Tier 2, medium, corroborated | **Accept** |
| A9 | LEG_0009: EC page: catfish is Hungary's main intensive species | Tier 1, medium, single source | **Keep as candidate** (no volume) |
| A10 | LEG_0010: common carp in Indian composite culture since 1957 (FAO/NACA 1985) | Tier 2, medium, single source | **Keep as candidate** (practice, not law) |
| A11 | LEG_0011: India lettuce seed import: phytosanitary certificate, no permit (MICoR) | Tier 1 foreign database, medium, single source | **Keep as candidate** |

## B. Register and filter

| # | Item | Recommendation |
|---|---|---|
| B1 | Register `species_legal_status_v0` (12 rows, India, EU, NL, NG, EG, ID, HU) | **Approve for scenario use** as the legal filter |
| B2 | Strictest-status rule over the chain; "not checked" is flagged, never read as allowed | **Approve** |
| B3 | Break-even view drops banned pairs before ranking; configurator shows a legal line | **Approve** |
| B4 | Re-check each row one year after it was read (judgement, not sourced) | **Approve** |

## C. Model choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Catfish in the many-species step (055 C1) | Keep for markets where legal / drop | **Keep**: the filter removes it in India; it stays for EU, Nigeria and others |
| C2 | Next legal checks | Water spinach and crops in India / EU closed-facility test / NVWA permit conditions / Indian states | **Water spinach and crops in India first** (needed before the many-species step) |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Species Legal Status|Species Legal Status]]
