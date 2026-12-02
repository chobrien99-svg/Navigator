# AI patent applications with French applicants, 2016–2025 (INPI API)

Dataset for the FTJ report section "Adopt AI by the Record". Built from the INPI patents API (`api-gateway.inpi.fr`, collections FR, EP, WO). Read-only.

- **Run date:** 29 November 2026 (data as published by INPI's weekly update before that date)
- **API calls:** 90 in the extraction run, plus about 105 in testing (Step 0). The quota is 100 requests per window, about an hour (see `notes/inpi_api_findings.md`).
- **Findings:** `findings.md`

## Definitions

Classification codes are the definition. Keywords are used only to check the gap.

| Set | Codes | Covers |
|---|---|---|
| Plain G06N | G06N (any group) | As in the 2010–2021 baseline, including quantum computing |
| Core | G06N excluding G06N 10/ | Machine learning, neural networks (G06N 3), knowledge-based models (G06N 5), probabilistic/fuzzy models (G06N 7), machine learning (G06N 20) |
| Wide | Core + G06V + G10L 15/ + G06F 40/ + G16H 50/ | Adds image and video recognition, speech recognition, natural-language processing, and medical diagnosis, simulation or data mining **Not used for published figures:** most applications with only these codes are not AI (see `findings.md`, section 5). |

**Code definitions checked against IPC 2024/2025:**
- G06N 10 has been quantum computing since IPC 2022.01, so it is excluded from core.
- G06V (image and video recognition) was created in 2022.
- G06F 40 (handling natural-language data) was created in 2020.

INPI returns *current* codes for old applications too. That is why G06V and G06F 40 appear on filings from 2016–2019. An application counts once per set, however many of the set's codes it carries.

**Extraction:**
- One query per collection: `[IPCR=(G06N OU G06V OU G10L15 OU G06F40 OU G16H50)] ET [DEPD=20160101:20251231]`, paged 1,000 at a time. EP and WO add `ET [DEPA=FR]`.
- Set membership is then computed locally from each record's own IPC codes.
- Records with only G06N 10 codes (quantum only) are in the download but outside both AI sets: 98 FR, 226 EP and 119 WO.

## Files

| File | Contents |
|---|---|
| `applications.csv` | One row per application (7,343): collection, application/publication numbers, filing/publication dates, title, all IPC codes, flags for plain G06N, core and wide, `has_french_applicant`, number of applicants, incomplete-year flag |
| `applicants.csv` | One row per application × applicant (10,618): raw name, parent group, French (1/0) and the basis for that decision |
| `by_year.csv` | Applications per filing year 2016–2025 with a French applicant: plain G06N, core and wide, for FR, EP and WO separately. Also all FR applications published, and AI shares of FR filings. Publication-status flag on 2024 and 2025 |
| `top_applicants.csv` | Top 30 parent groups (French applicants), core and wide, 2016–2025 and 2022–2025, for FR only and for FR+EP+WO filings |
| `palmares_check_2023_2024.csv` | INPI 2023 and 2024 ranking counts (applications filed) against published applications in this dataset, by organisation |
| `palmares_2025_top50.csv` | INPI 2025 top 50, transcribed from the 3 March 2026 press release |
| `palmares_2025_ai.csv` | The 50: published FR applications 2023/2024/2025, AI applications (core, wide) 2023–2025, AI share |
| `parent_groups.csv` | Every raw name merged into a parent group, with the basis for the merge (343 names) |
| `navigator_matches.csv` | Applicants found in Navigator (`organizations` + `legal_entities`), with SIREN and AI filing counts |
| `smaller_companies.csv` | 383 companies with at least 2 wide-set filings (column `core_filings` gives core counts: 141 have at least 2, of which 61 are in Navigator), excluding the big groups and public research, flagged by Navigator presence |
| `notes/inpi_api_findings.md` | What Step 0 established about the API |
| `scripts/` | `extract.py` (API, needs `INPI_USERNAME`/`INPI_PASSWORD`), `parse.py`, `analyze.py`, `companies.py`, `groups.py` (merge rules) |
| `raw/` | Raw API pages as returned. `raw/FR/all_2023-2025` (32 MB, every FR application, used for the top-50 denominators) is git-ignored and can be re-downloaded in about 32 calls |

## How French applicants are identified

The search results do not include SIREN, and fetching it per record would cost one call per application. Instead:

1. **Application level:** `[DEPA=FR]` (applicant country) marks applications with at least one French applicant. In FR, 2,556 of 2,764 AI applications have one. EP and WO were downloaded with this filter.
2. **Applicant level:**
   - A sole applicant on such an application is French.
   - For co-filings, an applicant is treated as foreign when its name ends in a foreign legal form (INC, LLC, LTD, GMBH, BV, CORP...) or it belongs to a known foreign group. Otherwise it is presumed French.
   - The basis is stated on every row of `applicants.csv`.
3. **SIRENs** come only from the Navigator match (`navigator_matches.csv`). `parent_groups.csv` has a SIREN column, but it is empty because the API does not return SIREN.

## Checks

| Check | Result |
|---|---|
| Plain G06N 2016–2021: same order of magnitude and trend as the baseline | **Pass, with a gap.** FR applications with a French applicant: 16, 36, 113, 144, 183, 204. Baseline families: 81 (2016), 434 (2020), 429 (2021). FR alone is 20–45% of the family count, because many French AI inventions go straight to EP or WO. FR+EP+WO filings in 2020: 399 (filings, not inventions). Both rise steeply from 2017 to 2020. The baseline flattens in 2021 while FR still rises (183 to 204). |
| Top 10 for 2016–2021 overlaps with the baseline | **Pass.** G06N, all collections: CEA 215, Thales 142, Schlumberger 127, CNRS 123, Stellantis 83, Atos/Bull 66, Orange 65, Safran 47, Idemia 36, GrAI Matter Labs 36. Nine of these ten are in the baseline's top 12. Dassault, Amadeus and L'Oréal rank lower here. |
| Total FR applications per year vs INPI's published totals | **Pass, with a known gap.** Published: 13,362 (2023), 13,137 (2024), 5,175 (2025). INPI totals: 15,458 (2024) and 16,807 (2025). About 85% of applications filed in 2023 and 2024 are published; the rest are withdrawn before publication or kept secret. 2025 is 31% published so far. |
| Ranked organisations vs INPI's ranking counts | **Pass.** Against INPI's 2023 and 2024 rankings (filing-date basis, both years past publication), the matchable organisations reach 90% (2023) and 91% (2024) of INPI's counts. Big AI filers match closely: Stellantis 96%/96%, CEA 91%/99%, Orange 100%/94%, Thales 79%/100%, Renault 96%/97%. Low coverage for Schaeffler, Ceva, TotalEnergies, LVMH and Arkema. See `palmares_check_2023_2024.csv` and the methodology section of `findings.md`. |
| 20 random wide-set applications read by title and abstract | 1 was quantum-only (outside both sets). **3 of the other 19 are not AI:** a rule-based patent-text tool, a regex string parser (both G06F 40 only) and a classical 3D descriptor method (G06V only). All 3 come from the wide-only codes. |
| 50 random applications with only the wider codes, read by two readers | 8 AI, 11 cannot tell from the summary, 31 not AI. The wider codes were dropped from all published figures. See `wide_only_sample_50.csv` and `findings.md` section 5. |
| No slice hit the pagination ceiling | **Pass.** There is no ceiling. Every query was paged to the end and the row count matches the reported total for all 7 slices. |
| Every merge has a stated basis | **Pass.** 343 merged names, each with a `basis`. |
| Keyword gap (FR, filed 2022) | 132 applications match the keyword query; **38 (29%) carry no wide-set code**. The elided form ("d'intelligence artificielle") returns the same 132. Accents had to be stripped (the engine returns 0 for accented terms). |

## Known gaps and caveats

- These are **published applications, not granted patents**.
- **2024 is mostly published; 2025 is partial** (about 31% of 2025 FR filings published) because of the 18-month publication delay.
- **Classification codes are assigned by examiners.** They miss some AI inventions filed under application-specific codes; see the 29% keyword gap.
- **Counts by applicant double-count co-filings.** Applicant totals add up to more than the number of applications.
- **FR, EP and WO are not merged.** The same invention can appear in all three. The API has no patent-family data; that would need the EPO's OPS service.
- **French/foreign for co-applicants is decided from names**, not registry data.
- **Navigator matching is by exact normalised name.** Companies whose Navigator name differs (e.g. "DentalMonitoring") were found only where checked by hand. Small applicants marked "no" may still be in Navigator under another spelling.
- **Grouping follows the applicant name at filing.** For example, Morpho and Safran Identity & Security filings stay with Safran, not Idemia.

## Rerun of 2 December 2026
- **Paging fault.** The paged API download of all FR applications for 2023–2025 (`raw/FR/all_{year}`) returned the right number of rows but repeated about 15% of records and dropped as many (2023: 13,362 rows, 11,135 unique). The AI sets were complete for FR (`wide_2016_2025`) but short by 31 records for EP and 7 for FR with a French applicant. `scripts/extract_sliced.py` re-downloaded these sets in date slices that each fit on one page (`raw/FR/all_sliced`, `raw/FR/wide_depaFR_sliced`, `raw/EP/wide_depaFR_sliced`); all now match INPI's counts with no duplicates. `parse.py`, `analyze.py` and `palmares_check.py` read the sliced sets.
- **Subsidiaries** added to `groups.py`: Coatex and Bostik (Arkema), Saft and Hutchinson (TotalEnergies), Vitesco (Schaeffler), more LVMH maisons.
- **Group AI counts** in `palmares_2025_ai.csv` now include all of a group's entities, French or foreign, on the same basis as its total and INPI's ranking. The French-applicant-only count had missed STMicroelectronics (17), Continental (6), Schaeffler/Vitesco (6) and Bosch (2). Groups with no core AI application 2023–2025: 16 of 50 (was 20). Top-50 AI share 2.9% against 2.2% for all INPI filings on the same basis.
- **Ranking check** (`palmares_check_2023_2024.csv`): coverage 95% (2023) and 93% (2024), was 90% and 91% with the faulty download.
- Unchanged: 2024 AI share 2.66% (309 of 11,616), the 2016–2025 trend within ±3 per year, and the top filers.
