# Findings: AI patent applications with French applicants, 2016–2025

Source: INPI patents API, extracted 29 November 2026. Definitions, method and checks are in `README.md`. **Final version: all AI figures use the core definition only** (see section 5).

**Caveats for every figure:**
- These are published applications, not granted patents.
- 2024 is mostly published; 2025 is partial (about 31% of 2025 FR filings published so far).
- Classification codes miss some AI. In 2022, 29% of keyword hits carried no AI code even on the wider set of codes. Against the core codes alone the gap is larger, but it was not measured.
- Applicant counts double-count co-filed applications.
- FR, EP and WO filings are reported separately and not added together, because one invention can be filed in all three.

**Definition.** Core = patent code G06N (machine learning, neural networks, knowledge-based and probabilistic models), excluding G06N 10 (quantum computing). The wider set of codes (G06V image recognition, G10L 15 speech recognition, G06F 40 language processing, G16H 50 medical diagnosis) is not used for any published figure: most applications carrying only those codes are not about AI (section 5). Columns marked `wide` in the CSV files are kept for reference only.

## 1. How many AI patent applications with a French applicant were filed each year?

In the French national collection (FR), AI applications with a French applicant rose nineteen-fold from 2016 to 2024, from 16 to 309. Total French filing stayed flat at about 11,400 to 13,400 a year (`by_year.csv`, columns `FR_core`, `FR_all_with_french_applicant`).

- **FR, by filing year:** 16 (2016), 34, 107, 142, 175, 193 (2021), 178, 198 (2023), 309 (2024, mostly published), 132 (2025, partial). Source: `by_year.csv`, `FR_core`.
- **Growth pattern:** a fourfold rise from 2017 to 2019 (34 to 142), slower growth to 198 in 2023, then +56% in 2024.
- **Share of all French-applicant FR filing:** 0.12% in 2016, 1.54% in 2020, 1.68% in 2023, 2.66% in 2024 (`FR_core_share_pct`).
- **Total 2016–2025:** 1,484 FR applications.
- **European and international filings with a French applicant** (`EP_core`, `WO_core`):

| Year | EP | WO |
|---|---|---|
| 2016 | 25 | 17 |
| 2020 | 127 | 82 |
| 2023 | 188 | 157 |
| 2024 | 207 | 141 |

  These are comparable in size to the FR figures and cannot be added to them.
- **The FR national route alone understates French AI patenting.** In 2020 there were 183 FR applications in plain G06N, against 434 patent families in the ministry baseline (`FR_g06n`).

## 2. Who are the top French applicants of AI patents?

**FR collection, 2016–2025** (`top_applicants.csv`, scope FR, set core):

| Rank | Organisation | Applications |
|---|---|---|
| 1 | Stellantis | 223 |
| 2 | CEA | 165 |
| 3 | Orange | 157 |
| 4 | Thales | 137 |
| 5 | CNRS | 86 |
| 6 | Safran | 75 |
| 7 | Idemia | 46 |
| 8 | Renault Group | 45 |
| 9 | L'Oréal | 37 |
| 10 | STMicroelectronics | 24 |

Then Valeo 21, Atos/Eviden/Bull 18, b<>com 18, Université Paris-Saclay 15 and EDF 15.

**FR collection, 2022–2025:**

| Rank | Organisation | Applications |
|---|---|---|
| 1 | Stellantis | 150 |
| 2 | Orange | 114 |
| 3 | CEA | 74 |
| 4 | Thales | 70 |
| 5 | CNRS | 47 |
| 6 | Safran | 43 |
| 7 | Renault Group | 32 |
| 8 | L'Oréal | 28 |
| 9 | Idemia | 19 |
| 10 | Valeo | 16 |

**Counting EP and WO filings too, the order changes** (scope FR+EP+WO filings):

