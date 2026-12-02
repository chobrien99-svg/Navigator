"""Section 7, "double by 2027" block: start-up share of public contracts.

Two steps.

1. JOIN (run when the DECP file and a Navigator export are available):
     python scripts/procurement.py join --decp work/decp.parquet \
         --startups data/navigator/navigator_startups.csv --out data/procurement
   Writes the three files the page is built from:
     startup_contracts_by_year.json            one row per year (columns in YEAR_COLS)
     public_contracts_won_by_navigator_startups.csv   one row per contract and holder
     startup_contract_holders_flags.csv        one row per start-up SIREN holding a contract
   DECP: consolidated file "decp.parquet" from data.gouv.fr dataset 608c055b35eb4e6ee20eb325
   (https://www.data.gouv.fr/datasets/donnees-essentielles-de-la-commande-publique-consolidees-format-tabulaire).
   Navigator: run sql/navigator_startups.sql and save the result as CSV.

2. PAGE NUMBERS (run by build.py): page_numbers() derives D.su and the figures quoted in the text.

Method (handoff of 29 November 2026, checked against its outputs):
  - current versions of contracts only, notified 2019-01-01 to the file date;
  - a contract is a distinct uid; holder SIREN = first 9 characters of titulaire_id;
  - "start-up" = Navigator organisation of type startup; "venture-backed" = at least one funding round
    with stage pre_seed, seed or series_a to series_f;
  - buyers are counted by buyer id; "State" = buyer category "État";
  - the ten largest holders are ranked by distinct contracts.
"""
import argparse
import collections
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.join(HERE, '..', 'data', 'procurement')
NAV = os.path.join(HERE, '..', 'data', 'navigator')

YEAR_COLS = ['year', 'all_contracts', 'startup_contracts', 'vc_contracts', 'vc_firms', 'vc_buyers',
             'vc_contracts_siren_ge_800000000', 'ai_contracts', 'ai_firms', 'state_contracts', 'state_vc_contracts']

# DECP column names. The schema could not be read in the session that wrote this script
# (the file host was unreachable); `join` prints the schema and stops if any of these are missing.
COL = {
    'uid': 'uid',
    'holder_id': 'titulaire_id',
    'holder_name': 'titulaire_nom',
    'date': 'dateNotification',
    'buyer_id': 'acheteur_id',
    'buyer_name': 'acheteur_nom',
    'buyer_category': 'acheteur_categorie',
    'subject': 'objet',
    'amount': 'montant',
    'current': 'donneesActuelles',
    'amount_flag': 'montant_anomalie',
}


def join(decp, startups, out, start='2019-01-01'):
    import duckdb
    con = duckdb.connect()
    cols = [r[0] for r in con.execute(f"DESCRIBE SELECT * FROM read_parquet('{decp}')").fetchall()]
    missing = [v for v in COL.values() if v not in cols]
    if missing:
        print('DECP columns:', ', '.join(cols))
        sys.exit(f'Missing expected columns {missing}: update COL in procurement.py')
    c = COL
    con.execute(f"""CREATE TABLE decp AS SELECT DISTINCT
        "{c['uid']}" uid, left("{c['holder_id']}", 9) siren, "{c['holder_name']}" holder,
        year("{c['date']}"::DATE) yr, "{c['buyer_id']}" buyer_id, "{c['buyer_name']}" buyer,
        "{c['buyer_category']}" buyer_category, "{c['subject']}" subject, "{c['amount']}" amount, "{c['amount_flag']}" amount_flag
        FROM read_parquet('{decp}')
        WHERE "{c['current']}" AND "{c['date']}"::DATE >= DATE '{start}'""")
    con.execute(f"CREATE TABLE su AS SELECT * FROM read_csv_auto('{startups}', types={{'siren':'VARCHAR'}})")
    # Start-ups since bought by another group stop counting from the acquisition year
    # (data/navigator/acquired_startups.csv, from the phase46 register check).
    acq = os.path.join(NAV, 'acquired_startups.csv')
    con.execute(f"CREATE TABLE acq AS SELECT * FROM read_csv_auto('{acq}', types={{'siren':'VARCHAR'}})")
    con.execute("""CREATE TABLE m AS SELECT d.*, s.vc, s.ai FROM decp d JOIN su s USING (siren)
        WHERE NOT EXISTS (SELECT 1 FROM acq a WHERE a.siren = d.siren AND d.yr >= a.acquisition_year)""")
    rows = con.execute(f"""
        SELECT a.yr, a.n_all,
          (SELECT count(DISTINCT uid) FROM m WHERE yr=a.yr),
          (SELECT count(DISTINCT uid) FROM m WHERE yr=a.yr AND vc=1),
          (SELECT count(DISTINCT siren) FROM m WHERE yr=a.yr AND vc=1),
          (SELECT count(DISTINCT buyer_id) FROM m WHERE yr=a.yr AND vc=1),
          (SELECT count(DISTINCT uid) FROM m WHERE yr=a.yr AND vc=1 AND siren >= '800000000'),
          (SELECT count(DISTINCT uid) FROM m WHERE yr=a.yr AND ai=1),
          (SELECT count(DISTINCT siren) FROM m WHERE yr=a.yr AND ai=1),
          a.n_state,
          (SELECT count(DISTINCT uid) FROM m WHERE yr=a.yr AND vc=1 AND buyer_category='État')
        FROM (SELECT yr, count(DISTINCT uid) n_all, count(DISTINCT uid) FILTER (WHERE buyer_category='État') n_state
              FROM decp GROUP BY yr) a ORDER BY a.yr""").fetchall()
    os.makedirs(out, exist_ok=True)
    json.dump([list(r) for r in rows], open(os.path.join(out, 'startup_contracts_by_year.json'), 'w'))
    con.execute(f"""COPY (SELECT yr notif_year, uid, holder, siren, buyer, buyer_category, subject,
        amount amount_eur, amount_flag, vc venture_backed, ai ai_tagged FROM m ORDER BY yr, holder, uid)
        TO '{os.path.join(out, 'public_contracts_won_by_navigator_startups.csv')}' (HEADER, DELIMITER ',')""")
    con.execute(f"""COPY (SELECT DISTINCT siren, vc, ai FROM m ORDER BY siren)
        TO '{os.path.join(out, 'startup_contract_holders_flags.csv')}' (HEADER, DELIMITER ',')""")
    print('wrote', out, len(rows), 'years')


