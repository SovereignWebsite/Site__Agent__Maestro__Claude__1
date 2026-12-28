import json,subprocess,sys,re,datetime as D,collections
from concurrent.futures import ThreadPoolExecutor as P
H=int(sys.argv[1]) if len(sys.argv)>1 else 13
now=D.datetime.now(D.timezone.utc); since=(now-D.timedelta(hours=H)).strftime('%Y-%m-%dT%H:%M:%SZ')
def api(u):
    r=subprocess.run(['gh','api',u],capture_output=True,text=True,timeout=50)
    return json.loads(r.stdout) if r.returncode==0 else (print('ERR',u,r.stderr[:150]) or [])
def pages(u,n=4):
    o=[]
    for p in range(1,n+1):
        x=api(f'{u}&per_page=100&page={p}'); o+=x
        if len(x)<100: break
    return o
I='repos/SovereignWebsite/Issues__Send'; W='repos/SGit-AI/SGit-AI__Website__Send'
with P(5) as ex:
    c,cw,pi,pw,rd=[f.result() for f in (ex.submit(pages,f'{I}/issues/comments?since={since}&sort=created&direction=desc'),ex.submit(pages,f'{W}/issues/comments?since={since}&sort=created&direction=desc'),ex.submit(pages,f'{I}/pulls?state=open'),ex.submit(pages,f'{W}/pulls?state=open'),ex.submit(pages,f'{I}/issues?state=open&labels=ready'))]
A=re.compile(r'\b((?:cl|cg)-\d+)\.([a-z][a-z.-]*[a-z])'); acc=collections.defaultdict(lambda:[0,set(),'',set()]); un=0; bq=[]
for x in c+cw:
    m=A.search(x['body'][:400]); n=x['issue_url'].split('/')[-1]
    if not m: un+=1
    else:
        a=acc[m[1]]; a[0]+=1; a[1].add(n); a[2]=max(a[2],x['created_at']); a[3].add(m[2])
    if 'blocking question' in x['body'].lower()[:600]: bq.append((x['created_at'],n,m and m[0],x['body'][:160].replace('\n',' ')))
print('since',since,'comments',len(c),len(cw),'without a name',un)
for k,a in sorted(acc.items()): print(k,'comments',a[0],'last',a[2],'issues',sorted(a[1],key=int)[-12:],'agents',sorted(a[3])[:8])
print('blocking questions',len(bq)); [print(' ',*b) for b in bq]
for nm,ps in(('Issues__Send',pi),('Website__Send',pw)):
    print(nm,'open PRs',len(ps)); [print('  #%d %s %s -> %s | %s'%(p['number'],p['created_at'],p['head']['ref'],p['base']['ref'],p['title'][:70])) for p in ps]
rd=[x for x in rd if 'pull_request' not in x]; print('ready',len(rd),'for Dinis',sum(1 for _ in pages(f'{I}/issues?state=open&labels=dinis:voice'))+sum(1 for _ in pages(f'{I}/issues?state=open&labels=dinis:computer')))