| Rank | 2016–2025 | | 2022–2025 | |
|---|---|---|---|---|
| 1 | Schlumberger (SLB) | 454 | Schlumberger (SLB) | 327 |
| 2 | CEA | 336 | Orange | 185 |
| 3 | Thales | 304 | Thales | 164 |
| 4 | Orange | 250 | Stellantis | 163 |
| 5 | Stellantis | 246 | InterDigital | 148 |
| 6 | CNRS | 217 | CEA | 142 |
| 7 | InterDigital | 182 | CNRS | 117 |
| 8 | Safran | 109 | Safran | 62 |

About the two foreign-owned groups:
- Schlumberger's French arm (Services Pétroliers Schlumberger) files almost entirely at EP and WO, with foreign group entities as co-applicants.
- InterDigital's French subsidiaries are the former Technicolor research teams in Rennes; the group is US-owned.

Whether to count foreign-owned French entities is an editorial choice. They are flagged in `parent_groups.csv`.

## 3. How much AI do INPI's 50 largest filers patent?

AI is a small share of filing for most of the top 50. Together the 50 published 19,426 FR applications filed in 2023–2025, of which 537 (2.8%) are AI. Across all French-applicant FR filing the share is 2.3%. Source: `palmares_2025_ai.csv`. Summed totals double-count a few co-filings among the 50.

**Highest AI shares, 2023–2025:**

| Organisation | AI applications | All applications | AI share |
|---|---|---|---|
| Orange | 95 | 499 | 19.0% |
| Idemia | 13 | 109 | 11.9% |
| Université Paris-Saclay | 7 | 63 | 11.1% |
| Thales | 55 | 528 | 10.4% |
| SNCF | 7 | 77 | 9.1% |
| EDF | 7 | 108 | 6.5% |
| Inserm | 4 | 87 | 4.6% |
| CNRS | 32 | 795 | 4.0% |
| CEA | 51 | 1,298 | 3.9% |
| Stellantis | 122 | 3,234 | 3.8% |

- **The largest filers patent little AI.** Stellantis has the largest AI count but it is 3.8% of its applications. Safran's share is 1.3% (35 of 2,690), Renault's 1.9% and L'Oréal's 1.3%.
- **Small numbers.** Idemia, Paris-Saclay, SNCF and EDF have high shares on small counts (7 to 13 applications), so treat their percentages with care.
- **20 of the 50 have no AI applications in 2023–2025:** STMicroelectronics, SEB, Arkema, Schaeffler, GTT, Soitec, ACC, Bosch, Continental, SKF, Somfy, LVMH, Sidel, Fives, Verkor, Aptar, ARaymond, Ceva, Roborock and Ingenico.
- **Reliability.** Shares for TotalEnergies, LVMH, Schaeffler, Ceva and Arkema are less reliable because their published totals fall well short of INPI's counts (see the methodology section).

## 4. Which start-ups and smaller companies appear, and are they in Navigator?

141 companies outside the big groups and public research have at least two AI applications (FR, EP and WO combined, 2016–2025). 61 of them are in Navigator. Source: `smaller_companies.csv`, columns `core_filings` and `in_navigator`.

**Most active:**

| Company | AI filings 2016–2025 | Since 2022 | In Navigator |
|---|---|---|---|
| GrAI Matter Labs | 45 | 9 | yes |
| Mipsology | 32 | 0 | yes |
| Pasqal | 26 | 24 | yes |
| Anotherbrain | 9 | 0 | yes |
| Datakalab (folded into its parent company, 2025) | 9 | 5 | no |
| SoftAtHome | 8 | 6 | yes |
| Quantum Surgical | 7 | 3 | yes |
| OSO-AI | 7 | 6 | yes |
| Wandercraft | 7 | 3 | yes |
| Dental Monitoring | 6 | 0 | yes |
| Extrality | 6 | 1 | yes |
| Netri | 6 | 3 | yes |

Avantix (8) and Lysia (6) are excluded: Avantix is an established firm founded in 1979, and "Lysia" has no clear registry match.

**Companies that drop out on the core definition.** Several busy filers file almost entirely under the wider codes:

| Company | Core filings | Wider codes |
|---|---|---|
| MyScript | 3 | 65 |
| ID4US | 0 | 22 |
| Isorg | 0 | 25 |
| Volta Medical | 0 | 15 |

