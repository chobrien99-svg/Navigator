import csv, json, os, random, re, html, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extract
OUT='/home/user/Navigator/data/inpi_ai_patents'
apps=[a for a in csv.DictReader(open(OUT+'/applications.csv')) if a['collection']=='FR' and a['wide']=='1' and a['core']=='0' and a['has_french_applicant']=='1' and a['filing_year']<='2024']
print('wide-only French FR applications 2016-2024:', len(apps))
random.seed(50); pick=random.sample(apps,50)
d=OUT+'/raw/FR/notices_sample_wideonly'; os.makedirs(d,exist_ok=True)
extract.login()
rows=[]
for a in pick:
    f=f"{d}/{a['document_id']}.xml"
    if not os.path.exists(f):
        code,text=extract.call('GET',f"/services/apidiffusion/api/brevets/notice/{a['document_id']}",accept='application/xml')
        open(f,'w').write(text)
    x=open(f).read()
    t=re.search(r'<invention-title[^>]*lang="fr"[^>]*>(.*?)</invention-title>',x,re.S) or re.search(r'<invention-title[^>]*>(.*?)</invention-title>',x,re.S)
    ab=re.search(r'<abstract[^>]*>(.*?)</abstract>',x,re.S)
    cl=lambda s:' '.join(html.unescape(re.sub(r'<[^>]+>',' ',s or '')).split())
    rows.append({'document_id':a['document_id'],'filing_year':a['filing_year'],'ipc_codes':a['ipc_codes'],'title':cl(t.group(1) if t else a['title']),'abstract':cl(ab.group(1) if ab else '')[:900]})
json.dump(rows,open(OUT+'/raw/FR/sample_wideonly_50.json','w'),ensure_ascii=False,indent=1)
print('done', len(rows), 'calls', extract.state['calls'], 'remaining', extract.state['remaining'])
