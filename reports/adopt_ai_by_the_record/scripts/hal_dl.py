# Ported from the handoff of 29 November 2026 (see ../HANDOFF.md). Only file paths were changed.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get('ADOPT_WORK', os.path.join(HERE, '..', 'work'))   # raw downloads, not committed
LAB = os.path.join(HERE, '..', 'data', 'lab')                            # outputs read by build.py
import json, sys, time, urllib.parse, urllib.request, os
AI='domainAllCode_s:(info.info-ai OR info.info-lg OR info.info-cv OR info.info-cl OR info.info-ne OR stat.ml)'
fl='docid,halId_s,producedDateY_i,docType_s,title_s,structName_s,structId_i,structType_s,structCountry_s,instStructName_s,anrProjectReference_s,anrProjectAcronym_s,europeanProjectAcronym_s,funding_s,domainAllCode_s,journalTitle_s,conferenceTitle_s'
os.makedirs(os.path.join(WORK, 'hal'), exist_ok=True)  # work/ is git-ignored, so create it on a fresh checkout
out=open(os.path.join(WORK, 'hal', 'ai_docs.jsonl'),'a')
state=os.path.join(WORK, 'hal', 'cursor.txt')
cur=open(state).read().strip() if os.path.exists(state) else '*'
n=0
while True:
    p=[('q','*:*'),('fq',AI),('fq','producedDateY_i:[2016 TO 2026]'),('rows','1500'),('sort','docid asc'),('cursorMark',cur),('fl',fl)]
    url='https://api.archives-ouvertes.fr/search/?'+urllib.parse.urlencode(p)
    for a in range(8):
        try:
            d=json.load(urllib.request.urlopen(url,timeout=120)); break
        except Exception as e:
            time.sleep(3)
    else:
        print('fail',cur); sys.exit(1)
    docs=d['response']['docs']
    for x in docs: out.write(json.dumps(x,ensure_ascii=False)+'\n')
    out.flush(); n+=len(docs)
    nxt=d['nextCursorMark']
    open(state,'w').write(nxt)
    if nxt==cur or not docs: break
    cur=nxt
print('done',n)
