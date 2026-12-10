# Approval Batch 063

Status: waits for Ajit. Opened 2026-12-10 in the thread "Build the project ontology before adding species". Ajit chose option C on 2026-12-10: types, links, species template, check test, Obsidian notes, and an OWL copy. Map: [[Ontology/Ontology|Ontology]]. Contract: `docs/ontology_contract.md`.

No new atomic truths and no new values. The items are structure (types, links, fields) and outside ids.

## B. Structure and ids

| # | Item | Source, tier, confidence | Recommendation |
|---|---|---|---|
| B1 | 95 types in 8 files (organisms, chemicals, processes, infrastructure, operations, economics, risks, knowledge). Each type names where its records live and the concepts it maps to. All 50 concepts map to a type. | Built from the repo's own data files | **Approve** |
| B2 | 87 relations, for example fish eats feed, feed releases TAN, bacteria convert TAN, plant takes up nitrate, aeration supplies DO, problem is countered by countermeasure | Built from the existing models and concepts; no values | **Approve** |
| B3 | Species template: 11 fish fields and 12 plant fields, each "card" or "run". A catalog species must have all card fields (test). Today: tilapia, basil and lettuce have all fields; common carp lacks profile pH, temperature, DO and NH3 limits (run, known gap from Batch 057 C2) | Gap audit of 2026-12-09 | **Approve** |
| B4 | GBIF ids for 17 species (7 fish, 10 crops). Pak choi and kale names are GBIF synonyms; Swiss chard, mint and amaranth have no id until a species is picked | GBIF Backbone Taxonomy, Tier 1 for names, high; read 2026-12-10 | **Approve** as name ids only, not evidence |
| B5 | AGROVOC close-match links for 16 types (for example nitrification, nitrates, dissolved oxygen, fish feeds, aquaponics) | FAO AGROVOC, Tier 1 for terms, high; read 2026-12-10 | **Approve** as close matches only |

## C. Choices

| # | Choice | Recommendation |
|---|---|---|
| C1 | The ontology files hold a JSON body (valid YAML 1.2), so CI reads them without extra packages | **Approve** |
| C2 | Markets, species and parts stay records, not types (location-agnostic model) | **Approve** |
| C3 | The OWL file and the `Ontology/` notes are generated; a test fails when they are stale. The species thread runs `src/export_ontology.py` after it adds species | **Approve** |
| C4 | Open gaps: carp profile limits, GBIF ids for chard, mint and amaranth, AGROVOC links for the other types | **Approve** as the open list |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Ontology/Ontology|Ontology]]
- [[Ontology/Species Template|Species Template]]
