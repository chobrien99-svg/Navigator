"""Parse raw INPI search pages into applications.csv and applicants_raw.csv (before parent grouping)."""
import csv, glob, html, json, os, re, unicodedata

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = OUT + '/raw'


def fields(r):
    F = {}
    for f in r['fields']:
        F[f['name']] = f['values'] if 'values' in f else [f.get('value')]
    return F


def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(s or '')).strip()


def xmlnum(s):
    m = re.search(r'<country>(.*?)</country><doc-number>(.*?)</doc-number>(?:<kind>(.*?)</kind>)?', s or '')
    return (m.group(1) + m.group(2) + (m.group(3) or '')) if m else clean(s)


def code_flags(codes):
    """codes like 'G06N   3/02' -> flags for each set."""
    norm = [re.sub(r'\s+', '', c) for c in codes]
    sub = {c[:4]: True for c in norm}
    def main(c):
        m = re.match(r'([A-H]\d\d[A-Z])(\d+)/', c)
        return (m.group(1), int(m.group(2))) if m else (c[:4], None)
    mains = [main(c) for c in norm]
    g06n = any(s == 'G06N' for s, _ in mains)
    core = any(s == 'G06N' and g != 10 for s, g in mains)
    wide = core or any((s == 'G06V') or (s, g) in (('G10L', 15), ('G06F', 40), ('G16H', 50)) for s, g in mains)
    return norm, g06n, core, wide


def load(col, slug):
    rows = []
    for f in sorted(glob.glob(f'{RAW}/{col}/{slug}/*.json')):
        rows += json.load(open(f))['results']
    return rows


def main():
    # The paged downloads of 29 Nov repeated some records and dropped others; the year-sliced
    # re-downloads of 2 Dec 2026 (scripts/extract_sliced.py) fit in one page each and replace them.
    depa_fr = {r['documentId'] for r in load('FR', 'wide_depaFR_sliced')}
    apps, appl = [], []
    for col in ('FR', 'EP', 'WO'):
        slug = {'FR': 'wide_2016_2025', 'EP': 'wide_depaFR_sliced', 'WO': 'wide_2016_2025_depaFR'}[col]
        seen = set()
        for r in load(col, slug):
            F = fields(r)
            depn = xmlnum(F.get('DEPN', [''])[0])
            if depn in seen:
                continue
            seen.add(depn)
            norm, g06n, core, wide = code_flags(F.get('IPCR', []))
            depd = F.get('DEPD', [''])[0]
            fr_app = (r['documentId'] in depa_fr) if col == 'FR' else True
            apps.append({
                'collection': col, 'application_number': depn, 'publication_number': xmlnum(F.get('PUBN', [''])[0]),
                'document_id': r['documentId'], 'type': clean(F.get('NAT', [''])[0]),
                'filing_date': depd, 'filing_year': depd[:4], 'publication_date': F.get('PUBD', [''])[0],
                'title': clean(F.get('TIT', [''])[0]), 'ipc_codes': ' '.join(norm),
                'g06n': int(g06n), 'core': int(core), 'wide': int(wide),
                'has_french_applicant': int(fr_app), 'n_applicants': len(F.get('DENM', [])),
                'incomplete_year': int(depd[:4] in ('2024', '2025')),
            })
            for i, name in enumerate(F.get('DENM', [])):
                appl.append({'collection': col, 'application_number': depn, 'filing_year': depd[:4],
                             'core': int(core), 'wide': int(wide), 'g06n': int(g06n),
                             'app_has_french_applicant': int(fr_app), 'seq': i + 1, 'raw_name': clean(name)})
    w = csv.DictWriter(open(OUT + '/applications.csv', 'w', newline=''), fieldnames=list(apps[0]))
    w.writeheader(); w.writerows(apps)
    w = csv.DictWriter(open(OUT + '/raw/applicants_raw.csv', 'w', newline=''), fieldnames=list(appl[0]))
    w.writeheader(); w.writerows(appl)
    print(len(apps), 'applications', len(appl), 'applicant rows')


if __name__ == '__main__':
    main()
