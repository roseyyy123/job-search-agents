import json,sys,re,requests,concurrent.futures as cf,time
import os
# Usage: python3 validate.py CC-MAIN-...slugs.json [more.slugs.json]
# TITLE_PATTERN (a regex) sets which titles count as your field in the
# "with matching titles" tally. The default is technical program management.
src=sys.argv[1:]
gh,ash,lev=set(),set(),set()
for f in src:
    d=json.load(open(f)); gh|=set(d['gh']); ash|=set(d['ashby']); lev|=set(d['lever'])
for s in (gh,ash,lev): s.discard('robots.txt'); s.discard('embed')
PROG=re.compile(os.environ.get("TITLE_PATTERN") or r'(technical|engineering)?\s*(program|programme)\s*(management|manager)|\btpm\b|\btpgm\b|\bepm\b|head of program',re.I)
UA={"User-Agent":"Mozilla/5.0 jobsweep-slug-validator"}
def get(u):
    for a in range(3):
        try:
            r=requests.get(u,headers=UA,timeout=20)
            if r.status_code==429: time.sleep(5*(a+1)); continue
            return r
        except Exception: time.sleep(2)
    return None
def v(kind,slug):
  try:
    return _v(kind,slug)
  except Exception as e:
    return None
def _v(kind,slug):
    if kind=='greenhouse':
        r=get(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs")
        if not r or r.status_code!=200: return None
        js=r.json().get('jobs',[]); T=[(j.get('title',''),(j.get('location') or {}).get('name','')) for j in js]
        name=(js[0].get('company_name') if js else '') or ''
    elif kind=='ashby':
        r=get(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
        if not r or r.status_code!=200: return None
        js=r.json().get('jobs',[]); T=[(j.get('title',''),j.get('location','') or '') for j in js]; name=''
    else:
        r=get(f"https://api.lever.co/v0/postings/{slug}?mode=json")
        if not r or r.status_code!=200: return None
        js=r.json(); T=[(j.get('text',''),(j.get('categories') or {}).get('location','') or '') for j in js]; name=''
    us=sum(1 for t,l in T if re.search(r'CA|California|San Francisco|Remote|United States|USA|US\b|New York|Seattle|Los Angeles',str(l or '')))
    prog=sum(1 for t,l in T if PROG.search(str(t or '')))
    return {"ats":kind,"slug":slug,"name":name,"jobs":len(T),"us":us,"prog":prog}
tasks=[('greenhouse',s) for s in gh]+[('ashby',s) for s in ash]+[('lever',s) for s in lev]
out=[]
with cf.ThreadPoolExecutor(24) as ex:
    for r in ex.map(lambda t:v(*t),tasks):
        if r: out.append(r)
json.dump(out,open('validated.json','w'))
print('probed',len(tasks),'valid',len(out),'with jobs',sum(1 for o in out if o['jobs']>0),'with matching titles',sum(1 for o in out if o['prog']>0))
