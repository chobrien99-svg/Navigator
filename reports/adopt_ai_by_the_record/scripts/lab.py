"""Section 5, "In the lab": build D.lab from the HAL and ANR summaries.

Inputs (produced by hal_co.py and anr.py, see ../HANDOFF.md):
  data/lab/hal_company_counts.json   {tot, any, by, matched, pub}
  data/lab/anr_company_share.json    {all, ai, ce23}; each year -> [projects, with_company, aid, company_aid, n_company_partners]
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.join(HERE, '..', 'data', 'lab')


def lab_data(lab_dir=LAB, top_n=14):
    h = json.load(open(os.path.join(lab_dir, 'hal_company_counts.json')))
    a = json.load(open(os.path.join(lab_dir, 'anr_company_share.json')))
    years = sorted(h['tot'], key=int)
    lab = {
        'docs': sum(h['tot'].values()),
        'codocs': sum(h['any'].values()),
        'hal_years': [{'label': '2026 to date' if y == '2026' else y,
                       'value': round(100 * h['any'][y] / h['tot'][y], 1),
                       'co': h['any'][y], 'n': h['tot'][y]} for y in years],
    }
    rank = sorted(h['by'].items(), key=lambda kv: -sum(kv[1].values()))
    top = []
    for g, c in rank[:top_n]:
        top.append({
            'g': g,
            'p1': sum(c.get(str(y), 0) for y in range(2016, 2021)),
            'p2': sum(c.get(str(y), 0) for y in range(2021, 2026)),
            'all': sum(c.values()),
            'pub': ', '.join(k for k, v in sorted(h['pub'].get(g, {}).items(), key=lambda kv: -kv[1])[:3]),
        })
    lab['top'] = top
    lab['anr_years'] = [{'label': y, 'value': round(100 * o[1] / o[0], 1), 'co': o[1], 'n': o[0],
                         'aid': round(100 * o[3] / o[2], 1)} for y, o in sorted(a['all'].items())]
    t = [sum(o[i] for o in a['ai'].values()) for i in range(4)]
    lab['anr_ai'] = {'projects': t[0], 'with_co': t[1], 'aid': round(t[2] / 1e6, 1), 'co_aid': round(t[3] / 1e6, 1)}
    return lab
