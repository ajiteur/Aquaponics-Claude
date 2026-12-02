# Approval Batch 012

Status: approved as recommended by Ajit on 2026-12-02 (04:57 Europe/Amsterdam, "i would like to approve batch 012 as recommended"). Applied: every truth now has a `certainty` (40 high, 74 moderate, 24 low; the 7 single-source high truths are moderate). Downgrade reasons were classified by keyword from each `confidence_reason`; 25 could not be classified and say so, so the mapping is a starting point to re-calibrate (Ajit: "our assumptions would then be re-calibrated before we can decide what our priorities would be"). Ranks set: CORE_0013, CORE_0004, CORE_0016 preferred; CORE_0003, CORE_0015 deprecated as duplicates.

Opened: 2026-12-02, against `main` after PR #57. Covers PR #58 (concept layer, hidden truths in the global graph, optional `qualifiers`, `rank` and `certainty` fields, Vault Structure Decisions record). Nothing here changes a value, a status or the simulation. The 33 concept picks are tags, so they need no approval.

## A. Pull requests

| # | PR | Recommendation |
|---|---|---|
| A1 | #58: concept notes, graph filter, optional rank and GRADE fields, Vault Structure Decisions | **Merge.** At `d7bbf6c`: 338 tests OK, integrity PASS, runtime sync no changes, all four vault exports have nothing to write, no conflict markers, merges cleanly with main. The truth files change only by adding concepts to the tags. |
| A2 | This note | Merge any time. |

## B. GRADE certainty for existing truths (not applied until approved)

GRADE is the evidence-certainty scale used in medicine and food research: high, moderate, low, very low, each with named reasons for any downgrade. Today: 76 truths are high confidence, 68 medium and 24 low. Every truth has a `confidence_reason`.

| # | Item | Recommendation |
|---|---|---|
| B1 | Map medium → moderate and low → low, with the downgrade reasons taken from each `confidence_reason` | **Approve.** It is a renaming, not a new judgement. |
| B2 | Map high → high | **Approve, with one exception:** the 7 high-confidence truths that rest on a single source go to moderate, with the downgrade "single source, consistency not checkable". GRADE does not allow high certainty when consistency across studies can't be checked. Their status and values don't change. |

## C. Rank (preferred / normal / deprecated)

Rank marks which of two near-identical truths to cite. A deprecated truth stays in the record with its reason; nothing is deleted and status doesn't change. I compared every pair of truth statements; three pairs are the same claim from the same source (OSU HLA-6729), split twice during extraction. All others stay `normal` (no field written).

| # | Item | Recommendation |
|---|---|---|
| C1 | CORE_0013 "Nitrification is one process in the system that affects pH" and CORE_0003 "Nitrification affects pH in the system" | **CORE_0013 preferred, CORE_0003 deprecated** (reason: duplicate of CORE_0013, same source). |
| C2 | CORE_0004 "When microbes convert ammonia to nitrate, hydrogen ions are released" and CORE_0015 "During nitrification, hydrogen ions are released" | **CORE_0004 preferred, CORE_0015 deprecated** (duplicate of CORE_0004, which names the conversion). |
| C3 | CORE_0016 "The release of hydrogen ions during nitrification lowers pH" and CORE_0005 "Release of hydrogen ions lowers pH" | **CORE_0016 preferred, CORE_0005 normal.** CORE_0005 is the general chemistry rule, not a duplicate, so it stays usable. |
| C4 | PROV_CORE_0001 and PROV_CORE_0002 (pH 6.5 to 7.0 as a compromise / as hospitable, same blog post) | **Both normal.** They make different points (a trade-off vs suitability). |

## Related Notes

- [[Project/Approvals/Approvals|Approvals]]
- [[Project/Approvals/Approval Batch 011|Approval Batch 011]]
- [[Project/Vault Structure Decisions|Vault Structure Decisions]]
