"""Re-download, in date slices small enough to fit in one page, the sets whose paged
download returned duplicate records (2 December 2026). Read-only: search calls only.
The INPI API's paging repeated about 15% of records in the 2023-2025 'all filings'
download (13,362 rows, 11,135 unique for 2023) and dropped the same number."""
import calendar, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extract as X

def slices(y, size):
    # The quota is about 100 requests an hour, so slices are as large as one page allows.
    if size == 'year':
        yield f'{y}0101', f'{y}1231'; return
    for m in range(1, 13):
        last = calendar.monthrange(y, m)[1]
        parts = ((1, 10), (11, 20), (21, last)) if size == 'tenday' else ((1, last),)
        for a, b in parts:
            yield f'{y}{m:02d}{a:02d}', f'{y}{m:02d}{b:02d}'

def run(col, slug, base_query, years, size):
    d = f'{X.RAW}/{col}/{slug}'
    os.makedirs(d, exist_ok=True)
    for y in years:
        for a, b in slices(y, size):
            f = f'{d}/{a}.json'
            if os.path.exists(f):
                continue
            q = f'[DEPD={a}:{b}]' + (f' ET {base_query}' if base_query else '')
            code, text = X.call('POST', '/services/apidiffusion/api/brevets/search',
                                {'collections': [col], 'query': q, 'size': X.PAGE, 'position': 0})
            if code == 204:
                json.dump({'metadata': {'count': 0, 'query': q}, 'results': []}, open(f, 'w')); continue
            if code != 200:
                raise RuntimeError(f'{code} {text[:200]}')
            data = json.loads(text)
            n, tot = len(data['results']), data['metadata']['count']
            if tot > n:
                # too many for one page: fetch it day by day instead
                X.log(col, slug, a, b, tot, '> page; splitting by day')
                for day in range(int(a[6:]), int(b[6:]) + 1):
                    da = f'{a[:6]}{day:02d}'; fd = f'{d}/{da}d.json'
                    if os.path.exists(fd):
                        continue
                    qd = f'[DEPD={da}]' + (f' ET {base_query}' if base_query else '')
                    code, text = X.call('POST', '/services/apidiffusion/api/brevets/search',
                                        {'collections': [col], 'query': qd, 'size': X.PAGE, 'position': 0})
                    dd = json.loads(text) if code == 200 else {'metadata': {'count': 0, 'query': qd}, 'results': []}
                    if dd['metadata']['count'] > len(dd['results']):
                        raise RuntimeError(f'day {da} exceeds one page')
                    json.dump(dd, open(fd, 'w'), ensure_ascii=False)
                    X.log(col, slug, da, len(dd['results']))
                continue
            json.dump(data, open(f, 'w'), ensure_ascii=False)
            X.log(col, slug, a, b, n)

if __name__ == '__main__':
    X.login()
    W = f'{X.WIDE} ET [DEPA=FR]'
    run('FR', 'wide_depaFR_sliced', W, range(2016, 2026), 'year')
    run('EP', 'wide_depaFR_sliced', W, range(2016, 2026), 'year')
    run('FR', 'all_sliced', '', (2023, 2024), 'tenday')
    run('FR', 'all_sliced', '', (2025,), 'month')
    X.log('DONE', X.state['calls'])
