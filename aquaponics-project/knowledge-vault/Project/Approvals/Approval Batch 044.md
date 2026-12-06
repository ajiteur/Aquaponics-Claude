# Approval Batch 044

Status: approved. Approved as recommended by Ajit on 2026-12-06 (21:24 Europe/Amsterdam, "Merged and approve 043 to 047 as recommended"), after he merged PR #129. See [[Project/Approvals/Approval Batches 043 to 047 (one reply)|Approval Batches 043 to 047 (one reply)]]. Opened 2026-12-05 in the thread "Cost the nursery, tanks and maintenance". Ajit asked for research on the parts and costs to set up the nursery, fish tanks and grow tanks, the timing of maintenance, the parts needed for maintenance, and what to avoid, with reasons. He chose "research and record only" on 2026-12-05: nothing goes into cost per kg until this batch is approved. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/maintenance_materials_facts.json`, `data/catalog/candidates_batch_044_v0.jsonl`. Report: `data/sources/research_reports/markdown/Setup and maintenance parts and practice.md`. Answer note: [[Learnings/Setup and Maintenance Guide|Setup and Maintenance Guide]].

## A. Truths (15 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | MNT_0001: FAO tank materials: inert plastic or fibreglass, UV-resistant, food-grade, no ex-chemical containers, light colour, round, covered | Tier 1, high, corroborated | **Accept** |
| A2 | MNT_0002: Aqu@teach: avoid galvanised (zinc); PE best outdoors; PP porous; PVC brittle below 0 °C | Tier 2, medium, corroborated | **Accept** |
| A3 | MNT_0003: NIH ORF: zinc, copper/brass and cadmium leach from fittings; avoid porous or flaking materials | Tier 2, medium, corroborated | **Accept** |
| A4 | MNT_0004: FAO plumbing: food-grade, never used for toxics, opaque pipes, PVC cement | Tier 1, medium, corroborated | **Accept** |
| A5 | MNT_0005: FAO and OASE pump care: inlet filter every 2-3 weeks, full clean at least twice a year | Tier 1, medium, corroborated | **Accept** |
| A6 | MNT_0006: Hiblow: replace diaphragms and valves every 1-1.5 years | Tier 3, medium, single source | **Keep as candidate** |
| A7 | MNT_0007: air stones: service yearly, replace when cracked, keep spares | Tier 3 (FAO Tier 1 agrees on cleaning), medium, corroborated | **Keep as candidate** |
| A8 | MNT_0008: pH probes last 1-2 years; calibrate monthly; store in KCl | Tier 3, medium, corroborated (two makers) | **Keep as candidate** |
| A9 | MNT_0009: FAO component tasks: daily, weekly, monthly | Tier 1, medium, corroborated | **Accept** |
| A10 | MNT_0010: UVI cleaning: clarifier 3 times a day, netting 1-2 times a week | Tier 1, high, corroborated | **Accept** |
| A11 | MNT_0011: 20-mil PE liner life 12-15 years; no neoprene liners | Tier 1, medium, corroborated | **Accept** |
| A12 | MNT_0012: FAO canals and rafts: seal concrete; clean rafts, do not let them dry | Tier 1, medium, corroborated | **Accept** |
| A13 | MNT_0013: NECAFS and VT: sanitise rafts with a labelled sanitiser; board edges shed flakes; protect liners | Tier 1, medium, corroborated | **Accept** |
| A14 | MNT_0014: FAO media beds: no limestone, wash media, weekly flush | Tier 1, medium, corroborated | **Accept** |
| A15 | MNT_0015: UMD low-cost IBC build (US 2023 prices) | Tier 1, low, single source | **Keep as candidate** |
| A16 | GRADE certainty for the 15 as recorded | | **Approve** |

## B. Prices and tax (scenario use only)

| # | Item | Recommendation |
|---|---|---|
| B1 | 16 priced items in `candidates_batch_044_v0.jsonl` (nursery, fittings, round tank, net pots, spares; NL and India) | **Approve for scenario use** |
| B2 | India GST rule `india_gst_setup_items_2025`: plastics 18 %; farm machinery, drip and fish nets 5 %; fish feed 0 % | **Approve for scenario use**; HSN 9027 (pH meters) 5 % vs 18 % stays open |
| B3 | Where a listing does not say if VAT/GST is included, show a with-and-without bound | **Approve** |

## C. Model and vault choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | New concept "Maintenance and Safe Materials" | approve / fold into Components and Design | **Approve** |
| C2 | PE liner life in the catalog | keep 10 years / 10 years base with 15 years as the high case | **10 base, 15 high**: SRAC 454 gives 12-15 years expected life |
| C3 | Next build: add nursery set-up, plug media and yearly spares to the configurator cost per kg | build in a later PR / not now | **Build in a later PR** after this approval |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Setup and Maintenance Guide|Setup and Maintenance Guide]]
