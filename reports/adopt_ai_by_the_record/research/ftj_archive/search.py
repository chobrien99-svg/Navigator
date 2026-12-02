import json,re,collections,sys
P=json.load(open('posts.json'))
TERMS={
 'je_choisis':r"je choisis la french tech",
 'tibi':r"\btibi\b",
 'cvc':r"corporate venture|\bCVCs?\b|corporate VC",
 'open_innov':r"open innovation",
 'large_groups':r"large (?:corporates|companies|groups|accounts)|big corporates|grands (?:groupes|comptes)|CAC ?40|SBF ?120",
 'procurement':r"public procurement|commande publique|public (?:buyers|purchasing|contracts)",
 'startup_buy':r"(?:buy|purchas\w+|procure\w*|customers?|contracts?|clients?) (?:from|with|of) (?:french )?start-?ups",
 'pacte_ia':r"\bAI pact\b|pacte ia|adopt ?ai|osez l'?ia",
 'france2030':r"france 2030",
 'cir':r"research tax credit|cr[eé]dit d'imp[oô]t recherche|\bCIR\b|\bJEI\b",
}
GOV=r"government|minist(?:er|ry)|élysée|elysee|macron|state secretary|secr[eé]taire d'[ée]tat|bercy|mission french tech|la french tech mission|clara chappaz|jean-no[eë]l barrot|c[ée]dric o\b|marina ferrari|anne le h[ée]nanff|bpifrance"
rows=[]
for p in P:
    t=(p.get('title') or '')+'\n'+(p.get('plaintext') or '')
    c={k:len(re.findall(v,t,re.I)) for k,v in TERMS.items()}
    g=len(re.findall(GOV,t,re.I))
    # paragraphs combining a gov term with a corporate/startup-collab term
    co=0
    for para in re.split(r'\n+',t):
        if re.search(GOV,para,re.I) and re.search('|'.join([TERMS[k] for k in ['je_choisis','tibi','cvc','open_innov','large_groups','procurement','startup_buy','pacte_ia']]),para,re.I): co+=1
    score=co*3+c['je_choisis']*5+c['tibi']*2+c['cvc']+c['open_innov']+c['procurement']+c['startup_buy']*2+c['pacte_ia']
    rows.append(dict(score=score,co=co,gov=g,d=p['published_at'][:10],title=p['title'],url=p['url'],vis=p['visibility'],tags=[x['name'] for x in p['tags']],**c))
rows.sort(key=lambda r:-r['score'])
json.dump(rows,open('scores.json','w'),ensure_ascii=False)
tot=collections.Counter()
for r in rows:
    for k in TERMS: tot[k]+= r[k]>0
print('posts mentioning:',dict(tot))
print('score>=6:',sum(r['score']>=6 for r in rows),' co>=1:',sum(r['co']>=1 for r in rows))
for r in rows[:70]:
    print(r['score'],r['co'],r['d'],r['vis'][:3],'|',r['title'][:95],'|',{k:r[k] for k in TERMS if r[k]})
