# Findings: AI patent applications with French applicants, 2016–2025

Source: INPI patents API, extracted 29 November 2026. Definitions, method and checks are in `README.md`.

**Caveats for every figure:**
- These are published applications, not granted patents.
- 2024 is mostly published; 2025 is partial (about 31% of 2025 FR filings published so far).
- Classification codes miss some AI inventions: 29% of keyword hits in 2022 had no wide-set code.
- Applicant counts double-count co-filed applications.
- FR, EP and WO filings are reported separately and not added together, because one invention can be filed in all three.

## 1. How many AI patent applications with a French applicant were filed each year?

In the French national collection (FR), AI filings with a French applicant rose about tenfold from 2016 to 2024 on the core definition (16 to 309), while total French filings stayed flat at about 11,400 to 13,400 a year (`by_year.csv`, columns `FR_core`, `FR_all_with_french_applicant`).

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

## Note on INPI's ranking methodology (added 29 November 2026, not yet verified at source)

Web-search summaries of INPI's ranking pages and reports say the method changed. The INPI site and the sites hosting copies of its reports could not be opened from this environment, so this must be checked against INPI's own methodology notes before publication.

- **Up to the 2022 edition:** rankings counted applications *published* in the year, which were generally filed about 18 months earlier.
- **From the 2023 edition:** rankings count applications *filed* in the calendar year by legal persons. INPI says this gives a more accurate picture of the year's activity. Utility certificates and provisional applications are included, and co-applicants are counted in full.
- **Regional ranking 2025:** applications published by the EPO are reportedly added to those published by INPI, without double counting. It is not clear whether the national ranking does the same.

**What this means for this dataset:**
1. **INPI's ranking counts will always be higher than ours.** This dataset holds published applications only. INPI's own data includes applications that are never published (withdrawn, kept secret, or provisional applications not converted). This fits what was found: about 85% of 2023–2024 filings are published, and Renault has 568 published 2024 applications against INPI's 587.
2. **AI shares stay valid; mixed ratios would not.** AI shares in `palmares_2025_ai.csv` divide published AI applications by published total applications, so both sides are on the same basis. Do not divide this dataset's AI counts by INPI's ranking figures (`inpi_count_2025_ranking`), which are on a different basis.
3. **Older rankings are not comparable.** Ranking figures from before the 2023 edition count a different set of applications (by publication year) and cannot be compared with filing-year figures here, or with recent editions, without adjustment.
4. **The EPO addition backs this dataset's approach.** INPI adding EPO-published applications suggests it also sees the French national route as undercounting French patenting. That supports reporting EP and WO filings alongside FR and not using FR alone as the headline.

## Checks that did not fully pass

- **Not verified against INPI's ranking:** the 2024 ranking for Stellantis and Safran was not available, so their total counts are consistent with the 2025 ranking but not checked against INPI's own figures.
- **2021 trend differs from the baseline:** the baseline (families, all offices) is flat from 2020 to 2021, while FR applications rise (183 to 204). Applications and families are not expected to match exactly, but the trends differ for that one year.
