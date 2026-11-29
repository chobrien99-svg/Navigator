# Findings: AI patent applications with French applicants, 2016–2025

Source: INPI patents API, extracted 29 November 2026. Definitions, method and checks are in `README.md`.

**Caveats for every figure:**
- These are published applications, not granted patents.
- 2024 is mostly published; 2025 is partial (about 31% of 2025 FR filings published so far).
- Classification codes miss some AI inventions: 29% of keyword hits in 2022 had no wide-set code.
- Applicant counts double-count co-filed applications.
- FR, EP and WO filings are reported separately and not added together, because one invention can be filed in all three.

> **Update, 29 November 2026: use core figures only.** A check of 50 applications carrying only the wide-set codes (G06V, G10L 15, G06F 40, G16H 50), read in full, found, after a second reader reviewed the 14 unclear cases, 8 clearly about AI, 11 unclear and 31 not about AI (`wide_only_sample_50.csv`). Even counting every unclear case as AI, under 40% are. Wide-set figures below overstate AI patenting and should not be published. Core figures were reliable in the first sample (15 of 15).
> - On the core definition, 141 smaller companies have at least two filings, against 383 on the wide one.
> - The core leaders are GrAI Matter Labs (45 filings), Mipsology (32) and Pasqal (26, 24 since 2022).
> - MyScript has 3 core filings (65 wide), and ID4US, Isorg and Volta Medical have none.
> - The report section now uses core figures only.

## 1. How many AI patent applications with a French applicant were filed each year?

In the French national collection (FR), AI filings with a French applicant rose nineteen-fold from 2016 to 2024 on the core definition (16 to 309; sixfold on the wide definition, 73 to 435), while total French filings stayed flat at about 11,400 to 13,400 a year (`by_year.csv`, columns `FR_core`, `FR_all_with_french_applicant`).

- **FR, core set** (machine learning and related, quantum excluded): 16 (2016), 34, 107, 142, 175, 193 (2021), 178, 198 (2023), 309 (2024, mostly published), 132 (2025, partial). Source: `by_year.csv`, `FR_core`.
- **FR, wide set** (core plus image, speech, language and medical-diagnosis codes): 73 (2016), 69, 158, 233, 239, 292, 374, 381 (2023), 435 (2024), 202 (2025, partial). Source: `by_year.csv`, `FR_wide`.
- **Share of all French-applicant FR filings:**
  - Core: 0.12% in 2016, 1.68% in 2023, 2.66% in 2024.
  - Wide: 0.54% in 2016, 3.23% in 2023, 3.74% in 2024.
  - Source: `by_year.csv`, `FR_core_share_pct`, `FR_wide_share_pct`.
- **EP and WO filings with a French applicant are as large again** (`by_year.csv`, `EP_wide`, `WO_wide`):
  - EP: 93 (2016), 271 (2020), 350 (2023), 390 (2024).
  - WO: 43 (2016), 164 (2020), 294 (2023), 299 (2024).
- **The FR national route alone understates French AI patenting.** In 2020 there were 183 FR applications in plain G06N, against 434 patent families in the ministry baseline (`by_year.csv`, `FR_g06n`).
- **Totals 2016–2025, FR with a French applicant:** 1,484 core and 2,456 wide.

## 2. Who are the top 30 French applicants of AI patents?

**FR collection, core set, 2016–2025** (`top_applicants.csv`, scope FR, period 2016-2025, set core):

1. Stellantis 223
2. CEA 165
3. Orange 157
4. Thales 137
5. CNRS 86
6. Safran 75
7. Idemia 46
8. Renault Group 45
9. L'Oréal 37
10. STMicroelectronics 24

Then Valeo 21, Atos/Eviden/Bull 18, b<>com 18, Université Paris-Saclay 15 and EDF 15.

**Since 2022** (same file, period 2022-2025):

1. Stellantis 150
2. Orange 114
3. CEA 74
4. Thales 70
5. CNRS 47
6. Safran 43
7. Renault 32
8. L'Oréal 28
9. Idemia 19
10. Valeo 16

Orange moves from third to second; carmakers and telecoms lead the national route.

**Counting EP and WO filings too, the leader changes** (`top_applicants.csv`, scope FR+EP+WO filings):
- **2016–2025 core:**
  1. Schlumberger/SLB 454
  2. CEA 336
  3. Thales 304
  4. Orange 250
  5. Stellantis 246
  6. CNRS 217
  7. InterDigital 182
  8. Safran 109
