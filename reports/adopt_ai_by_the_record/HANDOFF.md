# Handoff: changes made to "Adopt AI by the Record" outside the Claude Code repo

Live page: https://claude.ai/artifact/BPioirQtFoipmHVjsumcU1
Live version when this was written: 1795982630-860d (29 November 2026, 21:03 Paris time)

The live page is the reference. It contains Claude Code's patent section plus the
changes below, which were made in a separate Claude session and are NOT in the repo.

## 1. Section 5, "In the lab" (id="lab")
Added before the patent work, so it may already be in the repo's source. Check.
- Charts: #c-hal (share of AI publications on HAL with a company co-author, by year),
  #c-anr (share of ANR projects with a funded company partner, by year).
- Table: #t-hal (top 14 companies, 2016-20, 2021-25, total, public partners).
- Data object: D.lab  {docs, codocs, hal_years[], top[], anr_years[], anr_ai{}}
- Built by: scripts/hal_dl.py (download), scripts/hal_co.py (company matching),
  scripts/anr.py (ANR shares). Outputs in data/hal_company_counts.json and
  data/anr_company_share.json.
- anr.py reads CSV exports from dataanr.opendatasoft.com:
  projets-intelligence-artificielle, plan-action-partenaires-finances,
  plan-action-projets-finances, ods_france2030-partenaires, ods_france2030-projets.

## 2. "Double by 2027" block in the procurement section (id="state")
Inserted after the two procurement cards, before the section's source note.
- Chart: #c-su (share of public contracts won by venture-backed start-ups, by year).
- Data object: D.su  {years[{label,value,n,all,firms,buyers}], c2022, c2025}
  It was prepended to the data object: const D={"su":{...},"prog":...
- One JS line added just before the closing script tag: cols('c-su', ...).
- Source rows: data/startup_contracts_by_year.json. Columns in order:
  year, all contracts, contracts by any Navigator start-up, contracts by
  venture-backed start-ups, venture-backed firms, buyers, venture-backed with
  SIREN >= 800000000, AI-tagged contracts, AI-tagged firms, State contracts,
  State contracts to venture-backed.
- Method: DECP consolidated file of 28 Nov 2026, current versions, notified
  2019-01-01 to 2026-11-29; left(titulaire_id, 9) matched to SIRENs of Navigator
  organisations of type "startup". "Venture-backed" = at least one funding round
  with stage pre_seed, seed or series_a to series_f.
  This join should be rebuilt in the repo straight from Navigator and DECP.

## 3. Method note (footer id="method")
- Added sentence beginning "Start-up contracts: the same file matched by company number".
- Added checklist item: "the definition of start-up used in the procurement match,
  which lets in some mature companies".

## Open points
- Datakalab is shown as struck off under "Not all survive"; it may have been
  acquired. Verify before publication.
- The page is currently shared publicly while still marked as a draft.
