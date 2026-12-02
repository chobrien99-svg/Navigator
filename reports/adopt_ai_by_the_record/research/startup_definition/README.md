# Checking the start-up definition (section 7, "double by 2027"), 2 December 2026

**Definition on the page:** a Navigator organisation of type "startup" with at least one pre-seed, seed or Series A–F
round; 698 such companies hold a public contract awarded since 2019.

**Navigator cannot test age or ownership:** `founded_year` is empty and `status` is "active" for all the top holders,
so acquisitions are not recorded. The company register (recherche-entreprises.api.gouv.fr) was unreachable through
the session proxy on 2 December, so register creation dates and size categories were not fetched; `sirene_fetch.py`
logic is described in the session notes and can be rerun when the host responds.

## Files
- `top25_holders_review.csv`: the 25 largest venture-backed holders (contracts 2019–2026 and 2025), DECP holder
  name, linked Navigator start-up, its venture rounds, and an assessment to confirm (keep / exclude / check).
  Assessments are judgements from names and Navigator data, not register checks; "c." dates are approximate.
- `navigator_flags_2026-12-02.json`: holders whose first venture round was before 2010 (105), holders with no venture
  round since 2014 (199), and the 93 holders whose DECP name does not match the linked Navigator start-up (mixes
  harmless legal names, acquirers holding a bought start-up's company number, and wrong links).
- `sensitivity.json`: section 7 figures under each rule, and the 32 "clear cases" (wrong links, large companies,
  acquirers) used for the first rule.

## Sensitivity (venture-backed contracts; all published contracts grew 18% from 2022 to 2025)

| Rule | 2022 | 2025 | Growth | Share 2022 | Share 2025 | Winners 2022 | Winners 2025 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Page (baseline) | 1,036 | 1,410 | 36% | 0.41% | 0.48% | 257 | 276 |
| 32 clear cases excluded | 799 | 1,228 | 54% | 0.32% | 0.42% | 238 | 256 |
| All 93 name mismatches excluded | 757 | 1,165 | 54% | 0.30% | 0.40% | 219 | 233 |
| First venture round before 2010 excluded | 905 | 1,195 | 32% | 0.36% | 0.41% | 217 | 231 |
| No venture round since 2014 excluded | 712 | 904 | 27% | 0.29% | 0.31% | 171 | 193 |
| Clear cases + first round before 2010 | 687 | 1,067 | 55% | 0.28% | 0.36% | 202 | 215 |
| All three rules | 470 | 718 | 53% | 0.19% | 0.24% | 143 | 158 |

**Reading:** under every rule, start-up contracts grow faster than the market and their share rises, so the
direction of the finding holds. The levels on the page (1,410 contracts, 0.48%, 257 and 276 winners, "the ten largest
holders account for 627") are inflated by wrong company links and companies that are no longer start-ups. The card
naming "Swile and Bimpli" among the five largest holders is wrong about Bimpli (a BPCE subsidiary linked to Comiteo's
record) and the top-10 figure includes Videlio (wrongly linked to CoWork.io), Curium PET France and La Maison Bleue.

**Navigator data issues to fix (separate from the report):** wrong SIREN links (e.g. CoWork.io → Videlio's SIREN,
BuyCo → Solar Cloth System, Probeautic → Beauté et Parfums) and start-ups whose SIREN now belongs to an acquirer
(Talentsoft → Cegid, Cyclopharma → Curium, Plum → Octopus Energy, Truckfly → Michelin, TravelCar → Free2Move,
Atelier Cologne → L'Oréal, Digitick → Vivendi Ticketing, Purepeople → Webedia, Vade Secure → Hornetsecurity,
HalioDx → Veracyte, Comiteo → Bimpli).

## Proper fix applied (2 December 2026)

The 104 links were checked against the company register via Pappers (`verification/batch{1,2,3}.json`):
48 correct (legal name differs from brand), 29 acquired, 11 buyer's or pre-existing company's SIREN,
7 unrelated, 10 established businesses, 5 unclear (left unchanged).

Navigator corrected by `supabase/migrations/phase46/01_fix_startup_siren_links.sql` (applied):
19 SIRENs cleared, 2 own SIRENs added (CoWork.io, Arioneo), 31 start-ups set to `acquired`,
10 organisations reclassified as `corporate`. Navigator now has 6,431 start-ups with a SIREN
(4,387 venture-backed, 761 AI-tagged); the local export was patched and checked against these totals.

The procurement join now drops a start-up's contracts from its acquisition year
(`data/navigator/acquired_startups.csv`). New section 7 figures: venture-backed start-up contracts
679 (2022) → 970 (2025), +43% against +18% for all contracts; share 0.27% → 0.33%; winners 232 → 246;
ten largest holders 381 of 970 in 2025; three largest since 2022: Swile, Mooncard (Moongroup), Agorastore.
