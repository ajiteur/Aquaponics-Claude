---
description: Ontology type price: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Price

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

A price for one item in one market, with VAT basis, source tier and confidence.

- Type id: `price` in `data/knowledge/ontology/economics.yaml`
- AGROVOC (close match): <http://aims.fao.org/aos/agrovoc/c_6178>

## Where the records live

- `data/catalog/components_v0.json#running_inputs`
- `data/catalog/candidates_batch_*_v0.jsonl`
- `data/knowledge/atomic_facts/species_price_facts.json`

## Links

- Price **applies in** [[Ontology/Types/Market|Market]]
- Price **is taxed by** [[Ontology/Types/Tax rule|Tax rule]]
- Price **is paid in** [[Ontology/Types/Sales channel|Sales channel]]
- [[Ontology/Types/Organism|Organism]] **has price** Price
- [[Ontology/Types/Component|Component]] **has price** Price
- [[Ontology/Types/Cost per kg (scenario estimate)|Cost per kg (scenario estimate)]] **uses** Price

## Concepts

- [[Concepts/Market Prices|Market Prices]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
