# INPI patents API: Step 0 findings

Run date: 29 November 2026. Roughly 100 search calls and 12 record calls, all read-only.
Endpoint tested: `POST https://api-gateway.inpi.fr/services/apidiffusion/api/brevets/search`.

## Summary

| Question from the brief | Answer |
|---|---|
| Login flow (2021 PDF) | Works as documented. GET `/services/uaa/api/authenticate` returns 401 but sets `XSRF-TOKEN`; POST `/auth/login` returns 200 and sets `access_token` and `refresh_token` cookies. |
| Total count returned? | **Yes.** `metadata.count` gives the total number of matches. `size: 0` returns the count with no records, so counting costs one call. |
| Pagination ceiling | **No 500 cap found.** `size: 600` returned 600 rows; `position: 12900` worked on a 12,957-record set. Paging all 2,022 G06N records in pages of 500 gave 2,022 unique IDs, with no duplicates or gaps. Slicing by month is not needed. |
| Sort | `sort` is accepted but **silently ignored** (tried `APPLICATION_DATE ASC`, `DEPD asc`, `PUBD desc` and an object form). Paging was still stable. |
| Classification field | `IPCR` searches and comes back as `IPCR` (not `IPRC`), formatted with padding, e.g. `G06N   3/02    `. Depths work: `G06N` 2,022, `G06N3` 1,344, `G06N3/04` 111 (FR, all years). `CPC=G06N` also searches but gives a different count (1,599). |
| Date filter on filing date | `DEPD` accepts `AAAA`, `AAAAMM` and the range `AAAAMMJJ:AAAAMMJJ`. `[DEPD=2020]` and `[DEPD=20200101:20201231]` both give 12,722. |
| `fields` parameter | **Ignored.** Every response returns the same fixed set: PUBN, NAT, TIT, PUBD, DEPN, DEPD, IPCR, INVNM, INVNE, DENM, DENE. No abstract, **no SIREN (`DESI`)**, no `DEPFR`. |
| Applicant SIREN | Not in search results, but **searchable**: `[DESI=775685019]` (CEA) gives 11,426 FR applications. It is also in the full record (`/brevets/notice/<PUBN>`, needs `accept: application/xml`) as `<iid>`. |
| Applicant country | **`DEPA` filters on applicant country.** `[DEPA=FR]` works in FR, EP and WO. Checked against full records: every EP/WO hit had at least one applicant with `<country>FR</country>`, including co-filings (e.g. CEA with University of Zurich). The full record also gives each applicant's country. |
| EP and WO collections | These contain applicants from all countries (Qualcomm, Google, Oppo...). They must be filtered with `[DEPA=FR]`. |

## Query syntax that works

- Combine conditions as `[A] ET [B]`. Wrapping the whole thing in another pair of brackets (`[[A] ET [B]]`, as in the brief) returns **HTTP 204, no content**.
- OR over codes: `[IPCR=(G06N OU G06V OU G10L15 OU G06F40 OU G16H50)]` works. `[IPCR=G06N OU IPCR=G06V]` returns 204.
- Exclusion: `[IPCR=G06N] SAUF [IPCR=G06N10]` works (1,915). `ET NON` returns 204.
- A failed query returns HTTP 204 with an empty body, not an error, so the code has to treat 204 as "check the syntax" and not as "zero results".

## Keyword search

- **Accented words in a query match nothing.** `[TIT="réseau de neurones"]` gives 0; `[TIT="reseau de neurones"]` gives 17 (FR, filed 2022). Strip accents from every search term.
- Elision (standing rule): `"intelligence artificielle"` and `"d'intelligence artificielle"` both give 10 in titles (FR, 2022), so the engine treats them as the same.
- `(TIT OU ABFR)=(...)` works. The brief's full validation query gives 66 for FR 2022, but that run included the accented `réseau*`, so it needs to be rerun without accents.

## Early numbers (FR collection, filing year)

| Measure | Count |
|---|---|
| G06N, all years | 2,022 |
| G06N10 (quantum), all years | 107 |
| G06N excluding G06N10, all years | 1,915 |
| G06V / G10L15 / G06F40 / G16H50, all years | 2,286 / 439 / 277 / 155 |
| G06N filed in 2020 | 191 (baseline: 434 families) |
| G06N filed in 2016 | 16 (baseline: 81 families) |
| G06N filed in 2022: FR / EP with French applicant / WO with French applicant | 213 (199 with French applicant) / 208 / 136 |
| Wide set filed in 2022 | 419 |
| All FR applications filed 2020 / 2022 / 2024 / 2025 | 12,722 / 12,957 / 13,137 / 5,175 |

INPI's published totals are 15,458 for 2024 and 16,807 for 2025. The gap fits the 18-month publication delay. The FR collection alone is well below the baseline: many French AI inventions go straight to EP or WO and never appear as a French national application. **FR on its own is not a good headline figure.**

## Blocker: request quota

After about 100 calls the API began answering every request with:

`HTTP 429 — "You have exhausted your API Request Quota"`

The 2021 technical PDF gives no number. It mentions quotas only to say that an `x-forwarded-for` header is "indispensable pour la gestion des quotas utilisateurs", and its list of error codes leaves out 429.

**Measured on 29 November 2026:** about 25 minutes after the cutoff, one test call worked again. The response headers state the limits:

- `X-Rate-Limit-Remaining: 99`, which means **100 requests per window**
- `X-Size-Limit-Remaining: 49999999`, which means **about 50 MB of responses per window**

The window is under 30 minutes and is probably one hour (calls began at about 13:50 UTC and were refused from 14:06). That needs confirming by watching the header. Plan for 100 calls per hour, and read `X-Rate-Limit-Remaining` on every response so the run stops before it hits zero.

This changes the plan:

- The brief's month-by-code slicing (about 600 queries per collection) **is not needed and would not fit the quota**. Since there is no pagination ceiling, the whole wide set for one collection and one year is a few pages of 500.
- Reading SIREN from full records means one call per application (thousands). That does not fit either. Cheaper options: (a) one `[DESI=<siren>]` count query per organisation for the top-50 denominators and the Navigator match; (b) match applicant names (`DENM`) to SIREN locally.

## Settled during the extraction run (29 November 2026)

- **Volume:** the run used 90 calls with pages of 1,000 (no `size` cap was hit). `X-Rate-Limit-Remaining` went from 98 to about 9 without a 429.
- **Keyword validation:** run without accents for FR 2022. 132 hits, 38 of which carry no wide-set code. The elided variant gives the same 132.
- **Code definitions:** checked (see README). G06N 10 is quantum computing.
- **`IPCR` field:** the returned `IPCR` values contain the codes used to compute set membership locally. Every record the search returned carries at least one G06N, G06V, G10L 15, G06F 40 or G16H 50 code, so search and local flags agree.

## Not checked yet

- INPI's Swagger page and palmaresbrevets.inpi.fr are blocked by this environment's network rules. The top 50 has been transcribed from the 3 March 2026 press release instead, into `palmares_2025_top50.csv` (it has 9 public institutions and 4 ETIs, as the release says).
- The PDF says patent families are not in the API; they come from the EPO's OPS service. Matching FR, EP and WO filings of the same invention would need OPS or a per-record notice call (the notice carries `family-id`).
- `CPC` versus `IPCR`: which scheme INPI's `IPCR` field holds (the full record lists CPC symbols from the EPO) and why `CPC=G06N` gives fewer hits.
- Code definitions against the current CPC/IPC schemes.
- The full keyword validation query, without accents.
- How long the quota takes to reset.
