---
description: Ontology type alkalinity: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Alkalinity

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

Acid-buffering capacity of the water (as CaCO3). Nitrification uses it up.

- Type id: `alkalinity` in `data/knowledge/ontology/chemicals.yaml`
- Is a: [[Ontology/Types/Water or air variable|Water or air variable]]
- AGROVOC (close match): <http://aims.fao.org/aos/agrovoc/c_8721>

## Where the records live

- `src/ph_buffer.py`

## Links

- Alkalinity **buffers** [[Ontology/Types/pH|pH]]
- [[Ontology/Types/Nitrifying bacteria|Nitrifying bacteria]] **use up** Alkalinity
- [[Ontology/Types/Base (pH buffer) chemical|Base (pH buffer) chemical]] **restores** Alkalinity
- [[Ontology/Types/Make-up water|Make-up water]] **brings** Alkalinity

## Concepts

- [[Concepts/Acid from Nitrification|Acid from Nitrification]]
- [[Concepts/Source Water Alkalinity|Source Water Alkalinity]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