Their filings are mainly in handwriting or image recognition, sensors or medical devices. Some may involve AI, but the patent codes do not show it, so they are not counted.

**Navigator update, 29 November 2026** (`supabase/migrations/phase44`):
- **Added:** MyScript, ID4US, Unissey, KerQuest and Zhor Tech, each with a SIREN checked against the registry. They were chosen on the wider codes. They are real, active companies, but most have few or no core AI filings.
- **Linked to its legal entity:** the existing Oso record (OSO-AI) now carries ORIKIO, SIREN 844900639.
- **Already in Navigator under a brand name:** Volta Medical (Substrate HD) and MyndBlue (Digital for Mental Health).
- **Not added:**
  - Datakalab (dissolved without liquidation by its sole shareholder, November 2025; removed from the register January 2026)
  - Sispia (ceased 2022)
  - Eclypia (in liquidation since January 2026)
  - Avantix, Egg-Chick and Cynove (established companies, not start-ups)
  - Lysia and Moduleus (no clear registry match)

**Navigator cleanup, 29 November 2026** (`supabase/migrations/phase45`):
- **Duplicates merged:** Another Brain into Anotherbrain, and Dental Monitoring into DentalMonitoring.
- **SIRENs added:** Aptimiz, BrightHeart and Emobot.

## 5. What counts as AI: the two checks

**Sample 1, all AI codes, 20 applications.** One was quantum computing only and is outside both definitions. All 15 with a core code were about AI. 3 of the 4 with only the wider codes were not.

**Sample 2, wider codes only, 50 applications.** Drawn at random from 902 French applications filed 2016–2024 (`wide_only_sample_50.csv`). Each title and summary was read. A second, independent reader then reviewed the cases the first could not decide, without seeing the first reader's verdicts.

| Verdict | First reader | Final |
|---|---|---|
| Clearly AI | 7 | **8 (16%)** |
| Cannot tell from the summary | 14 | **11 (22%)** |
| Not AI | 29 | **31 (62%)** |

- The second reader moved one case to AI. Its summary states "méthode de classification par apprentissage machine", in a part of the text the first reader had not read; the first reading used summaries cut to 520 characters. The second reader moved two cases to not AI (explicit signal processing; fixed thresholds) and agreed on the other 11.
- **Conclusion:** even counting every undecided case as AI, fewer than 4 in 10 applications with only the wider codes are about AI. The wider codes were dropped from all figures.
- **Limit:** verdicts rest on summaries only. The INPI records contain no claims or full descriptions, so the 11 undecided cases could only be settled by reading the full patents.

## INPI's ranking methodology (confirmed from the 2023 and 2024 ranking reports)

Sources:
- INPI, *Palmarès 2023 des déposants et titulaires de brevets auprès de l'INPI* (April 2024), pages 2 and 8.
- INPI, *Palmarès 2024* (March 2025), same methodology annex; 15,458 applications received in 2024.

- **The method changed with the 2023 edition.** The ranking is now "établi par rapport au nombre de dépôts de demandes de brevet sur une année civile entière et non plus sur les publications des demandes accessibles au public 18 mois après le dépôt". Earlier editions ranked applications *published* in the year. INPI's stated reason is to show the volume of inventions protected during the year just ended. The report does not say the old method undercounted.
- **How INPI's website dates the change.** The site says: "jusqu'en 2023, les classements des déposants à l'INPI ont été établis par rapport au nombre de demandes de brevet publiées sur une année civile entière … Depuis 2024, l'INPI adopte une nouvelle méthodologie puisque le palmarès est établi par rapport au nombre de dépôts de demandes de brevet sur une année civile entière". The site dates rankings by the year they were *released*; this note dates them by the year of the *data*. It is the same change:
  - The last publication-based ranking covers 2022 data and was released in May 2023.
  - The first filing-based ranking covers 2023 data and was released in April 2024.
  - Rankings for data years 2023 onward are on the same basis as this dataset (filing date). Earlier ones are not.
