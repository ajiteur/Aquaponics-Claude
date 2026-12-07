# Approval Batch 049

Status: approved as recommended by Ajit on 2026-12-07 (06:21 Europe/Amsterdam, "All recommended"), with Batches 048-050 in one reply; see [[Project/Approvals/Approval Batches 048 to 050 (one reply)|Approval Batches 048 to 050 (one reply)]]. Opened 2026-12-06 in the thread "Design and maintain the floating raft beds". Ajit asked for the raft bed size, what the plants grow on, how the raft carries the weight over time, and how and when to clean it. He approved option A (research plus raft bed calculator) on 2026-12-06. Rule used: accept corroborated Tier 1 or Tier 2 truths with medium or high confidence; keep the rest as candidates.

Evidence: `data/knowledge/atomic_facts/raft_bed_facts.json`. Model: `data/knowledge/models/raft_bed_models.json`, `src/raft_bed.py`. Run: `runs/raft_bed.json`. Prices: `data/catalog/candidates_batch_049_v0.jsonl`. Answer note: [[Learnings/Raft Beds|Raft Beds]].

## A. Truths (11 candidates)

| # | Truth | Tier, confidence, corroboration | Recommendation |
|---|---|---|---|
| A1 | RAFT_0001: SRAC 454: UVI rafts 8 x 4 ft x 1.5 in EPS; troughs 100 x 4 ft, 12 in water; 20-mil liner; 2 in net pots for leafy greens, 3 in for larger crops; 16 lettuce/m² | Tier 1, high, corroborated | **Accept** |
| A2 | RAFT_0002: SRAC 454: fry, ostracods, snails and tadpoles eat roots; more water movement; solids on roots make anaerobic zones | Tier 1, medium, corroborated | **Accept** |
| A3 | RAFT_0003: VT SPES-464: 2 x 4 ft rafts; 8 in lettuce spacing; large rafts heavy; pond 4-12 in deep; liner protection; plug media | Tier 1, medium, corroborated | **Accept** |
| A4 | RAFT_0004: FAO TP 589 DWC: 30 cm canals, retention 1-4 h, air stones every 2-4 m², solids lower DO, clean rafts with water, no herbivorous fish in canals | Tier 1 (read from a reproduction), medium, corroborated | **Keep as candidate** until read in the FAO PDF (Batch 048), the same rule as Batches 039 and 045 |
| A5 | RAFT_0005: USDA-NIFA raft test: home-cut EPS +300 % weight in one cycle, broke at 5.9 kg; XPS rejected for fire retardants; LLDPE no uptake; chlorine rinse + 48 h drying works | Tier 2, medium, corroborated | **Accept** |
| A6 | RAFT_0006: EPS 100 (18-20 kg/m³, WL(T)5) and XPS (33 kg/m³, WL(T)1.5) data sheets | Tier 3, medium, corroborated | **Keep as candidate** (Tier 3 maker data); use in the model for scenario use |
| A7 | RAFT_0007: coated EPS raft (NSF 61), 2 x 4 ft, 18 holes, 4.02 lb, USD 74.50-149 | Tier 3, low, single source | **Keep as candidate** |
| A8 | RAFT_0008: SFA: calcium hypochlorite doses and times; rinse to < 1 ppm; lettuce harm at 10-40 mg/L | Tier 1, medium, corroborated | **Accept** |
| A9 | RAFT_0009: EPA chlorine criteria 11 µg/L (4-day), 19 µg/L (1-hour) | Tier 1, high, corroborated | **Accept** |
| A10 | RAFT_0010: Currey: clean, then sanitise, each harvest; peracids; root debris | Tier 2, medium, corroborated | **Accept** |
| A11 | RAFT_0011: Friendly Aquaponics: trough mud left 4-6 years | Tier 3, low, conflicting | **Keep as candidate**, context split (design without a solids filter); not used |

## B. Raft bed model and content (scenario use)

| # | Item | Recommendation |
|---|---|---|
| B1 | Model `raft_bed_v0`: troughs, rafts and holes per crop from the bed area; lift and water-uptake check; spare rafts; cleaning schedule | **Approve for scenario use** |
| B2 | Seven raft bed problem cards in the problem guide (area `raft_beds`, station `beds`) | **Approve as game and guide content** |
| B3 | Four price candidates (NL net pot, NL sodium hypochlorite, India calcium hypochlorite, US coated raft cross-check); not wired into cost per kg | **Approve as reviewed manual inputs for scenario use**; wire in a later PR with Batch 044 C3 |

## C. Model choices

| # | Item | Options | Recommendation |
|---|---|---|---|
| C1 | Default raft size | 2 x 4 ft / 4 x 8 ft | **2 x 4 ft**: a lettuce raft weighs about 6 kg at harvest against about 24 kg for 4 x 8 ft |
| C2 | Default cleaning route | rinse wet (FAO, keeps the biofilter, no spares) / sanitise and dry 48 h (food safety, one spare group) | **Rinse wet**, with sanitise-and-dry as a switch for a food-safety plan |
| C3 | Wet case for home-cut EPS | 3 x dry mass as water (USDA-NIFA) / data sheet only | **Keep both cases**, report the worse |
| C4 | Low-freeboard flag | raft sinks more than half its thickness (design choice) / none | **Half the thickness**, low confidence, not sourced |
| C5 | Raft life in the cost view | keep 10 yr (UVI accounts) / 3-10 yr range for home-cut EPS | **Keep 10 yr as listed, flagged**; no durability test gives years |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Learnings/Raft Beds|Raft Beds]]
