# Aquaponics Knowledge Vault

## Start here

- [[Project/Project|Project]]: rules, status, decisions
- [[Concepts/Concepts|Concepts]]: one note per question (topic, then concept, then truths), each with a table of its truths
- [[Truths/Truths|Truths]]: evidence-backed facts, one note each, filed by topic
- [[Species/Species|Species]]: tilapia, basil and lettuce hubs
- [[Ontology/Ontology|Ontology]]: map of what exists in the farm model and how it links; the [[Ontology/Species Template|Species Template]] shows what a new species needs
- [[Markets/Markets|Markets]]: Netherlands and India hubs
- [[Learnings/Location Factors|Location Factors]]: why the site matters, the equipment each local condition forces, and its cost per kg
- [[Learnings/Learnings|Learnings]]: what the model shows, trade-offs, open questions
- [[Learnings/Knowledge Coverage|Knowledge Coverage]]: which areas are growing, which are thin, and why
- [[Inbox/Inbox|Inbox]]: drop anything here
- [[Project/How to Run Locally|How to Run Locally]]: run things yourself
- [[Project/Status and Roadmap|Status and Roadmap]]: where things stand and what's next
- [[Project/Lessons for Agents|Lessons for Agents]]: process mistakes and their fixes, read by every thread at the start
- [[Learnings/Aquaponics MVP Operating Manual|Operating Manual]]: how work is done, what can and can't be claimed

## Reference

- [[Components/Components|Components]]: the component catalog with NL and India prices, VAT basis and reliability, plus running prices
- [[Project/Approvals/Approvals|Approvals]]: every approval batch and its outcome
- [[Sources/Source Register|Source Register]]: every source and research file
- [[Learnings/contradictions_log|Open Questions and Contradictions]]
- [[Reference/Glossary and Naming Conventions|Glossary and Naming Conventions]]
- [[Reference/How to Read the Graph|How to Read the Graph]]: colours, clusters and useful filters
- [[Project/Vault Structure Decisions|Vault Structure Decisions]]: why the vault is built this way, what was tried, and what to change when. Read it before changing the structure.
- [[Atomic Truths/Atomic Truths|Atomic Truths]]: truths grouped by older source file (the Truths folder is the main view)

## Notes

- This vault is the reading layer. The JSON files in `data/knowledge/` are the [[Reference/Glossary and Naming Conventions#Canonical|canonical]] source of truth.
- Truths, Concepts, Components, Species, Markets, Atomic Truths, Source Register and Open Questions are [[Reference/Glossary and Naming Conventions#Derived|derived]] exports. Don't edit them by hand.
- Project, Learnings logs and Inbox notes are written by hand.
- Every truth and findings entry is tagged with the topics, concepts, species and markets it contributes to (`src/truth_tags.py`).
- Exports: `src/export_truths_to_vault.py`, `src/export_registers_to_vault.py`, `src/export_catalog_to_vault.py`, `src/export_hubs_to_vault.py`, `src/export_coverage_to_vault.py`, `src/export_ontology.py` (Ontology) and `src/export_obsidian_vault.py` (Atomic Truths). Re-run them after a canon or catalog change.

## Related Notes

- [[Project/Project|Project]]
- [[Truths/Truths|Truths]]
- [[Components/Components|Components]]
- [[Sources/Source Register|Source Register]]
