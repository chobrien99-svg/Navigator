"""Navigator matches and list of smaller AI-filing companies (French applicants, wide set)."""
import csv, re, sys, collections, os
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
from groups import norm, parent_of
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LF = re.compile(r'\b(SAS|SASU|SA|SARL|SE|S A S|S A|EURL|SCA|SNC|GIE|AND)\b')
def key(raw):
    k = LF.sub(' ', norm(raw))
    k = re.sub(r'\b(TECHNOLOGIES|TECHNOLOGY|TECHNOLOGIE)\b', 'TECH', k)
    k = re.sub(r'\b(DEVELOPPEMENT)\b', 'DEV', k)
    k = re.sub(r'^GRAL MATTER', 'GRAI MATTER', k)
    return re.sub(r'\s+', ' ', k).strip()
PUB = re.compile(r'UNIV|ECOLE|INSTITUT|\bINST\b|\bINP\b|CENTRE HOSP|\bCHU\b|HOPITA|HOSPICES|ASSIST|FONDATION|\bFOND\b|ASSOCIATION|\bASS\b|ETAT FRANCAIS|MINI DE|CONSERVATOIRE|CNAM|INSA|CENTRALE|COMMISSARIAT|CENTRE NAT|SATT|\bIRT\b|INSERM|INRIA|\bCNRS\b|\bIMT\b|CONSEJO|OFFICE NATIONAL|BRGM|REGIE AUTONOME|FRANCAIS DU SANG|CENTRE D ?ETUDES|CENTRE DE RECH|PARIS SCIENCES|PARISTECH|JUNIA|YNCREA|CESI|SIGMA CLERMONT|AMVALOR|GENETHON|\bIHU\b|BIOASTER|\bB ?COM\b')
LARGE = set(open(S + '/large_companies.txt').read().split('\n')) - {''}
nav = {}
for line in open(S + '/nav_matches.txt'):
    k, siren, name = line.rstrip('\n').split('|')
    nav[key(k)] = (siren, name, k)

c = collections.defaultdict(collections.Counter); raws = collections.defaultdict(set)
for r in csv.DictReader(open(OUT + '/applicants.csv')):
    if r['french'] != '1' or r['wide'] != '1':
        continue
    p, basis, n = parent_of(r['raw_name'])
    k = key(r['raw_name'])
    raws[k].add(r['raw_name'])
    c[k][r['collection']] += 1; c[k]['total'] += 1
    if r['core'] == '1': c[k]['core'] += 1
    if r['filing_year'] >= '2022': c[k]['since2022'] += 1
    c[k]['_merged'] = int(basis != 'own name (no merge)' and p != 'GRAI MATTER LABS')

# navigator_matches.csv
rows = []
for k, (siren, name, orig) in nav.items():
    v = c.get(k, collections.Counter())
    rows.append({'navigator_name': name, 'siren': siren, 'inpi_applicant_names': ' ; '.join(sorted(raws.get(k, []))),
                 'FR_wide': v['FR'], 'EP_wide': v['EP'], 'WO_wide': v['WO'], 'all_wide': v['total'], 'all_core': v['core'],
                 'all_wide_2022_2025': v['since2022'],
                 'match_basis': 'exact name after removing legal forms, vs Navigator organization or legal name'
                 + ('; weak: generic name, check' if orig in ('MEDTECH',) else '') + ('; matched by hand (Navigator spells it differently)' if orig in ('ANOTHER BRAIN','DENTAL MONITORING','GRAI MATTER LABS','SUBSTRATE HD','DIGITAL FOR MENTAL HEALTH','OSO AI') else '') + ('; added to Navigator 2026-11-29 (phase44)' if orig in ('MYSCRIPT','ID4US','UNISSEY','KERQUEST','ZHOR TECH','OSO AI') else '') + ('; two SIRENs in Navigator' if '/' in siren else '')})
rows.sort(key=lambda x: -x['all_wide'])
w = csv.DictWriter(open(OUT + '/navigator_matches.csv', 'w', newline=''), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

# smaller_companies.csv
rows = []
for k, v in c.items():
    if v['_merged'] or PUB.search(k) or k in LARGE or v['total'] < 2:
        continue
    rows.append({'applicant': k, 'raw_names': ' ; '.join(sorted(raws[k]))[:200], 'FR': v['FR'], 'EP': v['EP'], 'WO': v['WO'],
                 'filings_all_collections': v['total'], 'core_filings': v['core'], 'filings_2022_2025': v['since2022'],
                 'in_navigator': 'yes' if k in nav else 'no', 'navigator_siren': nav.get(k, ('',))[0]})
rows.sort(key=lambda x: (-x['filings_all_collections'], x['applicant']))
w = csv.DictWriter(open(OUT + '/smaller_companies.csv', 'w', newline=''), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), 'smaller companies with >=2 AI filings;', sum(r['in_navigator'] == 'yes' for r in rows), 'in Navigator')
print(' | '.join(f"{r['applicant']} {r['filings_all_collections']} {r['in_navigator']}" for r in rows[:40]))