def page_numbers(proc=PROC, nav=NAV, first=2019, last=2026):
    by = {r[0]: dict(zip(YEAR_COLS, r)) for r in json.load(open(os.path.join(proc, 'startup_contracts_by_year.json')))}
    rows = list(csv.DictReader(open(os.path.join(proc, 'public_contracts_won_by_navigator_startups.csv'))))
    flags = list(csv.DictReader(open(os.path.join(proc, 'startup_contract_holders_flags.csv'))))
    navc = json.load(open(os.path.join(nav, 'navigator_counts.json')))
    years = []
    for y in range(first, last + 1):
        b = by[y]
        years.append({'label': '2026 to date' if y == last else str(y),
                      'value': round(100 * b['vc_contracts'] / b['all_contracts'], 2),
                      'n': b['vc_contracts'], 'all': b['all_contracts'], 'firms': b['vc_firms'], 'buyers': b['vc_buyers']})
    su = {'years': years, 'c2022': by[2022]['vc_contracts'], 'c2025': by[2025]['vc_contracts']}

    def uids_by_holder(cond):
        d = collections.defaultdict(set)
        for r in rows:
            if r['venture_backed'] == '1' and cond(int(r['notif_year'])):
                d[(r['siren'], r['holder'])].add(r['uid'])
        return d
    top25 = uids_by_holder(lambda y: y == 2025)
    since22 = uids_by_holder(lambda y: y >= 2022)
    by_siren = collections.defaultdict(set)
    names = collections.defaultdict(collections.Counter)
    for (s, h), u in since22.items():
        by_siren[s] |= u
        names[s][h] += len(u)
    top5_since22 = [names[s].most_common(1)[0][0] for s, _ in sorted(by_siren.items(), key=lambda kv: -len(kv[1]))[:5]]
    t25 = collections.defaultdict(set)
    for (s, _), u in top25.items():
        t25[s] |= u
    # share of venture-backed contracts (all years) priced under €100,000, excluding flagged or missing amounts
    amt = {}
    for r in rows:
        if r['venture_backed'] == '1':
            amt.setdefault(r['uid'], r)
    priced = [float(r['amount_eur']) for r in amt.values()
              if not r['amount_flag'] and r['amount_eur'] and float(r['amount_eur']) > 0]
    text = {
        'lt100k': round(100 * sum(a < 100000 for a in priced) / len(priced)),
        'vc_growth': round(100 * (by[2025]['vc_contracts'] / by[2022]['vc_contracts'] - 1)),
        'all_growth': round(100 * (by[2025]['all_contracts'] / by[2022]['all_contracts'] - 1)),
        'share2022': f"{years[2022 - first]['value']:.2f}", 'share2025': f"{years[2025 - first]['value']:.2f}",
        'firms2022': by[2022]['vc_firms'], 'firms2025': by[2025]['vc_firms'],
        'top10_2025': sum(sorted((len(u) for u in t25.values()), reverse=True)[:10]),
        'c2025': f"{by[2025]['vc_contracts']:,}",
        'state2022': by[2022]['state_vc_contracts'], 'state2025': by[2025]['state_vc_contracts'],
        'holders': f"{len(flags):,}", 'holders_vc': f"{sum(f['vc'] == '1' for f in flags):,}",
        'top5_since2022': top5_since22,
    }
    navt = {'with_siren': f"{navc['startups_with_siren']:,}",
            'no_siren_about': f"{int(round(navc['startups_without_siren'] / 50.0) * 50):,}"}
    return su, text, navt


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    j = sub.add_parser('join')
    j.add_argument('--decp', required=True)
    j.add_argument('--startups', default=os.path.join(NAV, 'navigator_startups.csv'))
    j.add_argument('--out', default=PROC)
    a = ap.parse_args()
    if a.cmd == 'join':
        join(a.decp, a.startups, a.out)