- **What is counted:**
  - Applications filed at INPI by legal persons (companies, research bodies, universities) between 1 January and 31 December, including utility certificates and provisional applications.
  - National route only: "Les demandes européennes (EP) et les demandes internationales (PCT) … ne sont pas comptabilisées dans ce palmarès national."
  - Co-applicants are counted in full ("compte de présence").
  - INPI groups entities into corporate groups based on the applicants' own declarations. Where it has none, it only merges identical names. Entities marked * (e.g. Bosch, SKF, Halliburton) are not consolidated.
- **Which applicants count as French:** those with a decision-making centre in France (finance, marketing or R&D), which is close to this dataset's use of applicant country.
- **Total applications at INPI in 2023:** 15,566.
- **Later change, not verified:** the 2025 regional ranking reportedly adds applications published by the EPO. The 2025 national release still describes applications filed at INPI.

**Check against INPI's 2023 and 2024 counts** (`palmares_check_2023_2024.csv`). Both years are now past their publication date, so this is the check the brief asked for.
- **All applications:** this dataset has 13,362 published FR applications filed in 2023, which is 86% of INPI's 15,566. The rest were never published (withdrawn before publication, kept secret, or provisional applications not converted).
- **The 40 ranked organisations that can be matched:** 7,973 published applications against INPI's 8,842 (90%).
- **Big AI filers line up closely:**

| Organisation | Published / INPI 2023 | Coverage |
|---|---|---|
| Stellantis | 1,488 / 1,542 | 96% |
| Safran | 1,141 / 1,232 | 93% |
| CEA | 576 / 633 | 91% |
| CNRS | 334 / 365 | 92% |
| Orange | 206 / 206 | 100% |
| Renault | 510 / 534 | 96% |
| Thales | 208 / 262 | 79% |

- **2024 gives the same result.**
  - All applications: 13,137 published against INPI's 15,458 (85%).
  - The 44 matchable ranked organisations: 8,240 against 9,063 (91%).

| Organisation (2024) | Coverage |
|---|---|
| Thales | 100% |
| CEA | 99% |
| Renault | 97% (568 / 587) |
| Stellantis | 96% |
| Orange | 94% |
| Idemia | 94% |
| Safran | 86% |
| CNRS | 87% |

- **Groups far below INPI's count in either year:**

| Group | 2023 | 2024 |
|---|---|---|
| Schaeffler | – | 10% (9 published, 90 filed) |
| Ceva | – | 38% |
| TotalEnergies | 54% | 43% |
| LVMH | 49% | 44% |
| Arkema | – | 59% |
| EDF | 63% | 76% |
| Airbus | 65% | 82% |

  There are two likely causes:
  1. Subsidiaries that INPI groups but this dataset's name rules miss (LVMH's maisons, EDF subsidiaries).
  2. Groups that file in France to secure a priority date and then withdraw before publication. Withdrawn applications never appear in published data.

  The second cause is an inference and has not been checked. Either way, these groups' published totals understate their filing, and their AI shares are less reliable. None of them is a large AI filer.
- **Above 100%:** L'Oréal (105% in 2023, 120% in 2024), Ingenico (121%), ACC (132%) and SNCF (117%). This dataset's grouping or co-applicant counting is wider than INPI's for these.

**What this means for this dataset:**
1. **INPI's ranking counts are filings; this dataset has publications.** INPI's counts will always be higher, by about 10–15% for a fully published year.
2. **AI shares stay valid; mixed ratios would not.** Each organisation's AI share uses published AI applications over published totals, so both sides are on the same basis. Do not divide this dataset's AI counts by INPI's ranking figures (`inpi_count_2025_ranking`), which are on a different basis.
3. **Older rankings are not comparable.** Figures from editions before 2023 count by publication year and cannot be compared with filing-year figures without adjustment.
4. **The INPI ranking covers the national route only,** like this dataset's FR collection. French AI inventions filed directly at the EPO or under the PCT are invisible to it. This supports reporting EP and WO filings alongside FR.

## Checks that did not fully pass

- **2021 trend differs from the baseline:** the baseline (families, all offices) is flat from 2020 to 2021, while FR applications rise (183 to 204). Applications and families are not expected to match exactly, but the trends differ for that one year.
