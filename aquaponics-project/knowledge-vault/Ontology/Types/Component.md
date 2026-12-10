---
description: Ontology type component: what it is, where its records live, and what it links to.
generated_by: src/export_ontology.py
---

# Component

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

A buyable part of the unit, with a price per market.

- Type id: `component` in `data/knowledge/ontology/infrastructure.yaml`
- Kinds: [[Ontology/Types/Fish tank|Fish tank]], [[Ontology/Types/Grow unit|Grow unit]], [[Ontology/Types/Biofilter|Biofilter]], [[Ontology/Types/Solids filter|Solids filter]], [[Ontology/Types/Water pump|Water pump]], [[Ontology/Types/Aerator|Aerator]], [[Ontology/Types/Backup power|Backup power]], [[Ontology/Types/Heater|Heater]], [[Ontology/Types/Grow light|Grow light]], [[Ontology/Types/Shading|Shading]], [[Ontology/Types/Structure|Structure]], [[Ontology/Types/Monitoring device|Monitoring device]], [[Ontology/Types/Water treatment|Water treatment]], [[Ontology/Types/Harvest and post-harvest gear|Harvest and post-harvest gear]]

## Where the records live

- `data/catalog/components_v0.json`
- `data/catalog/candidates_batch_*_v0.jsonl`

## Links

- Component **has price** [[Ontology/Types/Price|Price]]
- [[Ontology/Types/Energy use|Energy use]] **is drawn by** Component
- [[Ontology/Types/Unit design|Unit design]] **is built from** Component
- [[Ontology/Types/Farm task|Farm task]] **works on** Component
- [[Ontology/Types/Capital cost|Capital cost]] **is the cost of** Component
- [[Ontology/Types/Problem|Problem]] **shows at** Component
- [[Ontology/Types/Countermeasure|Countermeasure]] **may need** Component

## Concepts

- [[Concepts/Capital Costs and Depreciation|Capital Costs and Depreciation]]
- [[Concepts/Maintenance and Safe Materials|Maintenance and Safe Materials]]

## Related Notes

- [[Ontology/Ontology|Ontology]]
