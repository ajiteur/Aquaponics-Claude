# Zotero

Zotero holds a reading and citing copy of every source the repo cites. The repo stays the
source of truth. Set up on 2026-12-08, because tool trigger T1 was met (573 sources, see
[[Project/Tool Triggers|Tool Triggers]]).

## What is set up on Ajit's PC

- Zotero desktop with sync to a free zotero.org account. PDFs are linked, not copied, so
  they do not use Zotero storage.
- Collection `Aquaponics-Claude`: 573 items, imported from `zotero/Aquaponics-Claude.bib`.
- Better BibTeX plugin. Each item's Citation Key is the repo `source_id`, for example
  `aces_anr2903_greenhouse_lettuce`.
- Zotero Connector in the browser.
- Obsidian plugin Zotero Integration (mgmeyers), citation format `Cite` (Pandoc). Ctrl+P >
  "Zotero Integration: Cite" puts `[@source_id]` in a note.

## How to make the import file

Run from `aquaponics-project/`:

1. `python scripts/export_sources_to_zotero.py` writes all sources to
   `zotero/Aquaponics-Claude.bib`. The `zotero/` folder is not tracked by git.
2. `python scripts/export_sources_to_zotero.py --out zotero/new.bib --new-since zotero/Aquaponics-Claude.bib`
   writes only the sources that are not in the last import.

Warning: install Better BibTeX before you import. The plain Zotero import does not keep
the keys, and Better BibTeX then makes new keys.

## How new sources flow

1. A thread adds a source to the repo, with tier, confidence and corroboration.
2. Every Monday at 06:00 UTC, the GitHub job "Zotero sync"
   (`.github/workflows/zotero-sync.yml`) runs `scripts/sync_sources_to_zotero.py`. It adds
   the new sources to the `Aquaponics-Claude` collection through the Zotero web API. It
   only adds items. It never edits or deletes one. Ajit chose automation (2026-12-08).
3. The job needs two GitHub repository secrets: `ZOTERO_USER_ID` and `ZOTERO_API_KEY`.
4. To run it now: GitHub > Actions > Zotero sync > Run workflow.
5. Ajit saves a source he finds himself with the Connector into the collection `To add`.
   A thread checks it and adds it to the repo. Zotero never adds a source to canon.

Without the secrets, use the manual file: `--new-since` (above), then File > Import.

## Known gaps

- 172 of 573 sources have no citation text in the repo. Zotero shows the `source_id` as
  the title and the tag `repo_no_citation`.
- One `source_id` has spaces and commas:
  `research_pack_first_slice_basil_wholesale_economics (UC Davis, Rutgers)`. Zotero has
  the key `research_pack_first_slice_basil_wholesale_economics_UC_Davis_Rutgers` and the
  tag `repo_bad_source_id`. The repo id is not changed.
- The first import made some author names lower case. The export now protects the case.
  A re-import fixes the display text; the keys are already correct.

## Related Notes

- [[Project/Tool Triggers|Tool Triggers]]
- [[Sources/Source Register|Source Register]]
- [[Project/Project|Project]]
