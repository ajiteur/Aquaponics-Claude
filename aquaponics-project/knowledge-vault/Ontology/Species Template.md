---
description: Fields every fish or crop needs; which species have them.
generated_by: src/export_ontology.py
---

# Species Template

> Generated from `data/knowledge/ontology/*.yaml`. Do not edit by hand.

A **card** field is needed for a species card and a cost row. A **run** field is needed to run the
species in the daily and year simulation. A new species must have all card fields before it goes on
the card table. Missing fields are gaps to research, never values to guess.

## Fish

| Field | Level | tilapia | common_carp |
|---|---|:-:|:-:|
| sizing | card | yes | yes |
| scientific name | card | yes | yes |
| legal status per market | card | yes | yes |
| sale price | card | yes | yes |
| fingerling price | card | yes | yes |
| stage sizes and density limits | run | yes | yes |
| feeding plan | run | yes | yes |
| deaths by phase | run | yes | yes |
| species profile: pH, temperature, DO | run | yes | missing |
| NH3 limits | run | yes | missing |
| growth model (ration, FCR, temperature) | run | yes | yes |

## Plants

| Field | Level | basil | lettuce | coriander |
|---|---|:-:|:-:|:-:|
| sizing: cycle, density, yield | card | yes | yes | yes |
| water use (Kc, L/kg) | card | yes | yes | yes |
| nursery days | card | yes | yes | yes |
| scientific name | card | yes | yes | yes |
| legal status per market | card | yes | yes | yes |
| sale price | card | yes | yes | yes |
| seed price | card | yes | yes | yes |
| species profile: pH, temperature | run | yes | yes | yes |
| N uptake shape | run | yes | yes | yes |
| nursery conditions | run | yes | yes | yes |
| labour minutes | run | yes | yes | yes |
| engine runs it daily | run | yes | yes | yes |

## Outside ids (GBIF)

GBIF Backbone Taxonomy, species/match API, read 2026-12-10 by the ontology thread. A key identifies the name; it is not evidence for any value.

| Species | GBIF key | GBIF name | Status |
|---|---|---|---|
| tilapia | [4285694](https://www.gbif.org/species/4285694) | Oreochromis niloticus (Linnaeus, 1758) | ACCEPTED |
| common_carp | [4286975](https://www.gbif.org/species/4286975) | Cyprinus carpio Linnaeus, 1758 | ACCEPTED |
| african_catfish | [5202793](https://www.gbif.org/species/5202793) | Clarias gariepinus (Burchell, 1822) | ACCEPTED |
| rainbow_trout | [5204019](https://www.gbif.org/species/5204019) | Oncorhynchus mykiss (Walbaum, 1792) | ACCEPTED |
| pangasius | [2340714](https://www.gbif.org/species/2340714) | Pangasianodon hypophthalmus (Sauvage, 1878) | ACCEPTED |
| rohu | [5206083](https://www.gbif.org/species/5206083) | Labeo rohita (Hamilton, 1822) | ACCEPTED |
| barramundi | [2393172](https://www.gbif.org/species/2393172) | Lates calcarifer (Bloch, 1790) | ACCEPTED |
| basil | [2927096](https://www.gbif.org/species/2927096) | Ocimum basilicum L. | ACCEPTED |
| lettuce | [7403263](https://www.gbif.org/species/7403263) | Lactuca sativa L. | ACCEPTED |
| coriander | [3034871](https://www.gbif.org/species/3034871) | Coriandrum sativum L. | ACCEPTED |
| water_spinach | [2928525](https://www.gbif.org/species/2928525) | Ipomoea aquatica Forssk. | ACCEPTED |
| tomato | [2930137](https://www.gbif.org/species/2930137) | Solanum lycopersicum L. | ACCEPTED |
| watercress | [7701037](https://www.gbif.org/species/7701037) | Nasturtium officinale R.Br. | ACCEPTED |
| cucumber | [2874569](https://www.gbif.org/species/2874569) | Cucumis sativus L. | ACCEPTED |
| pepper | [2932944](https://www.gbif.org/species/2932944) | Capsicum annuum L. | ACCEPTED |
| pak_choi | [3042702](https://www.gbif.org/species/3042702) | Brassica rapa subsp. chinensis (L.) Hanelt | SYNONYM |
| kale | [3042870](https://www.gbif.org/species/3042870) | Brassica oleracea var. sabellica L. | SYNONYM |
| swiss_chard | gap | Cultivar group, not a GBIF taxon; not looked up. | |
| mint | gap | Mentha spp. is a genus; pick the species first. | |
| amaranth | gap | Amaranthus spp. is a genus; pick the species first. | |

## Related Notes

- [[Ontology/Ontology|Ontology]]
- [[Species/Species|Species]]
