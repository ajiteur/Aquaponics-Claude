# How to Read the Graph

Open the graph with **Ctrl+G** (or the graph icon on the left).

## What the colours mean

These colours come from the shared settings in `obsidian-defaults/graph.json`, copied into the vault by `python scripts/setup_obsidian.py` (or `run.bat`). You can change them under the graph's settings, **Groups**; your changes stay on your PC and never block a `git pull`.

Truths are coloured by topic:

| Colour | Topic |
|---|---|
| Dark blue | Nitrogen Cycle |
| Red | pH and Alkalinity |
| Light blue | Oxygen and Water Quality |
| Orange | Fish Growth and Feed |
| Green | Plants and Light |
| Yellow | Energy and Climate |
| Purple | Costs and Economics |
| Brown | Components and Design |
| Dark pink | Published Systems |
| Grey | System Basics |

The other notes:

| Colour | Notes |
|---|---|
| Gold | Concepts: one note per question (for example pH Operating Range), with its truths in a table |
| Teal | Species (Tilapia, Basil, Lettuce) and Markets (Netherlands, India) hubs |
| Light brown | Components: the parts catalog and running prices |
| Lilac | Learnings: model findings, trade-offs, open questions |
| Blue-grey | Project, Reference, Sources and the Truths index |
| Light grey | Atomic Truths, an older grouped view kept for history |

## How it is laid out

- **Three layers: topic, concept, truth.** A topic (for example pH and Alkalinity) links to its concepts, and each concept note lists its truths in a table with the conditions, tier, confidence, certainty and status. Start at [[Concepts/Concepts|Concepts]].
- **Truths are hidden in the global graph.** The graph opens with the filter `-tag:#truth`, so it shows topics, concepts, species, markets and project notes, not 140+ dots. Clear the filter box to see every truth again.
- **Use the local graph to go down to the truths.** Open a concept or topic note and choose **Open local graph** (the note's menu, top-right). It shows that note's own truths and what they link to.
- **Every truth is tagged** with what it contributes to: one or more topics, and the species and markets it is about. The tags live in the source data (`contributes_to`), show as `#topic/...`, `#species/...` and `#market/...`, and become links to the matching hubs.
- **Topic clusters.** A truth sits in the folder of its main topic and links to every topic hub it is tagged with, so each topic forms a coloured cluster around its hub, and truths tagged with two topics sit between them.
- **Species and markets cut across topics.** A truth about tilapia in India links to the Tilapia and India hubs too, so those teal hubs pull together everything about one fish, plant or country.
- **Node size shows weight.** A bigger node has more links. A topic hub that grows has more truths behind it; a small one is a gap worth researching.
- The Source Register lists truth ids as plain text, not links, so it doesn't pull every truth into one blob. A truth's source is in its properties (`source_id`, `source_tier`).

## Useful views

- **Everything, truths included:** clear the filter box (it starts as `-tag:#truth`).
- **One topic:** type `path:"Truths/Nitrogen Cycle"` in the graph's filter box.
- **One concept with its truths:** open the concept note (for example [[Concepts/Fish Growth and Temperature|Fish Growth and Temperature]]) and use **Open local graph**.
- **One species or market with its truths:** open the Tilapia or India note and use **Open local graph** (the note's menu, top-right).
- **Only accepted truths:** filter with `tag:#accepted`. Candidates carry `tag:#candidate`.
- **By tag:** `tag:#species/tilapia`, `tag:#market/india` `tag:#topic/ph-alkalinity` or `tag:#concept/ph-operating-range`. The tag pane (right sidebar) shows how many notes carry each tag, so you can see which areas are growing.
- **Hide the old view:** filter with `-path:"Atomic Truths"`.

## Keeping it tidy

- These notes are generated. Re-run the exports after a canon change (see [[Home|Home]], Notes).
- Close Obsidian before `git pull`, so Obsidian doesn't rewrite its settings folder while git updates it.

## Related Notes

- [[Home|Home]]
- [[Truths/Truths|Truths]]
- [[Concepts/Concepts|Concepts]]
- [[Project/Vault Structure Decisions|Vault Structure Decisions]]
