# FAO TP 589 PDF check

Date: 2026-12-06. Thread: "Firm feeding values from FAO TP 589". Approval: Approval Batch 048 (waits for Ajit), `knowledge-vault/Project/Approvals/Approval Batch 048.md`.

## Goal

Check the truths that quote FAO Fisheries and Aquaculture Technical Paper 589 against the FAO PDF. Earlier threads read the text through the FarmHub reproduction, because fao.org is blocked from the cloud container. Batch 039 and Batch 045 kept those truths as candidates until someone read the FAO PDF.

## Source

Somerville C, Cohen M, Pantanella E, Stankus A, Lovatelli A (2014). Small-scale aquaponic food production: Integrated fish and plant farming. FAO Fisheries and Aquaculture Technical Paper 589. Rome, FAO. <https://www.fao.org/4/i4021e/i4021e.pdf>.

- Tier 1 (FAO official technical paper). Source gate: trusted.
- Method: Ajit saved `i4021e.pdf` (288 pages, 58.8 MB) from fao.org in `data/sources/research_reports/raw/` on his PC. The PDF is not committed (too large). The text was read with `pdftotext`, and each quote was matched word for word by a script. Page numbers are the printed page numbers (PDF page = printed page + 22).
- Text-layer note: the PDF drops some capital letters at the start of list items ("emove" for "Remove") and mixes table columns. Those quotes were checked by eye in the layout text.
- What did not work: the browser pane showed the PDF but gave no text, and the classifier blocked loading pdf.js into the page. Other copies (FAO Open Knowledge, a City of Phoenix copy, pdfcoffee) were blocked or cut short.

## Results: candidates checked (14)

| Truth | Pages | Result |
|---|---|---|
| FEED_0005 meals, 30-minute rule, appetite | 133-134, 136 | All quotes match. |
| FEED_0006 1-2 % at grow-out, storage | 106-108 | All quotes match. The 1-2 % is for "most cultured fish (as discussed in this publication)". |
| PRB_0001 pump stops, power cut options | 138 | All quotes match. |
| PRB_0002 low oxygen, fish not eating, leaks | 109, 137-138 | Quotes match. Wording corrected: Table 8.4 calls the sign "piping"; p. 109 defines it as gasping for air at the surface. |
| PRB_0003 pumps, plumbing, air stones | 44, 49-53 | Quotes match. Wording corrected: at least two air lines with air stones in a 1 000 L tank (one more in the biofilter); mild acid only "if necessary"; sump one-fourth to one-third of the fish tank volume. |
| PRB_0004 start-up and cycling | 126-127, 133, 135 | Quotes match. Wording corrected: 4 mg/L ammonia is the level "harmful for bacteria" during cycling. |
| PRB_0005 daily, weekly, monthly routine | 136 | All quotes match. |
| NPRB_0003 plant pests | 94-100 | All quotes match. |
| MNT_0001, 0004, 0005, 0009, 0012, 0014 (accepted in Batch 044) | 42-44, 50, 53, 56-58, 63, 69-70, 136 | FAO quotes match. Citation and pages only; the values do not change. The OASE quotes in MNT_0005 were not part of this check. |

For each one: the source id is now `fao_tp589_somerville_2014`, the citation names the FAO PDF and pages, the source gate is trusted, and the "read through a reproduction" downgrade is removed. A `pdf_check` block records the method and pages.

## Results: cross-checks of guidance (OPG)

| Truth | FAO finding | Effect |
|---|---|---|
| OPG_0003 feed less when DO is low | "most fish require 4-5 mg/litre" (p. 108); tilapia DO >4 (Table 7.1, p. 109); for hypoxia "reduce feed" (p. 187). No 3 mg/L stop. | Supports the direction. Status stays corroborated. |
| OPG_0004 salt against nitrite | Table 8.4: "add 1 g of salt for every litre", then change all the water over 2 weeks (p. 138); Appendix 3: "low Cl:NO2 ratio", "add chloride" (p. 187). | Third basis, so it stays conflicting. 1 g NaCl per litre is about 600 mg/L chloride (our arithmetic). Salt also adds sodium (OPG_0002). |
| OPG_0006 bolting-resistant lettuce | "use bolt-resistant (summer) varieties" when air and water warm (p. 172). | Single source to corroborated for the practice. The cultivar list stays one source, so confidence stays low. |
| OPG_0009 basil not below about 12 °C | Basil 18-30 °C, optimal 20-25 °C; water above 21 °C day and night reduces disease (pp. 169-170). | Consistent. No cold-damage limit in FAO. |

## New candidate truths (4)

| Truth | Content | Corroboration |
|---|---|---|
| FEED_0022 | Tilapia ration by stage in a 1 000 L tank: juveniles (50 g) about 3 % a day; 80-100 g fish about 2.5 %; 500 g fish 1 % (our arithmetic on FAO's worked example); 50 to 500 g in 6-8 months at 25 °C (p. 133). | Context split with SRAC 282: FAO is at or below the SRAC bands. |
| FEED_0023 | Tilapia do not feed or grow below 17 °C and die below 12 °C; ideal 27-30 °C; Table 7.1 row; stop or cut feed in cold or hot water (pp. 109-110, 134, 139). | Corroborated (SRAC 283, FAO tilapia fact sheet). The model already stops feeding at 17 °C. |
| FEED_0024 | Weigh 5 fish at a time in a 10 L bucket; measure 10-20 % of the fish; weigh in darkness; FCR = total feed / total growth; weigh monthly (pp. 107-108, 136). | Context split with FFP_0001 (1-2 % sample on large farms). |
| FEED_0025 | Feed rate ratio 40-50 g/m²/day for leafy greens, 50-80 for fruiting crops, with 32 % protein feed (pp. 17-18, 123). | Context split with the UVI raft band 60-100 (species catalog). With the same feed, the FAO band needs 1.2-2.5 times the grow area (our arithmetic). |

Already in canon and agreeing with FAO: tilapia FCR 1.4-1.8 (FISH_0001, p. 107), 17 °C feeding stop (model basis), stocking limit 20 kg per 1 000 L (FST_0004, pp. 109, 125).

## Model effect

No model change. The tilapia plan uses the SRAC 282 size-table midpoint capped at appetite. At 50 g the midpoint is 4 % against FAO's 3 %; above 150 g it is 2.25 % against FAO's 1-2 %. FAO's rations are a cautious small-unit case. Batch 048 C1 asks whether to add them as a low case. No simulation was run in this thread.

## Gaps

- FAO gives no 3 mg/L feeding stop and no amount for "reduce feed".
- The canon still uses six source ids for this book (`fao_tp589_somerville_2014`, `fao_small_scale_aquaponics_2014`, `fao_2014_somerville_small_scale_aquaponics`, `fao_589_somerville_2014`, `fao_tp_589`, and the retired `fao_tp589_somerville_2014_farmhub`). This check moved only the truths it read. Merging the rest is a separate task.
- Other truths that cite this book through a mirror (FST_0004, FST_0005, FFP_0002, NITR_0013, NUR_0006, OWQ_0030, OWQ_0033, OWQ_0043) were not part of this check.
