"""Recompute palmares_check_2023_2024.csv: INPI's ranking counts (applications filed) against
published FR applications in this dataset, by parent group. Rewritten 2 December 2026 to use the
date-sliced download (raw/FR/all_sliced), deduplicated by document."""
import collections, csv, glob, json, os, sys
S = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(S)
sys.path.insert(0, S)
from groups import parent_of
from parse import fields, clean
rows = list(csv.DictReader(open(OUT + '/palmares_check_2023_2024.csv')))
tot = collections.defaultdict(collections.Counter); seen = set()
for y in (2023, 2024):
    for f in sorted(glob.glob(f'{OUT}/raw/FR/all_sliced/{y}*.json')):
        for r in json.load(open(f))['results']:
            if r['documentId'] in seen: continue
            seen.add(r['documentId'])
            for p in {parent_of(clean(n))[0] for n in fields(r).get('DENM', [])}:
                tot[p][y] += 1
for r in rows:
    for y in (2023, 2024):
        pub = tot[r['parent_group']][y]; r[f'published_{y}'] = pub
        inpi = int(r[f'inpi_{y}_filed'] or 0)
        r[f'pct_{y}'] = round(100 * pub / inpi) if inpi else ''
w = csv.DictWriter(open(OUT + '/palmares_check_2023_2024.csv', 'w', newline=''), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for y in (2023, 2024):
    a = sum(int(r[f'inpi_{y}_filed'] or 0) for r in rows); b = sum(min(r[f'published_{y}'], int(r[f'inpi_{y}_filed'] or 0)) for r in rows)
    print(y, 'INPI', a, 'published', sum(r[f'published_{y}'] for r in rows), 'coverage', round(100 * sum(r[f'published_{y}'] for r in rows) / a))
for r in rows: print(r['parent_group'], r['pct_2023'], r['pct_2024'])
