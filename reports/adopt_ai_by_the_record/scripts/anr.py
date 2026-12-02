# Ported from the handoff of 29 November 2026 (see ../HANDOFF.md). Only file paths were changed.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get('ADOPT_WORK', os.path.join(HERE, '..', 'work'))   # raw downloads, not committed
LAB = os.path.join(HERE, '..', 'data', 'lab')                            # outputs read by build.py
import csv,collections,json,re
csv.field_size_limit(10**9)
def load(f): return list(csv.DictReader(open(os.path.join(WORK, 'anr', f),encoding='utf-8-sig'),delimiter=';'))
def fl(x):
    try: return float(x)
    except: return 0.0
ai=load('projets-intelligence-artificielle.csv'); pp=load('plan-action-partenaires-finances.csv'); pj=load('plan-action-projets-finances.csv')
fp=load('ods_france2030-partenaires.csv'); fj=load('ods_france2030-projets.csv')
# A "company" partner is one whose managing institution the ANR classes as a small or medium (PME),
# intermediate-sized (ETI) or large (GE) enterprise AND that has a positive award. Changed on 2 December 2026
# after an outside review: the handoff also counted "Divers privé" (technical centres such as CETIM) and
# partners with EUR 0 recorded, which made "a company receiving money" inaccurate.
CO={'PME (petite et moyenne entreprise)','ETI (Entreprise de taille intermédiaire)','GE (Grande entreprise)'}
def isco(r): return r['categorie_tutelle_gestionnaire'] in CO and fl(r['aide_allouee_partenaire'])>0
aicodes={r['code_projet'] for r in ai}
ppc={r['code_projet_anr'] for r in pp}; fpc={r['eotp_projet'] for r in fp}
pa=[r for r in ai if r['source']=="Plan d'action"]; f2=[r for r in ai if r['source']!="Plan d'action"]
print('AI list:',len(ai),'PA',len(pa),'matched in partners',sum(r['code_projet'] in ppc for r in pa),'| F2030',len(f2),'matched',sum(r['code_projet'] in fpc or r['code_projet'].replace('ANR-','') in fpc for r in f2))
print('sample F2030 codes',[r['code_projet'] for r in f2[:4]],list(fpc)[:3])
print('AI aid total PA M€',round(sum(fl(r['aide_allouee']) for r in pa)/1e6,1),'F2030 M€',round(sum(fl(r['aide_allouee']) for r in f2)/1e6,1))
# ---- Plan d'action: all vs AI
byproj=collections.defaultdict(list)
for r in pp: byproj[r['code_projet_anr']].append(r)
def stats(codes,label):
    out=collections.defaultdict(lambda:[0,0,0.0,0.0,0])
    for c in codes:
        rs=byproj.get(c)
        if not rs: continue
        y=int(float(rs[0]['edition'])); o=out[y]; o[0]+=1
        co=[r for r in rs if isco(r)]
        if co: o[1]+=1
        o[2]+=sum(fl(r['aide_allouee_partenaire']) for r in rs); o[3]+=sum(fl(r['aide_allouee_partenaire']) for r in co); o[4]+=len(co)
    print(label); print('year projects with_company % aid_M€ company_aid_M€ %')
    T=[0,0,0.0,0.0]
    for y in sorted(out):
        o=out[y]; print(y,o[0],o[1],round(100*o[1]/o[0],1),round(o[2]/1e6,1),round(o[3]/1e6,2),round(100*o[3]/o[2],1) if o[2] else '-')
        for i in range(4): T[i]+=o[i]
    print('TOTAL',T[0],T[1],round(100*T[1]/T[0],1),round(T[2]/1e6,1),round(T[3]/1e6,1),round(100*T[3]/T[2],1))
    return {y:o for y,o in out.items()}
A=stats(set(byproj),'ALL ANR Plan d\'action 2014-2025')
B=stats({r['code_projet'] for r in pa},'ANR AI list (Plan d\'action part)')
ce23={r['code_projet_anr'] for r in pj if r['acronyme_appel_a_projet']=='CE23'}
print(collections.Counter(r['intitule_du_comite'] for r in pj if r['acronyme_appel_a_projet']=='CE23').most_common(4))
C=stats(ce23,'AAPG committee CE23')
# top companies in AI list
tc=collections.defaultdict(lambda:[set(),0.0,''])
for r in pa:
    for p in byproj.get(r['code_projet'],[]):
        if isco(p):
            n=p['nom_tutelle_gestionnaire'].strip().upper(); t=tc[n]; t[0].add(r['code_projet']); t[1]+=fl(p['aide_allouee_partenaire']); t[2]=p['categorie_tutelle_gestionnaire'][:3]
print('distinct companies in AI PA projects',len(tc), collections.Counter(v[2] for v in tc.values()))
for n,v in sorted(tc.items(),key=lambda kv:(-len(kv[1][0]),-kv[1][1]))[:45]: print(len(v[0]),round(v[1]/1e3),'k€',v[2],n)
# instruments among AI w/ companies
print(collections.Counter(r['instrument_financement'] for r in pa if any(isco(p) for p in byproj.get(r['code_projet'],[]))).most_common(8))
print('own funds companies', collections.Counter((p['partenaire_sur_fonds_propres'],p['beneficiaireanr']) for r in pa for p in byproj.get(r['code_projet'],[]) if isco(p)))
json.dump({'all':A,'ai':B,'ce23':C},open(os.path.join(LAB, 'anr_company_share.json'),'w'))