- **2022–2025 core:**
  1. SLB 327
  2. Orange 185
  3. Thales 164
  4. Stellantis 163
  5. InterDigital 148
  6. CEA 142
- **About the two newcomers:**
  - Schlumberger's French arm (Services Pétroliers Schlumberger) files almost entirely at EP/WO, with foreign group entities as co-applicants.
  - InterDigital's French subsidiaries (ex-Technicolor research in Rennes) belong to a US-owned group.

Whether to count foreign-owned French entities is an editorial choice; they are flagged in `parent_groups.csv`.

## 3. How much AI do INPI's 50 largest filers patent?

AI is a small share of filing for most of the top 50. Taken together, the 50 published 19,426 FR applications filed in 2023–2025, of which 537 (2.8%) are core AI and 813 (4.2%) wide AI. Across all French-applicant FR filings, the shares are 2.3% and 3.7%. Source: `palmares_2025_ai.csv`; summed totals double-count a few co-filings among the 50.

**Highest AI shares, 2023–2025** (core share / wide share, AI filings / total):

| Organisation | Core share | Wide share | AI filings / total |
|---|---|---|---|
| Orange | 19.0% | 23.0% | 95 core / 499 |
| Idemia | 11.9% | 36.7% | 40 wide / 109 |
| SNCF | 9.1% | 24.7% | 19 wide / 77 |
| Thales | 10.4% | 13.1% | 55 core / 528 |
| Université Paris-Saclay | 11.1% | 12.7% | |
| Ingenico | 0% | 14.9% | wide only |
| EDF | 6.5% | 7.4% | |

**The two largest filers, by contrast:**
- Stellantis has the largest AI count (122 core, 205 wide), but that is only 3.8% / 6.3% of its 3,234 applications.
- Safran's share is 1.3% / 1.7% (35 core out of 2,690).

**CEA and CNRS are about 4%** (51 and 32 core).

**20 of the 50 have no core-AI filings in 2023–2025:** STMicroelectronics, SEB, Arkema, Schaeffler, GTT, Soitec, ACC, Bosch, Continental, SKF, Somfy, LVMH, Sidel, Fives, Verkor, Aptar, ARaymond, Ceva, Roborock and Ingenico.

Total counts were checked against INPI where possible: Renault had 568 published applications for 2024, against INPI's 587.

## 4. Which start-ups and smaller companies appear, and are they in Navigator?

383 companies outside the big groups and public research have at least two wide-set AI filings (FR+EP+WO). Of these, 141 are in Navigator. Source: `smaller_companies.csv`, column `in_navigator`; an AI filing count of at least 2 is required.

**Most active** (filings, all collections): MyScript 65 (27 since 2022), GrAI Matter Labs 48, Dental Monitoring 34, Mipsology 32, Pasqal 26 (24 since 2022), Isorg 25, ID4US 22, Diabeloop 19, Another Brain 18, Prophesee 15, Volta Medical (filing as Substrate HD) 15 and Quantum Surgical 12.

**Most active since 2022:** MyScript 27, Pasqal 24, ID4US 22, Volta Medical 11, Unissey 10, Eclypia 10, then Isorg, GrAI Matter Labs and Diabeloop with 9 each.

**Navigator matches:** `navigator_matches.csv` lists the applicants found in Navigator, with SIREN and AI filing counts.

**Navigator update, 29 November 2026** (`supabase/migrations/phase44`):
- **Added:** MyScript, ID4US, Unissey, KerQuest and Zhor Tech, each with a SIREN checked against the registry.
- **Linked to its legal entity:** the existing Oso record (OSO-AI) now carries ORIKIO, SIREN 844900639.
- **Already in Navigator under a brand name:** Volta Medical (Substrate HD) and MyndBlue (Digital for Mental Health).
- **Not added:**
  - Datakalab (struck off 2025)
  - Sispia (ceased 2022)
  - Eclypia (in liquidation since January 2026)
  - Avantix, Egg-Chick and Cynove (established companies, not start-ups)
  - Lysia and Moduleus (no clear registry match)

**Navigator cleanup, 29 November 2026** (`supabase/migrations/phase45`):
- **Duplicates merged:** Another Brain into Anotherbrain, and Dental Monitoring into DentalMonitoring.
- **SIRENs added:** Aptimiz, BrightHeart and Emobot.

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
