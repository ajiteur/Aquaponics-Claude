# Approval Batch 057

Status: Approved as recommended by Ajit on 2026-12-09 (18:22 Europe/Amsterdam, "All recommended"); see [[Project/Approvals/Approval Batches 054 to 061 (one reply)|Approval Batches 054 to 061 (one reply)]]. Opened 2026-12-09 in the thread "Audit the whole system for gaps before adding species". Ajit chose option A on 2026-12-09: fix the four run gaps first, then populate many crops and fish. Plan and audit: [[Project/Whole System Gap Audit|Whole System Gap Audit]].

No new atomic truths. All items are model and profile values for scenario use. Model results are scenario estimates, not validated.

## B. Models, profiles and rules

| # | Item | Source, tier, confidence | Recommendation |
|---|---|---|---|
| B1 | Generic fish path: the year run reads the fish species from the scenario (tilapia, common carp; any fish with a profile) | Code change, no value | **Approve** |
| B2 | Common carp growth model `common_carp_feed_temperature`: FAO bioenergetic upkeep (kmin 0.0104, n 0.5166, s 0.0027, Tmin 10.1, Topt 30.6, Tmax 36.2) and marginal FCR 1.52 from b 0.7129, a 0.0786 | FAO W5268E Annex 3, Tier 1, medium (pond-calibrated, Poland 1969-1974) | **Approve for scenario use** |
| B3 | Carp intake capacity = FAO carp feeding table (FEED_0008/0013) x 0.78; marginal FCR 2.5 at 17 °C to 1.52 at 23 °C | Huisman 1974 tank tables, fitted by us (in-sample), medium-low | **Approve for scenario use**; held-out check: Hungarian RAS end weight 6-42 % low |
| B4 | Carp feeding plan capped at the growth model's intake capacity (same rule as tilapia) | Model rule | **Approve** |
| B5 | Carp market channel default `tropical_one_season`, 600 g (CARP_0006) | Accepted truth | **Approve** |
| B6 | Carp profile ranges: pH 6.5-9.0 (FAO CASIP), temperature 23-30 °C (CARP_0001). Tolerated ranges, min DO and NH3 limits are gaps | Tier 1 | **Approve**; gaps stay open |
| B7 | Water temperature rule: monthly water = monthly mean outside air + structure offset (offset 0, a gap) | Boyd 2010 (Tier 3) + FAO ac174e §2.2 (Tier 1), low | **Approve for scenario use** as a first rule; run offsets as sensitivity |
| B8 | Fish fit per site: months fed and months in the preferred band | Model rule | **Approve** |
| B9 | Coriander profile (canon + runtime): pH 6.5-7.5, 18-27 °C (OMAFRA); tolerated = preferred (labelled assumption); shoot DM 0.087, tissue N 0.0592 (CORI_0001, CORI_0005); yield anchor 1.22 kg/m² per 16 days; nitrate anchor a gap | Tier 1-2, medium-low | **Approve for scenario use** |
| B10 | Coriander `simulation_supported: true` in species sizing | Follows B9 | **Approve** |
| B11 | Iron target 2 mg/L Fe in the water | SRAC 454 + FAO TP 589, Tier 1, medium | **Approve for scenario use** |
| B12 | Fe-DTPA is 11 % Fe (chelate dose = make-up water x 2 mg/L / 0.11, lower bound) | Product data, Tier 3, low | **Approve for scenario use**; Fe-DTPA price stays a gap |

## C. Choices

| # | Choice | Recommendation |
|---|---|---|
| C1 | K and Ca come with the pH base (KOH or Ca(OH)2, SRAC 454); no separate K or Ca dose line yet | **Approve**; fruit crops get their own check in the species step |
| C2 | Known gaps stay open: carp NH3 and DO limits, carp table above 1 kg, coriander nitrate anchor and light response, structure offset, Fe dose rate and price | **Approve** as the open list |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Whole System Gap Audit|Whole System Gap Audit]]
