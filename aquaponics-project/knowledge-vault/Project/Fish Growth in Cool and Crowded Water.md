# Fish Growth in Cool and Crowded Water

Hand-written summary of the 2026-12-02 research pass on tilapia growth when water is cool, low in oxygen or crowded (open questions UQ-021 and UQ-022), and the 2026-12-03 pass on ammonia, nitrite and small units (UQ-023). Evidence, not a validated result; values are candidates in [[Project/Approvals/Approval Batch 017|Approval Batch 017]]. Full report: `data/sources/research_reports/markdown/Tilapia growth in cool, low-oxygen and crowded water.md`. Truths: FISH_0013 to FISH_0022 in [[Truths/Fish Growth and Feed/Fish Growth and Feed|Fish Growth and Feed]].

## The answers

| Question | Answer | Confidence |
|---|---|---|
| How much less do tilapia eat in cool water (20-26 °C)? | About two thirds of full appetite at 22 °C (evidence range 0.53-0.67), full appetite reached between 25 and 27 °C. The model's cap stays as it was. | Medium |
| Does low oxygen slow growth? | Yes. Small fish (under 100 g) eat fully above about 3 mg/L; fish over 200 g need about 5.5 mg/L. Below that they eat less, and at about 1.5 mg/L they eat about 40% less and convert feed far worse. | Medium |
| Does crowding slow growth? | Only at tens of kg/m3 in tanks (about 14% slower growth between roughly 3-12 kg/m3 at the start and 23-69 kg/m3 at the end). UVI grows fish well at about 60 kg/m3 with strong aeration. | Medium |
| Then why do small aquaponic units lose fish growth at 3-5 kg/m3? | Still not settled (UQ-023). Checked 2026-12-03: not ammonia, nitrite or nitrate either, because the trials measured them and they were tiny (under 0.002 mg NH3-N/L, nitrite under 0.08 mg/L). Left: a small-tank or social effect (a clean-water aquarium trial shows it), CO2 at low pH, or uneaten feed. | Low |
| Does ammonia slow growth? | Yes, above about 0.07 mg NH3-N/L (un-ionised). The one trial that measured intake saw fish eat about half as much at 0.88 mg/L. How fast growth falls between those levels is disputed. | Low (steepness), medium (direction) |

## What changed in the model

- **Low DO lowers appetite** (new, candidate). The scenario's dissolved oxygen is an input, so the same rule works for any location. The shipped scenarios run at 5.5 mg/L and do not change.
- **Cool water:** no change. The evidence range is stored as two sensitivity cases.
- **No crowding term**, on purpose.
- **High ammonia lowers appetite** (new 2026-12-03, candidate, [[Project/Approvals/Approval Batch 021|Approval Batch 021]]). It uses the NH3 the simulation computes from TAN, pH and temperature. Run with the "steep" and "off" cases. No nitrite term. Report: `data/sources/research_reports/markdown/Tilapia growth vs ammonia and nitrite in small units.md`. Truths: FISH_0023 to FISH_0032.

## Problems and counter-measures

| Problem | When | Counter-measure | Time frame |
|---|---|---|---|
| Water below about 25 °C | Cool season, unheated tanks | Feed to appetite (extra feed only fouls the water); cover and insulate tanks; heat only if the numbers pay | Short: feeding. Medium: covers. Long: heating sized from the site's water temperature |
| DO below the threshold for the fish size | Warm afternoons, heavy feeding, weak aeration | Keep the daily mean DO above about 3 mg/L for small fish and 5.5 mg/L for big fish; feed less on low-DO days | Short: cut feed. Medium: more aeration (see [[Learnings/Simulation Findings Log|Simulation Findings Log]], oxygen balance) |
| Un-ionised ammonia above about 0.05-0.07 mg NH3-N/L | High pH, warm water, young biofilter, overfeeding | Test TAN and pH; cut feed until NH3 falls; keep fish water near pH 7; let the biofilter mature before full stocking | Short: feed and test. Medium: biofilter sized to the feed |
| Nitrite above about 0.3 mg/L | New or overloaded biofilter | Add salt to keep chloride 6-10 times the nitrite; cut feed | Short |
| Growth collapses when fish are added to a small unit, though water tests are fine | 3-5 kg/m3 in tanks of 1 m3 or less | Stock small units lightly (1.5 kg/m3 grew as expected in the Algeria trial); feed to appetite and remove leftover feed; aerate in a way that also strips CO2; log pH and alkalinity | Short: feeding. Medium: aeration, bigger tanks |

## Related Notes

- [[Project/Approvals/Approval Batch 017|Approval Batch 017]]
- [[Project/Water Temperature Targets|Water Temperature Targets]]
- [[Project/Status and Roadmap|Status and Roadmap]]
