# Section 5 (HAL and ANR) outside review, 2 December 2026

An outside analysis of the HAL and ANR figures was checked against this repo's scripts and a fresh download
of the ANR open-data files (dataanr.opendatasoft.com, 2 December 2026). Every figure it gave reproduced.

## ANR
- The handoff rule counted managing-institution categories PME, ETI, GE **and "Divers privé"**, with **no
  check on the award**. So "a company receiving money" did not fit. `scripts/anr.py` now counts PME/ETI/GE
  with an award above zero.
- Results (old rule -> new rule): 2014 17.7% -> 17.2%; 2025 7.2% -> 7.1%; AI projects with a company
  145 -> 141 of 727 matched; companies 122 -> 118 (85 PME, 11 ETI, 22 GE); company aid EUR 22.68m -> 22.60m
  of EUR 320.42m (7.1% either way).
- The AI list has 729 work-programme projects (EUR 338.79m); 727 match the partner file (EUR 320.42m).
  France 2030: 161 projects (EUR 1.443bn), 160 matched (EUR 1.426bn). Shares of matched France 2030 funding:
  higher education 44.8%, public research bodies 30.5%, foundations 20.0%, companies 3.5%.
- Total work-programme funding (project file): EUR 418.6m (2014) -> EUR 955.2m (2025). Funding of projects
  with a company partner fell (EUR 110.7m -> 83.9m under the new rule).
- Eurecom (coded PME): EUR 2.88m across 14 AI projects; without it 130 projects and 6.2%. EPITA is coded ETI
  (2 projects). Orange 10, EDF 5, Thales 4 unchanged.

## HAL
- Counts are of records (any document type), not publications. Wording changed throughout.
- AXA's 19 included 3 records naming only the AXA Research Fund (hal-01578422, hal-01964942, hal-04160341);
  the page now says 16. The pattern in `scripts/hal_co.py` now excludes "AXA Research Fund"; the saved
  `data/lab/hal_company_counts.json` predates that change (re-running needs the raw HAL download).
- A research-chair affiliation ("Chaire cyberdéfense systèmes navals (Ecole Navale, IMT Atlantique, THALES,
  DCNS)") is on 4 records and counts for both Naval Group and Thales.
- "The share is a floor" was dropped: missed companies push it down; chairs and parent names push it up.
- The "public partners" column only lists institutions named on the same records; relabelled.
- Technicolor: InterDigital bought Technicolor's research and innovation unit in 2019, not the company.
