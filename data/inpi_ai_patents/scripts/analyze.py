"""Build applicants, parent groups, by_year, top_applicants and palmares tables from parsed data."""
import csv, collections, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import parent_of, FOREIGN_SUFFIX, FOREIGN_GROUPS, norm
from parse import fields, clean, xmlnum

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def wcsv(name, rows, cols=None):
    cols = cols or list(rows[0])
    with open(f'{OUT}/{name}', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)


apps = list(csv.DictReader(open(OUT + '/applications.csv')))
app_by = {(a['collection'], a['application_number']): a for a in apps}
raw = list(csv.DictReader(open(OUT + '/raw/applicants_raw.csv')))

# ---- applicants.csv with parent and French/foreign
applicants, pg = [], {}
for r in raw:
    a = app_by[(r['collection'], r['application_number'])]
    parent, basis, n = parent_of(r['raw_name'])
    if a['has_french_applicant'] != '1':
        fr, fb = 0, 'application has no applicant with country FR'
    elif a['n_applicants'] == '1':
        fr, fb = 1, 'sole applicant on an application with a French applicant'
    elif parent in FOREIGN_GROUPS or FOREIGN_SUFFIX.search(n):
        fr, fb = 0, 'co-applicant; foreign legal-form suffix or known foreign group'
    else:
        fr, fb = 1, 'co-applicant; presumed French (no foreign legal-form suffix)'
    applicants.append({'collection': r['collection'], 'application_number': r['application_number'],
                       'filing_year': r['filing_year'], 'g06n': r['g06n'], 'core': r['core'], 'wide': r['wide'],
                       'raw_name': r['raw_name'], 'parent': parent, 'french': fr, 'french_basis': fb})
    if basis != 'own name (no merge)':
        k = r['raw_name'].upper()
        pg.setdefault(k, {'raw_name': r['raw_name'], 'siren': '', 'parent': parent, 'basis': basis, 'n_rows': 0})
        pg[k]['n_rows'] += 1
wcsv('applicants.csv', applicants)

# ---- by_year.csv
counts = json.load(open(OUT + '/raw/counts.json'))
by = []
for y in range(2016, 2026):
    ys = str(y)
    row = {'filing_year': y}
    for col in ('FR', 'EP', 'WO'):
        s = [a for a in apps if a['collection'] == col and a['filing_year'] == ys and a['has_french_applicant'] == '1']
        for k in ('g06n', 'core', 'wide'):
            row[f'{col}_{k}'] = sum(a[k] == '1' for a in s)
    row['FR_wide_any_applicant'] = sum(a['collection'] == 'FR' and a['filing_year'] == ys and a['wide'] == '1' for a in apps)
    row['FR_all_applications_published'] = counts[f'FR_all_{ys}']['count']
    row['FR_all_with_french_applicant'] = counts[f'FR_all_depaFR_{ys}']['count']
    row['FR_core_share_pct'] = round(100 * row['FR_core'] / row['FR_all_with_french_applicant'], 2)
    row['FR_wide_share_pct'] = round(100 * row['FR_wide'] / row['FR_all_with_french_applicant'], 2)
    row['publication_status'] = {2024: 'mostly published', 2025: 'partial: filed after mid-2025 not yet published'}.get(y, 'complete')
    by.append(row)
wcsv('by_year.csv', by)

# ---- top_applicants.csv: count each application once per French parent group
def top(scope_cols, years, setk, n=30):
    c = collections.Counter()
    for (col, num), grp in group_apps.items():
        a = app_by[(col, num)]
        if col in scope_cols and int(a['filing_year']) in years and a[setk] == '1':
            for p in grp:
                c[p] += 1
    return c.most_common(n)

group_apps = collections.defaultdict(set)
for r in applicants:
    if r['french'] == 1:
        group_apps[(r['collection'], r['application_number'])].add(r['parent'])
tops = []
for scope, cols in (('FR', ('FR',)), ('FR+EP+WO filings', ('FR', 'EP', 'WO'))):
    for period, yrs in (('2016-2025', range(2016, 2026)), ('2022-2025', range(2022, 2026))):
        for setk in ('core', 'wide'):
            for i, (p, k) in enumerate(top(cols, yrs, setk), 1):
                tops.append({'scope': scope, 'period': period, 'set': setk, 'rank': i, 'parent': p, 'applications': k})
