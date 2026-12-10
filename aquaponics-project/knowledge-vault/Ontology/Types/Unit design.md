---
description: Ontology type unit_design: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Unit design

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

A set of components in one layout: coupled or decoupled, raft or media, sized by a feed-to-plant ratio.

- Type id: `unit_design` in `data/knowledge/ontology/infrastructure.yaml`
- AGROVOC (close match): <http://aims.fao.org/aos/agrovoc/c_9001000>

## Where the records live

- `data/catalog/components_v0.json#design_rules`
- `src/decoupled_loop.py`
- `data/knowledge/models/plant_system_models.json`

## Links

- Unit design **is built from** [[Ontology/Types/Component|Component]]
- Unit design **stands at** [[Ontology/Types/Site|Site]]
- [[Ontology/Types/Water pump|Water pump]] **circulates water in** Unit design
- [[Ontology/Types/Cost per kg (scenario estimate)|Cost per kg (scenario estimate)]] **is computed for** Unit design

## Concepts

- [[Concepts/System Sizing Ratios|System Sizing Ratios]]
- [[Concepts/Feed-to-Plant Ratio|Feed-to-Plant Ratio]]
- [[Concepts/Aquaponics Principles|Aquaponics Principles]]
- [[Concepts/Growing Methods Compared|Growing Methods Compared]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
