"""INPI AI-patent extraction. Read-only. Credentials come from the INPI_USERNAME and INPI_PASSWORD environment variables.
Raw pages are saved before parsing; existing pages are skipped so the run can resume."""
import json, os, sys, time, random
import requests

S = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(S)
RAW = OUT + '/raw'
LOG = os.environ.get('INPI_LOG', '/tmp/inpi_run.log')  # keep logs outside the repo
BASE = 'https://api-gateway.inpi.fr'
WIDE = '[IPCR=(G06N OU G06V OU G10L15 OU G06F40 OU G16H50)]'
RANGE = '[DEPD=20160101:20251231]'
PAGE = 1000

sess = requests.Session()
state = {'remaining': None, 'calls': 0}


def log(*a):
    msg = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a)
    print(msg, flush=True)
    open(LOG, 'a').write(msg + '\n')


def login():
    sess.cookies.clear()
    sess.get(BASE + '/services/uaa/api/authenticate', timeout=60)
    x = sess.cookies.get('XSRF-TOKEN')
    creds = {'username': os.environ['INPI_USERNAME'], 'password': os.environ['INPI_PASSWORD'], 'rememberMe': True}
    r = sess.post(BASE + '/auth/login', json=creds, headers={'X-XSRF-TOKEN': x}, timeout=60)
    log('login', r.status_code)
    r.raise_for_status()
    # API expects the refresh token under the cookie name session_token
    sess.cookies.set('session_token', sess.cookies.get('refresh_token'), domain='api-gateway.inpi.fr')


def headers(accept='application/json'):
    x = sess.cookies.get('XSRF-TOKEN')
    return {'accept': accept, 'X-XSRF-TOKEN': x}


def call(method, path, body=None, accept='application/json'):
    """One API call with quota handling. Returns (status, text)."""
    for attempt in range(40):
        if state['remaining'] is not None and state['remaining'] <= 1:
            log('quota nearly used; sleeping 10 min')
            time.sleep(600)
            state['remaining'] = None
        time.sleep(1.2)
        try:
            if method == 'POST':
                r = sess.post(BASE + path, json=body, headers=headers(accept), timeout=180)
            else:
                r = sess.get(BASE + path, headers=headers(accept), timeout=180)
        except requests.RequestException as e:
            log('network error', type(e).__name__, '- retry')
            time.sleep(5 * (attempt + 1))
            continue
        state['calls'] += 1
        rem = r.headers.get('X-Rate-Limit-Remaining')
        if rem is not None:
            state['remaining'] = int(rem)
        if r.status_code == 429:
            log('429 quota exhausted; sleeping 10 min')
            state['remaining'] = None
            time.sleep(600)
            continue
        if r.status_code in (401, 403):
            log('auth', r.status_code, '- re-login')
            login()
            continue
        if r.status_code >= 500:
            log('server', r.status_code, '- backoff')
            time.sleep(30 * (attempt + 1))
            continue
        return r.status_code, r.text
    raise RuntimeError('too many retries')


def search_all(collection, slug, query):
    """Page through a query, saving raw pages to raw/<collection>/<slug>/<position>.json."""
    d = f'{RAW}/{collection}/{slug}'
    os.makedirs(d, exist_ok=True)
    pos, total = 0, None
    while total is None or pos < total:
        f = f'{d}/{pos:06d}.json'
        if os.path.exists(f):
            data = json.load(open(f))
        else:
            code, text = call('POST', '/services/apidiffusion/api/brevets/search',
                              {'collections': [collection], 'query': query, 'size': PAGE, 'position': pos})
            if code == 204:
                log('204 for', collection, slug, '- query syntax?')
                return 0
            if code != 200:
                raise RuntimeError(f'{code} {text[:200]}')
            data = json.loads(text)
            json.dump(data, open(f, 'w'), ensure_ascii=False)
        total = data['metadata']['count']
        n = len(data['results'])
        log(collection, slug, 'pos', pos, 'got', n, 'of', total, 'remaining', state['remaining'])
        if n == 0:
            break
        pos += n
    return total


def count(collection, query):
    code, text = call('POST', '/services/apidiffusion/api/brevets/search',
                      {'collections': [collection], 'query': query, 'size': 0})
    if code == 204:
        return None
    return json.loads(text)['metadata']['count']


def main():
    login()
    # 1. AI sets (wide set, all codes returned, membership computed locally)
    search_all('FR', 'wide_2016_2025', f'{WIDE} ET {RANGE}')
    search_all('FR', 'wide_2016_2025_depaFR', f'{WIDE} ET {RANGE} ET [DEPA=FR]')
    search_all('EP', 'wide_2016_2025_depaFR', f'{WIDE} ET {RANGE} ET [DEPA=FR]')
    search_all('WO', 'wide_2016_2025_depaFR', f'{WIDE} ET {RANGE} ET [DEPA=FR]')

    # 2. Counts: totals per year, AI sets per year as a cross-check, keyword gap
    cf = OUT + '/raw/counts.json'
    counts = json.load(open(cf)) if os.path.exists(cf) else {}
    todo = {}
    for y in range(2016, 2026):
        todo[f'FR_all_{y}'] = ('FR', f'[DEPD={y}]')
        todo[f'FR_all_depaFR_{y}'] = ('FR', f'[DEPD={y}] ET [DEPA=FR]')
    kw = '[(TIT OU ABFR)=("intelligence artificielle" OU "apprentissage automatique" OU "reseau* de neurones" OU "apprentissage profond")]'
    kw_elided = '[(TIT OU ABFR)=("d\'intelligence artificielle" OU "d\'apprentissage automatique" OU "reseau* de neurones" OU "d\'apprentissage profond")]'
    todo['FR_kw_2022'] = ('FR', f'{kw} ET [DEPD=2022]')
    todo['FR_kw_elided_2022'] = ('FR', f'{kw_elided} ET [DEPD=2022]')
    todo['FR_kw_not_wide_2022'] = ('FR', f'{kw} ET [DEPD=2022] SAUF {WIDE}')
    todo['FR_wide_2022'] = ('FR', f'{WIDE} ET [DEPD=2022]')
    todo['FR_G06N_all_years'] = ('FR', '[IPCR=G06N]')
    for k, (col, q) in todo.items():
        if k not in counts:
            counts[k] = {'collection': col, 'query': q, 'count': count(col, q)}
            json.dump(counts, open(cf, 'w'), ensure_ascii=False, indent=1)
            log('count', k, counts[k]['count'])

    # 3. All FR applications filed 2023-2025 (denominators for the top-50 question)
    for y in (2023, 2024, 2025):
        search_all('FR', f'all_{y}', f'[DEPD={y}]')

    # 4. Full records for 20 random wide-set FR applications (abstract check)
    ids = []
    for f in sorted(os.listdir(f'{RAW}/FR/wide_2016_2025')):
        ids += [r['documentId'] for r in json.load(open(f'{RAW}/FR/wide_2016_2025/{f}'))['results']]
    random.seed(2026)
    nd = f'{RAW}/FR/notices_sample'
    os.makedirs(nd, exist_ok=True)
    for i in sorted(random.sample(ids, min(20, len(ids)))):
        f = f'{nd}/{i}.xml'
        if not os.path.exists(f):
            code, text = call('GET', f'/services/apidiffusion/api/brevets/notice/{i}', accept='application/xml')
            open(f, 'w').write(text)
            log('notice', i, code)
    log('DONE. calls this run:', state['calls'])


if __name__ == '__main__':
    main()
