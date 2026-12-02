# Adopt AI by the Record: source and build

Source for the FTJ draft report published at https://claude.ai/artifact/BPioirQtFoipmHVjsumcU1.

**Source of record.** This folder is the official source of the report. Make every change here (`template.html`, the data folders, the build scripts), rebuild, and publish the built file to the URL above. Do not edit the live page directly from another session: the next publish from this repo would overwrite it. Research notes behind the page are in `research/`.

```
python scripts/build.py --check reference/live_1795982630-860d_inner.html
```

writes `build/adopt_ai_by_the_record.html` (git-ignored) and compares it with a saved copy of the live page.

## Layout

| Path | What it is |
|---|---|
| `template.html` | The page, with `{{DATA_D}}`, `{{DATA_P}}` and `{{su.*}}` / `{{nav.*}}` placeholders for figures computed by the build |
| `scripts/build.py` | Fills the template |
| `scripts/lab.py` | Section 5 data (`D.lab`) from `data/lab/` |
| `scripts/patents.py` | Section 6 data (`P`) from `data/patents/`, copies of the INPI pipeline outputs in `../../data/inpi_ai_patents/` (refresh with `scripts/sync_patents.sh`) |
| `scripts/procurement.py` | Section 7 "double by 2027" block: the Navigator × DECP join (`join`) and the page figures (`page_numbers`) |
| `sql/navigator_startups.sql` | Navigator export for the join, and the counts in `data/navigator/navigator_counts.json` |
| `scripts/hal_dl.py`, `hal_co.py`, `anr.py` | Section 5 pipeline from the handoff, paths adapted; raw downloads go to `work/` (git-ignored) |
| `data/page_static.json` | Data for sections 1–4 and 8 (`D.prog`, `D.adopt`, `D.decp`, `D.he`, `D.pres`), frozen from the live page: those analyses were built outside this repo |
| `data/lab/` | HAL and ANR summaries from the handoff |
| `data/procurement/` | Join outputs, rebuilt on 29 November 2026 from the DECP file of 29 November 2026 and the Navigator export. The handoff's outputs (DECP of 28 November) are kept in `handoff_decp_2026-11-28/` for comparison |
| `data/navigator/navigator_startups.csv` | Navigator export used by the join (6,451 SIRENs; 4,408 venture-backed; 760 AI-tagged), 29 November 2026 |
| `data/navigator/navigator_counts.json` | Start-up counts from Navigator |
| `reference/` | The live page (version 1795982630-860d) without its outer wrapper, for `--check` |
| `HANDOFF.md` | The handoff note that described the changes made outside the repo |

## Rebuilding the start-up procurement join

1. Download `decp.parquet` from data.gouv.fr dataset 608c055b35eb4e6ee20eb325 into `work/`.
2. Run `sql/navigator_startups.sql` against Navigator and save the result as `data/navigator/navigator_startups.csv`; update `data/navigator/navigator_counts.json` with the two count queries at the end of the file.
3. `python scripts/procurement.py join --decp work/decp.parquet`
4. `python scripts/build.py --check reference/live_1795982630-860d_inner.html` and review the differences.

The join's DECP column names (`COL` in `procurement.py`) were checked against the file of 29 November 2026 (66 columns, 3,407,529 rows); `join` prints the schema and stops if any is missing. The method reproduces the handoff's yearly file exactly when checked against its per-contract file, except buyer counts, which need buyer ids (not in that file).

## Known differences with the live page (version 1795982630-860d)

- Start-up procurement figures rebuilt: venture-backed contracts in 2025 are 1,410 (live: 1,408), growth since 2022 36% (live: 37%), winners 257 and 276 (live: 254 and 274), venture-backed holders 698 (live: 690). The rest of the block is unchanged. The differences come from a day-newer DECP file and from Navigator funding records added since the handoff.
- Datakalab: "was folded into its parent company in 2025" (live: "Not all survive: … was struck off in 2025"), and the checklist item now cites the BODACC notices.

- The live page is wrapped in an extra document skeleton (first and last lines). The build does not add it.
- With current Navigator counts, "About 3,850 Navigator start-ups have no company number" becomes "About 3,900" (3,908 on 29 November 2026).
- The "double by 2027" caveat card now says the DECP records leave out most small purchases (publication required from €40,000), gives the share of venture-backed start-up contracts under €100,000 (`su.lt100k`, computed by `procurement.py`), and contrasts it with the business mediator's 91%. The checklist asks for both to be checked against the originals.
- Section 3 now includes four more texts read on 2 December 2026 (Groupe Bouvard, Albéa Tubes France, GSK Rueil-Malmaison, Inetum; summaries in `research/acco_ia_four_texts.md`): seventeen texts read, and the key fact reads "At least 16 are about AI" (live: "About 15").

## Checks removed from the page (2 December 2026), still open
At the editor's request the page's method section now gives the methodology only. These checks were listed there and remain open:
- Section 4: whether each bank's appearances are equity stakes or loans (only the examples shown are confirmed).
- Section 7: the five company links the register check could not settle (Brainbox, OWN/Sekoia, Web Rivage, Lateam AI, Simone et Nelson), and older companies still counted as start-ups.
- Section 5: HAL company-name patterns for groups not named on the page.
- Section 7: the claim that named AI vendors hold no public contracts rests on name matching.
- Section 6: start-up descriptions are written from patent titles; Datakalab's sole shareholder is not identified; co-applicant nationality is inferred from names; counting Schlumberger's and InterDigital's French arms as French filers is an editorial choice.
- Section 4 (Mistral card, editor's text): Navigator marks Index Ventures, not ASML, as lead of the Series C and records €1.82bn (likely a USD conversion); public reporting has ASML leading a €1.7bn round. Navigator lists Samsung Electronics as one of three Series D co-leads, and Rodolphe Saadé (not CMA CGM) in the seed round, so the card says "co-led" and names Saadé.
