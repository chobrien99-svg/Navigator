> **Superseded.** The current text of this section is in the report page (copy: `report_page_snapshot.html`). After the 50-application check, the page uses core (machine-learning) figures only; the wide figures and the start-up table below are out of date.

# Adopt AI by the Record: who patents AI in France

*Draft report section, 29 November 2026. Every figure comes from `data/inpi_ai_patents/findings.md` and the CSV files in that folder. Caveats are in the box at the end.*

---

## AI patents have gone from a curiosity to a habit

In 2016, French organisations filed 16 patent applications at INPI that examiners classified as machine learning or neural networks. In 2024 they filed 309. That is a nineteen-fold rise in eight years, while total French patent filing stayed flat at between 11,400 and 13,400 applications a year.

AI's share of French filing at INPI went from 0.1% in 2016 to 2.7% in 2024. On a wider definition that adds image and speech recognition, language processing and medical-diagnosis software, it went from 0.5% to 3.7%: 435 applications in 2024.

| Filing year | Core AI (machine learning) | Wide AI | Share of French filings (core / wide) |
|---|---|---|---|
| 2016 | 16 | 73 | 0.1% / 0.5% |
| 2018 | 107 | 158 | 0.8% / 1.2% |
| 2020 | 175 | 239 | 1.5% / 2.1% |
| 2022 | 178 | 374 | 1.5% / 3.2% |
| 2023 | 198 | 381 | 1.7% / 3.2% |
| 2024 | 309 | 435 | 2.7% / 3.7% |

*French applications at INPI with at least one French applicant. Source: INPI patents API, `by_year.csv`.*

The steepest climb came between 2017 and 2019, when core AI filings quadrupled, from 34 to 142. Growth then slowed, to 198 in 2023, before a jump of 56% in 2024. Figures for 2025 are not yet usable: applications are published 18 months after filing, and only about a third of 2025 filings are public so far.

## The national register shows only part of the picture

These counts cover only patents filed at INPI, France's national office. Many French AI inventions go straight to the European Patent Office or to the international (PCT) route at WIPO, and never appear in INPI's French register.

The European and international filings are as large again. In 2024, French applicants filed 390 wide-definition AI applications at the European Patent Office and 299 international applications. The same invention can appear in all three registers, so the totals cannot simply be added. But they show that a count based on INPI alone understates French AI patenting. In 2020, for example, INPI recorded 183 French machine-learning applications, while ministry data for the same year counts 434 patent families across all offices.

INPI's own annual ranking of patent applicants has the same blind spot: it counts only applications filed at INPI.

## Carmakers, telecoms and the state laboratories lead

Since 2022, the biggest filers of core AI patents at INPI are:

| Rank | Organisation | Core AI applications, 2022–2025 |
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

*Source: `top_applicants.csv`. Co-filed applications count once for each applicant.*

Over the full decade, the CEA and Stellantis have traded the lead. Since 2022, Orange has moved into second place.

Counting European and international filings changes the order. Schlumberger's French arm becomes the largest filer, with 327 core AI applications since 2022, almost all at the European or international level. It is followed by Orange (185), Thales (164), Stellantis (163), InterDigital's French subsidiaries (148) and the CEA (142). Schlumberger and InterDigital are foreign-owned groups whose French research centres file the patents. Whether they count as "French AI" is an editorial choice.

## For most big patent filers, AI is still a sideline

INPI's ranking of the 50 largest patent filers is a who's who of French industry. Across those 50, AI accounts for 2.8% of applications filed from 2023 to 2025 on the core definition, and 4.2% on the wide one. That is barely more than the national average (2.3% and 3.7%).

A handful are different:

| Organisation | Core AI share | Wide AI share |
|---|---|---|
| Orange | 19.0% | 23.0% |
| Thales | 10.4% | 13.1% |
| Idemia | 11.9% | 36.7% |
| SNCF | 9.1% | 24.7% |
| Université Paris-Saclay | 11.1% | 12.7% |

*Published French applications filed 2023–2025. Source: `palmares_2025_ai.csv`.*

The two biggest filers show the gap. Stellantis files the most AI patents of any French company (122 core applications in 2023–2025), but they are 3.8% of its 3,234 applications. At Safran, France's second-largest filer, AI is 1.3%. The CEA and CNRS sit at about 4%.

Twenty of the 50 filed no core AI patent at INPI at all between 2023 and 2025. They include STMicroelectronics, Arkema, Soitec, Bosch, Continental, SKF, LVMH and the battery makers ACC and Verkor.

## The start-ups that patent AI

Outside the large groups and public research, 383 companies have filed at least two AI patent applications since 2016, across the French, European and international registers. Some are well known; many are not.

| Company | AI filings 2016–2025 | Since 2022 | What its AI patents cover |
|---|---|---|---|
| MyScript | 65 | 27 | Handwriting and digital-ink recognition |
| GrAI Matter Labs | 48 | 9 | Event-based, neuromorphic neural-network processing |
| Dental Monitoring | 34 | 6 | Analysis of dental images, models of the dental arch |
| Mipsology | 32 | 0 | Accelerating neural-network computation |
| Pasqal | 26 | 24 | Graph computation and quantum-processor configuration |
| Isorg | 25 | 9 | Image sensors and fingerprint capture |
| ID4US | 22 | 22 | Ultrasound biometric capture devices |
| Diabeloop | 19 | 9 | Insulin-dose recommendations, deep reinforcement learning |
| Anotherbrain | 18 | 6 | Anomaly detection and feature extraction |
| Prophesee | 15 | 5 | Event-based vision sensors |
| Volta Medical | 15 | 11 | Detecting heart-rhythm disorders from cardiac signals |

*Filings across FR, EP and WO; co-filings count for each applicant. Descriptions are drawn from patent titles. Source: `smaller_companies.csv`.*

Two names stand out for recent activity:
- **MyScript**, a Nantes software company founded in 1998, is by far the most prolific start-up filer.
- **ID4US**, created near Grenoble in 2022, has filed 22 AI-classified applications in its first three years.

Not every name on the list survived. Datakalab was struck off in 2025, and Eclypia, a Grenoble health-monitoring company with ten filings since 2022, went into liquidation in January 2026.

## How we counted

> **Method and caveats**
> - **Source:** INPI's patents API, covering French (FR), European (EP) and international (WO) applications filed from 2016 to 2025. Extracted 29 November 2026.
> - **Definition of AI:** patent classification codes, not keywords.
>   - *Core:* machine learning, neural networks and related models (CPC/IPC G06N, excluding quantum computing, G06N 10).
>   - *Wide:* core plus image and video recognition (G06V), speech recognition (G10L 15), natural-language processing (G06F 40) and medical diagnosis or data mining (G16H 50).
> - **Applications, not patents:** these are published applications. About 14% of applications filed at INPI are never published, so totals are lower than INPI's own counts.
> - **Publication lag:** 2025 is incomplete.
> - **Codes miss some AI.** In 2022, 29% of applications mentioning AI in their title or abstract carried no AI code. In a sample of 19 wide-set applications, 3 were not about AI, all from the wide-only codes.
> - **Co-filings:** applications with several applicants count once for each, so company totals add up to more than the number of applications.
> - **Registers are kept separate:** French, European and international figures are not added together, because the same invention can be filed in all three.
> - **Checked against INPI:** company groupings were checked against INPI's 2023 and 2024 rankings. For the largest AI filers, published counts are 86–100% of INPI's figures in 2024.
> - **INPI changed its ranking method.** Since its 2023 ranking (released in 2024), INPI counts applications filed in the year, not applications published in it. Earlier rankings are not directly comparable.
