# Ported from the handoff of 29 November 2026 (see ../HANDOFF.md). Only file paths were changed.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get('ADOPT_WORK', os.path.join(HERE, '..', 'work'))   # raw downloads, not committed
LAB = os.path.join(HERE, '..', 'data', 'lab')                            # outputs read by build.py
import json,collections,re,csv
docs=[json.loads(l) for l in open(os.path.join(WORK, 'hal', 'ai_docs.jsonl'))]
G={
'Thales':r"\bthal[eè]s\b|theresis",'Orange':r"^orange\b|orange labs|orange innovation|france t[ée]l[ée]com",
'EDF':r"\bedf\b|[ée]lectricit[ée] de france",'Criteo':r"criteo",'Valeo':r"\bvaleo",
'Meta (Facebook)':r"facebook|meta ai|at meta\b|meta platforms|^meta\b",'Google / DeepMind':r"google|deepmind",
'Microsoft':r"microsoft",'IBM':r"\bibm\b",'Huawei':r"huawei",'Naver Labs':r"\bnaver",
'Renault':r"\brenault\b|\bampere\b",'Stellantis (PSA)':r"stellantis|peugeot|\bpsa\b|citro[eë]n",
'Airbus':r"airbus|astrium|\beads\b",'Safran':r"\bsafran\b",'Naval Group':r"naval group|\bdcns\b",
'Technicolor / InterDigital':r"technicolor|interdigital",'Nokia (Bell Labs)':r"nokia|alcatel",
'TotalEnergies':r"totalenergies|^total\b|total s\.?a\b|total e&p",'Atos / Bull / Eviden':r"\batos\b|\beviden\b|^bull\b|bull sas",
'Michelin':r"michelin",'Capgemini / Altran':r"capgemini|altran|sogeti",'SNCF':r"\bsncf\b",
'RTE':r"r[ée]seau de transport d'[ée]lectricit[ée]|^rte\b",'BNP Paribas':r"\bbnp",'Société Générale':r"soci[ée]t[ée] g[ée]n[ée]rale",
'Crédit Agricole':r"cr[ée]dit agricole",'AXA':r"^axa\b(?!\s+re[a]?search fund)|\baxa (group|france|sa|climate)",'BPCE / Natixis':r"\bbpce\b|natixis",
'STMicroelectronics':r"stmicro",'Schneider Electric':r"schneider elec","L'Oréal":r"l'?or[ée]al\b",'Sanofi':r"sanofi",'Servier':r"\bservier\b",
'Saint-Gobain':r"saint-gobain",'Dassault (Aviation + Systèmes)':r"dassault",'Ubisoft':r"ubisoft",'Deezer':r"deezer",'Idemia':r"idemia|morpho\b|safran identity",
'Amadeus':r"^amadeus",'Veolia':r"veolia",'Suez':r"^suez\b",'Engie':r"\bengie\b|gdf suez",'Air Liquide':r"air liquide",'Enedis':r"enedis",
'Berger-Levrault':r"berger-levrault",'Linagora':r"linagora",'Hugging Face':r"hugging ?face",'Mistral AI':r"mistral ai",'Owkin':r"owkin",
'Nvidia':r"nvidia",'Amazon':r"\bamazon\b",'Apple':r"\bapple\b",'Samsung':r"samsung",'Sony':r"\bsony\b",'Siemens':r"siemens",'Bosch':r"\bbosch\b",
'Toyota':r"toyota",'Intel':r"\bintel\b",'Adobe':r"adobe",'SoftBank Robotics / Aldebaran':r"softbank|aldebaran",'GE Healthcare':r"general electric|ge healthcare|ge medical",
'Philips':r"philips",'Systran':r"systran",'Qwant':r"qwant",'Kayrros':r"kayrros",'InstaDeep':r"instadeep",'Preligens':r"preligens|earthcube",
'Artefact':r"^artefact\b",'Dataiku':r"dataiku",'LightOn':r"lighton",'Therapixel':r"therapixel",'Sopra Steria':r"sopra",'Orano / Framatome':r"orano|framatome|areva",
'MBDA':r"\bmbda\b",'Continental':r"continental auto",'NEC':r"\bnec\b",'NTT':r"\bntt\b",'Mitsubishi Electric':r"mitsubishi",'Kyutai':r"kyutai",'H Company':r"^h company|\bh\.? company",
}
R={k:re.compile(v,re.I) for k,v in G.items()}
names=collections.Counter(); cache={}
def groups(n):
    if n not in cache: cache[n]=[k for k,r in R.items() if r.search(n)]
    return cache[n]
by=collections.defaultdict(lambda: collections.Counter()); tot=collections.Counter(); anyc=collections.Counter()
matched=collections.defaultdict(collections.Counter); rows=[]; pub=collections.defaultdict(collections.Counter)
PUB={'Inria':r"institut national de recherche en informatique|\binria\b",'CNRS':r"centre national de la recherche scientifique|\bcnrs\b",'CEA':r"commissariat à l'énergie",'Université Paris-Saclay':r"paris-saclay",'Sorbonne Université':r"sorbonne universit",'ENS Paris / PSL':r"normale supérieure - paris|\bpsl\b",'Institut Polytechnique de Paris':r"polytechnique de paris|école polytechnique$|télécom paris|ensta paris",'Université Grenoble Alpes':r"grenoble alpes",'IMT Atlantique':r"imt atlantique",'CentraleSupélec':r"centralesup"}
PR={k:re.compile(v,re.I) for k,v in PUB.items()}
for d in docs:
    y=d.get('producedDateY_i'); tot[y]+=1
    gs=set()
    for n in set(d.get('structName_s',[])):
        for g in groups(n): gs.add(g); matched[g][n]+=1
    if gs:
        anyc[y]+=1
        ps={k for k,r in PR.items() if any(r.search(n) for n in d.get('structName_s',[]))}
        for g in gs:
            by[g][y]+=1
            for p in ps: pub[g][p]+=1
        rows.append((d['halId_s'],y,d.get('docType_s'),'; '.join(sorted(gs)),(d.get('title_s') or [''])[0],'; '.join(d.get('anrProjectReference_s',[]) or []),'; '.join(d.get('europeanProjectAcronym_s',[]) or [])))
json.dump({'tot':tot,'any':anyc,'by':{k:dict(v) for k,v in by.items()},'matched':{k:v.most_common(12) for k,v in matched.items()},'pub':{k:dict(v) for k,v in pub.items()}},open(os.path.join(LAB, 'hal_company_counts.json'),'w'),ensure_ascii=False)
w=csv.writer(open(os.path.join(LAB, 'hal_ai_publications_with_companies.csv'),'w',newline='')); w.writerow(['hal_id','year','doc_type','companies','title','anr_refs','eu_projects']); w.writerows(rows)
print('year total with_company share')
for y in sorted(tot): print(y,tot[y],anyc[y],round(100*anyc[y]/tot[y],1))
print()
rank=sorted(by.items(),key=lambda kv:-sum(kv[1].values()))
print('group | all 2016-26 | 2016-20 | 2021-25 | 2026 | top public partners')
for g,c in rank[:45]:
    a=sum(c.values()); p1=sum(c[y] for y in range(2016,2021)); p2=sum(c[y] for y in range(2021,2026))
    tp=', '.join(f"{k} {v}" for k,v in sorted(pub[g].items(),key=lambda kv:-kv[1])[:3])
    print(f"{g} | {a} | {p1} | {p2} | {c[2026]} | {tp}")
print([ (g,sum(c.values())) for g,c in rank[45:]])
print('ANR-acknowledging docs among company docs:',sum(1 for r in rows if r[5]),len(rows))
