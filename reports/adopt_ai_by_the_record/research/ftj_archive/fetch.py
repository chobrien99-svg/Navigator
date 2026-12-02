"""Read-only Ghost Admin API fetch: GET /posts only. Never prints the key."""
import os, json, time, hmac, hashlib, base64, urllib.request, urllib.parse, sys
def b64(b): return base64.urlsafe_b64encode(b).rstrip(b'=').decode()
kid, sec = os.environ['GHOST_ADMIN_API_KEY'].split(':')
def token():
    iat=int(time.time()); h={'alg':'HS256','typ':'JWT','kid':kid}; p={'iat':iat,'exp':iat+300,'aud':'/admin/'}
    m=b64(json.dumps(h).encode())+'.'+b64(json.dumps(p).encode())
    return m+'.'+b64(hmac.new(bytes.fromhex(sec),m.encode(),hashlib.sha256).digest())
base=os.environ['GHOST_ADMIN_URL'].rstrip('/')+'/ghost/api/admin/posts/'
out=[]; page=1
while True:
    q=urllib.parse.urlencode({'limit':100,'page':page,'filter':'status:published','formats':'plaintext','include':'tags,authors',
        'fields':'id,title,slug,url,published_at,excerpt,custom_excerpt,plaintext,visibility,feature_image'})
    r=urllib.request.Request(base+'?'+q,headers={'Authorization':'Ghost '+token(),'Accept-Version':'v5.0'},method='GET')
    d=json.load(urllib.request.urlopen(r,timeout=60))
    out+=d['posts']; pg=d['meta']['pagination']; print(page,pg['pages'],pg['total'],file=sys.stderr)
    if not pg['next']: break
    page=pg['next']
json.dump(out,open(sys.argv[1] if len(sys.argv)>1 else 'posts.json','w'),ensure_ascii=False)
print('posts',len(out))