wcsv('top_applicants.csv', tops)

# ---- palmares_2025_ai.csv: totals from every FR application filed 2023-2025, same grouping rules
tot = collections.defaultdict(lambda: collections.Counter())
seen_all = set()
for y in (2023, 2024, 2025):
    # date-sliced re-download of 2 Dec 2026; the paged all_{y} download repeated ~15% of records
    for f in sorted(glob.glob(f'{OUT}/raw/FR/all_sliced/{y}*.json')):
        for r in json.load(open(f))['results']:
            if r['documentId'] in seen_all:
                continue
            seen_all.add(r['documentId'])
            F = fields(r)
            ps = {parent_of(clean(n))[0] for n in F.get('DENM', [])}
            for p in ps:
                tot[p][y] += 1
# The AI count for a ranked group uses all of its entities, French or not, on the same basis as its
# total (every FR application naming the group) and as INPI's ranking. Changed 2 December 2026: the
# French-applicant-only count missed STMicroelectronics, Bosch, Continental and Schaeffler (Vitesco).
group_apps_any = collections.defaultdict(set)
for r in applicants:
    group_apps_any[(r['collection'], r['application_number'])].add(r['parent'])
ai = collections.defaultdict(lambda: collections.Counter())
for (col, num), grp in group_apps_any.items():
    a = app_by[(col, num)]
    if col == 'FR' and a['filing_year'] in ('2023', '2024', '2025'):
        for p in grp:
            for k in ('core', 'wide'):
                if a[k] == '1':
                    ai[p][k] += 1
name_map = {'CEA (COMMISSARIAT A L\'ENERGIE ATOMIQUE ET AUX ENERGIES ALTERNATIVES)': 'CEA',
            'CENTRE NATIONAL DE LA RECHERCHE SCIENTIFIQUE': 'CNRS', 'GROUPE ARKEMA': 'ARKEMA', 'SEB S.A.': 'SEB',
            'EDF (GROUPE)': 'EDF', 'GAZTRANSPORT ET TECHNIGAZ (GTT)': 'GTT', 'GROUPE SOITEC': 'SOITEC',
            'ACC - AUTOMOTIVE CELLS COMPANY SE': 'ACC', 'SIDEL PARTICIPATIONS': 'SIDEL',
            'INSTITUT NATIONAL DE LA SANTE ET DE LA RECHERCHE MEDICALE': 'INSERM', 'ROBERT BOSCH GMBH': 'BOSCH',
            'UNIVERSITE CLAUDE BERNARD LYON 1 (UCBL)': 'UNIVERSITE CLAUDE BERNARD LYON 1', 'GROUPE SOMFY': 'SOMFY',
            'BEIJING ROBOROCK TECHNOLOGY CO. LTD.': 'ROBOROCK', 'GROUPE SNCF': 'SNCF', 'LABORATOIRES PIERRE FABRE': 'PIERRE FABRE',
            'CEVA SANTE ANIMALE': 'CEVA SANTE ANIMALE'}
pal = []
for r in csv.DictReader(open(OUT + '/palmares_2025_top50.csv')):
    p = name_map.get(r['name'], r['name'])
    t = tot.get(p, collections.Counter())
    total = sum(t.values())
    pal.append({'rank_2025': r['rank_2025'], 'name': r['name'], 'parent_group': p,
                'inpi_count_2025_ranking': r['fr_applications_2025'],
                'fr_published_2023': t[2023], 'fr_published_2024': t[2024], 'fr_published_2025_partial': t[2025],
                'fr_published_2023_2025': total,
                'ai_core_2023_2025': ai[p]['core'], 'ai_wide_2023_2025': ai[p]['wide'],
                'ai_core_share_pct': round(100 * ai[p]['core'] / total, 1) if total else '',
                'ai_wide_share_pct': round(100 * ai[p]['wide'] / total, 1) if total else ''})
    if total == 0:
        print('WARNING no totals for', p)
wcsv('palmares_2025_ai.csv', pal)

# parent_groups.csv (SIREN filled later from Navigator matches where available)
wcsv('parent_groups.csv', sorted(pg.values(), key=lambda x: (x['parent'], -x['n_rows'])))
print('done', len(applicants), 'applicant rows;', len(pg), 'merged raw names')
