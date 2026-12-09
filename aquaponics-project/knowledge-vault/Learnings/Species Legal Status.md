# Species Legal Status

May this fish or crop be farmed here, and on which conditions? Written by hand, 2026-12-08. Candidates in [[Project/Approvals/Approval Batch 056|Approval Batch 056]]. Truths: LEG_0001-0011 under [[Concepts/Species Legal Status by Market|Species Legal Status by Market]].

**Answer.** Ajit's claim is correct: India bans the breeding and culture of African catfish in every state (Tier 1 source). Tilapia, our base fish, is legal in India only with conditions. In the EU, catfish and carp are allowed; tilapia needs a closed (recirculating, escape-proof) unit. Every Dutch fish farm needs an NVWA permit. No pair that the model ranks today is banned, so no result changes.

**Limit.** Read from official texts where possible. This is not legal advice. Check with the local authority before you buy fish or seed.

## 1. Status by species and market

| Species | India (national; states inherit) | EU | Netherlands (adds to EU) |
|---|---|---|---|
| Nile tilapia | Conditions (LEG_0002) | Conditions: closed facility (LEG_0004) | Permit needed (LEG_0006) |
| Common carp | Allowed, no restriction found (LEG_0010) | Allowed, Annex IV (LEG_0004) | Permit needed |
| African catfish | **Banned** (LEG_0001) | Allowed, Annex IV (LEG_0004) | Permit needed; 12 firms in 2017 (LEG_0005) |
| Basil, lettuce, coriander, water spinach | Not checked | Allowed, not on the invasive list (LEG_0003) | Allowed (EU) |
| Lettuce seed import | Conditions: phytosanitary certificate (LEG_0011) | Not checked | Not checked |

Conditions for tilapia in India (April 2020 guidelines):

1. Register the farm with the State Fisheries Department.
2. Farm only monosex male or sterile fish.
3. Buy seed only from registered hatcheries.
4. In a recirculating unit, stock not more than 150 fish per m³ and use floating feed.
5. Do not connect the farm directly to a stream, river or canal.

The starter unit stocks 47 fish per tank. That is about 40 fish per m³ if the 4,700 L is split over 4 tanks (our arithmetic), so it is under the 150 limit.

## 2. How the filter works

- The register is `data/knowledge/regulatory/species_legal_status_v0.json`. The code is `src/species_legal.py`.
- A market maps to a chain of jurisdictions, for example Karnataka -> India, or Netherlands -> EU.
- The strictest status in the chain wins. A level with no row is "not checked" and is shown.
- The break-even view drops a crop and fish pair when either one is banned. It lists the pair as "NOT RANKED" with the reason. Other statuses are shown on each row.
- The configurator shows one "legal" line for its fish and plant.
- A new market needs data only: a jurisdiction, its parent, a region id and its rows.
- "Not checked" is never read as allowed.

## 3. Where African catfish is legal and proven

| Country | Legal | Proven |
|---|---|---|
| Nigeria | Allowed (native) | Largest producer (FAO); aquaponic trial in Abuja (GLB_0001) |
| Netherlands | Permit needed | RAS farms; 12 firms in 2017 (LEG_0005, LEG_0008) |
| Hungary | Allowed | Main intensive species (LEG_0009) |
| Egypt | Allowed (native) | Farming occurs; volume not read (LEG_0008) |
| Indonesia | Allowed (partial list read) | Bucket trial (GLB_0015) |
| India | Banned | Not an option |

This table shows where catfish is legal and farmed. It does not say where it pays. When catfish enters the model (Batch 055 C1), cost per kg will decide that, with the register as the first filter.

## 4. Gaps

- Crop culture in India: water spinach checked 2026-12-09 (LEG_0017); the other crops are not checked.
- State-level rules in the four Indian states.
- NVWA permit conditions, and whether a small unit needs the full permit.
- Whether a small aquaponic unit counts as a "closed aquaculture facility" in the EU.
- Full annex of Indonesia's Permen KP 19/2020.
- Catfish production volume per country (FAO FishStat).

## 5. Re-check

Each row has a `recheck_by` date one year after it was read. One year is a judgement, not a sourced interval.

## 6. Sources per value

| Value | Source | Tier |
|---|---|---|
| India catfish ban | Department of Fisheries affidavit to the NGT, 2025 | Tier 1 |
| India tilapia conditions | Tilapia guidelines, revised April 2020 | Tier 1 |
| India common carp | FAO/NACA 1985 | Tier 2 |
| India lettuce seed import | MICoR (Australian Government) | Tier 1 |
| EU invasive list | Implementing Regulation 2016/1141 (2025) | Tier 1 |
| EU alien species in aquaculture | Regulation 708/2007 (2022) | Tier 1 |
| NL permit and firms | NVWA | Tier 1 |
| Catfish producers | FAO fact sheet (via The Fish Site); EC Hungary page | Tier 2, Tier 1 |
| Indonesia list | KKP extract | Tier 1 (partial) |

Full report: `data/sources/research_reports/markdown/Species legal status by market.md`.

## 7. Many-species shortlist (added 2026-12-09)

Candidates in [[Project/Approvals/Approval Batch 058|Approval Batch 058]]. Truths LEG_0012-0017. Prices for the same species are in `data/catalog/candidates_batch_058_v0.jsonl` (SPP_0001-0010).

| Species | India | EU | Netherlands |
|---|---|---|---|
| Rainbow trout | Allowed (LEG_0015, LEG_0016) | Allowed, Annex IV (LEG_0012) | Permit needed |
| Pangasius | Allowed, no ban found (LEG_0015, low confidence) | Conditions: closed facility (LEG_0012) | Permit needed |
| Rohu | Allowed, native (LEG_0015) | Conditions: closed facility | Permit needed |
| Barramundi | Allowed, native (LEG_0015) | Conditions: closed facility | Permit needed |
| Water spinach | Allowed, no ban found (LEG_0017, low confidence) | Allowed (LEG_0003) | Allowed |
| Pak choi, Swiss chard, mint, tomato, amaranth, kale, watercress, cucumber, pepper | Not checked | Allowed, not on the invasive list (LEG_0013) | Allowed |

No new species is banned in India, the EU or the Netherlands. In the Netherlands, every fish needs the NVWA fish farm permit. Pangasius, rohu and barramundi also need a closed unit in the EU, like tilapia.

**Conflict flagged.** The Department of Fisheries Annual Report 2025 says only GIFT tilapia is permitted in closed or confined water. The 2020 guideline (LEG_0002) says Nile tilapia or improved strains. The tilapia row is not changed (Batch 058 C2).

Report: `data/sources/research_reports/markdown/Many species legal and price first pass.md`.

## Related Notes

- [[Learnings/Learnings|Learnings]]
- [[Learnings/Leading Countries and Leads|Leading Countries and Leads]]
- [[Project/Glados Review 2026-12-08 Species Legal Register|Glados Review 2026-12-08 Species Legal Register]]
