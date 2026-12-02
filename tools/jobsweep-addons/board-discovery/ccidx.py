# Usage: python3 ccidx.py CC-MAIN-2026-43
# Pulls Greenhouse, Lever, Ashby and Workday board names from one Common Crawl
# index and writes <crawl>.slugs.json. Needs curl. Downloads the crawl's
# cluster.idx once, then fetches only the index blocks it needs.
import time,sys,re,json,zlib,urllib.request,os
crawl=sys.argv[1]
base=f"https://data.commoncrawl.org/cc-index/collections/{crawl}/indexes/"
if not os.path.exists(f"{crawl}.cluster.idx"):
    urllib.request.urlretrieve(base+"cluster.idx",f"{crawl}.cluster.idx")
prefixes={"io,greenhouse,boards)/":"gh","io,greenhouse,job-boards)/":"gh","co,lever,jobs)/":"lever","com,ashbyhq,jobs)/":"ashby",
          "com,myworkdayjobs,":"wd"}
lines=open(f"{crawl}.cluster.idx").read().splitlines()
# each line: "<surt> <ts>\t<cdxfile>\t<offset>\t<length>\t<seq>"
keys=[l.split('\t')[0].split(' ')[0] for l in lines]
need=set()
for p in prefixes:
    for i,k in enumerate(keys):
        nk=keys[i+1] if i+1<len(keys) else ''
        # block i covers keys from k up to next block's first key
        if (k<=p or k.startswith(p)) and (nk>p or nk.startswith(p)) and (k.startswith(p) or nk.startswith(p) or k<=p<nk):
            need.add(i)
print(len(need),'blocks',file=sys.stderr)
res={v:set() for v in set(prefixes.values())}; wd=set()
for i in sorted(need):
    _,f,off,ln,_=lines[i].split('\t')
    import subprocess
    for a in range(8):
        r=subprocess.run(["curl","-sS","--fail","-r",f"{off}-{int(off)+int(ln)-1}",base+f],capture_output=True)
        if r.returncode==0: break
        time.sleep(10*(a+1))
    raw=r.stdout; time.sleep(3)
    if raw[:2]!=b'\x1f\x8b': print('bad block',i,raw[:80],file=sys.stderr); continue
    data=zlib.decompress(raw,16+zlib.MAX_WBITS).decode('utf-8','replace')
    for row in data.splitlines():
        surt=row.split(' ')[0]
        for p,t in prefixes.items():
            if surt.startswith(p):
                if t=='wd':
                    m=re.search(r'"url": "https?://([a-z0-9-]+)\.(wd\d+)\.myworkdayjobs\.com/(?:[a-z]{2}-[A-Z]{2}/)?([A-Za-z0-9_\-]+)',row)
                    if m: wd.add(m.groups())
                else:
                    m=re.match(re.escape(p)+r'([a-z0-9_.\-]+)',surt)
                    if m: res[t].add(m.group(1))
out={k:sorted(v) for k,v in res.items() if k!='wd'}; out['workday']=sorted(['/'.join(x) for x in wd])
json.dump(out,open(f"{crawl}.slugs.json","w"))
print({k:len(v) for k,v in out.items()},file=sys.stderr)
