# Glados Review 2026-12-08 Species Legal Register

Glados run on the plan and the result of the species legal register (thread "List banned fish and crops by market", asked by Ajit 2026-12-08). Prompt and checklist: [[Project/Glados Question Persona|Glados Question Persona]]. Written by hand. Save point: save-point-030. Open batch: 056.

**Limit.** Glados copies Ajit's style, not his knowledge. A "pick up" is a candidate for work, not a decision.

## Questions on the plan

| # | Question | Verdict | Checks failed | Error in the thinking | Evidence |
|---|---|---|---|---|---|
| 1 | Is tilapia itself legal in India, without conditions? | pick up | none | | Done: conditions found (LEG_0002) |
| 2 | Can we not grow catfish in a closed indoor unit where it cannot escape? | narrow it | 5 | The Indian ban covers all culture, so a closed unit does not help. Only an official exemption would. | LEG_0001 |
| 3 | Which seeds are banned? | narrow it | 6 | Our crops are not banned in the EU; the real limits are seed import and plant health rules. | LEG_0003, LEG_0011 |
| 4 | If catfish is best, why not move the farm to Africa? | not now | 3 | It treats a test market as the target. The register shows where catfish is legal; cost per kg decides the rest. | Decisions Log 2026-12-02 |
| 5 | How often does the law change, and how do we know? | pick up | none | | Done: `recheck_by` on every row |

## Questions on the result

| # | Question | Verdict | Checks failed | Error in the thinking | Evidence |
|---|---|---|---|---|---|
| 6 | Does the 150 fish per m³ cap in India limit our tank density? | already answered | 1 | The starter unit is at about 40 fish per m³ (our arithmetic). | [[Learnings/Species Legal Status|Species Legal Status]] section 1 |
| 7 | Does our aquaponic unit count as a "closed facility" in the EU, and at what cost to prove it? | pick up | none | | Gap 4 in the note; ask the NVWA at the first real unit |
| 8 | What does the Dutch NVWA permit cost and how long does it take? | not now | 2 | A permit fee is a set-up cost of a real farm; the base unit model does not need it yet. | Decisions Log 2026-12-02: land prices, power cuts and subsidy tables wait for a prototype; a permit fee is the same kind of factor |
| 9 | Can we not buy all-male tilapia seed in India, and at what price? | narrow it | 5 | Registered hatcheries exist; the seed price is a fingerling price, already a gap in the catalog. | LEG_0002; catalog fingerling price |
| 10 | Is water spinach legal in India? | pick up | none | | Not checked; check before it enters the model (Batch 055 C2) |

## Thinking patterns behind the non-picks

- Treating a physical fix (closed unit) as a legal fix.
- Moving the farm before the cost per kg says so.
- Asking for set-up fees before the base unit works.

## Top picks with a check

1. Water spinach legal status in India and the EU -> verify: a register row with a Tier 1 or 2 source before the many-species step.
2. Closed-facility test for a small unit (EU) -> verify: a written answer from the NVWA or a Tier 1 guidance text.

## Related Notes

- [[Project/Glados Question Persona|Glados Question Persona]]
- [[Learnings/Species Legal Status|Species Legal Status]]
