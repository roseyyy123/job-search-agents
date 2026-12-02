import json,sys,re,requests,concurrent.futures as cf,time,collections
import os
# Usage: python3 wd.py CC-MAIN-...slugs.json [more.slugs.json]
# WD_SEARCH_TEXT sets the search used to pick each tenant's best site and to
# count hits. The default is "program manager".
SEARCH=os.environ.get("WD_SEARCH_TEXT") or "program manager"
c=set()
for f in sys.argv[1:]:
    c|=set(json.load(open(f))['workday'])
cand=[]
for t in c:
    ten,pod,site=t.split('/')
    if site.lower() in ('robots','en','es','fr','de','ja','zh','pt','it','nl','search','login','jobs_json') or re.fullmatch(r'[a-z]{2}(-[a-z]{2})?',site.lower()): continue
    cand.append((ten,pod,site))
def v(t):
    ten,pod,site=t
    try:
        r=requests.post(f"https://{ten}.{pod}.myworkdayjobs.com/wday/cxs/{ten}/{site}/jobs",json={"limit":1,"offset":0,"searchText":SEARCH,"appliedFacets":{}},headers={"Content-Type":"application/json","Accept":"application/json","User-Agent":"Mozilla/5.0"},timeout=20)
        if r.status_code!=200: return None
        d=r.json(); return {"tenant":ten,"pod":pod,"site":site,"pm_total":d.get("total",0)}
    except Exception: return None
out=[]
with cf.ThreadPoolExecutor(16) as ex:
    for r in ex.map(v,cand):
        if r: out.append(r)
# one site per tenant: the one with most PM postings
best={}
for o in out:
    if o['tenant'] not in best or o['pm_total']>best[o['tenant']]['pm_total']: best[o['tenant']]=o
json.dump(list(best.values()),open('wd_validated.json','w'))
print('candidates',len(cand),'valid sites',len(out),'tenants',len(best),'tenants with search hits',sum(1 for o in best.values() if o['pm_total']>0))
