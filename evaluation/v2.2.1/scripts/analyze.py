import json,sys,os,random
from collections import defaultdict
E=sys.argv[1]; graders=sys.argv[2].split(",")
idmap=json.load(open(E+"/id-map.json")); cases=json.load(open(E+"/cases.json",encoding="utf-8"))
def v(g,rid):
    p=f"{E}/grades-{g}/{rid}.json"
    return [x["verdict"]=="PASS" for x in json.load(open(p,encoding="utf-8"))["results"]] if os.path.exists(p) else None
rows=[]
for rid,m in idmap.items():
    vs={g:v(g,rid) for g in graders}
    if any(x is None for x in vs.values()): continue
    cons=[all(vs[g][i] for g in graders) for i in range(len(vs[graders[0]]))]
    rows.append(dict(rid=rid,**m,set=cases[m["case"]]["set"],cons=cons,**{g:vs[g] for g in graders}))
print("graded runs",len(rows))
for key in graders+["cons"]:
    print(f"\n== verdict source: {key}")
    for st in ("targeted","held-out","all"):
        line=[]
        for cfg in ("new","old","none"):
            R=[r for r in rows if r["config"]==cfg and (st=="all" or r["set"]==st)]
            p=sum(sum(r[key]) for r in R); n=sum(len(r[key]) for r in R)
            line.append(f"{cfg} {p}/{n}")
        print(f"  {st:9s}", " | ".join(line))
# per case consensus table
print("\nper case (consensus, sum over 3 reps): case new old none")
for cid in cases:
    out=[]
    for cfg in ("new","old","none"):
        R=[r for r in rows if r["case"]==cid and r["config"]==cfg]
        out.append(f"{sum(sum(r['cons']) for r in R)}/{sum(len(r['cons']) for r in R)}")
    fails=sorted({i for r in rows if r["case"]==cid and r["config"]=="new" for i,x in enumerate(r["cons"]) if not x})
    print(" ",cid,*out,"new-fails:",fails)
# agreement
if len(graders)==2:
    a=b=agree=0; pa=pb=0; n=0
    for r in rows:
        for x,y in zip(r[graders[0]],r[graders[1]]):
            n+=1; agree+=x==y; pa+=x; pb+=y
    po=agree/n; pe=(pa/n)*(pb/n)+(1-pa/n)*(1-pb/n); k=(po-pe)/(1-pe) if pe<1 else 1
    print(f"\nagreement {agree}/{n} = {po:.3f}, Cohen kappa {k:.3f}")
# cluster bootstrap by case on consensus pass rate differences
def rate(cids,cfg,st):
    p=n=0
    for c in cids:
        for r in rows:
            if r["case"]==c and r["config"]==cfg: p+=sum(r["cons"]); n+=len(r["cons"])
    return p/n if n else 0
random.seed(7)
for st in ("targeted","held-out","all"):
    cids=[c for c in cases if st=="all" or cases[c]["set"]==st]
    for other in ("old","none"):
        d=[]
        for _ in range(10000):
            s=[random.choice(cids) for _ in cids]; d.append(rate(s,"new",st)-rate(s,other,st))
        d.sort(); obs=rate(cids,"new",st)-rate(cids,other,st)
        print(f"{st:9s} new-{other}: {obs:+.3f}  95% CI [{d[249]:+.3f}, {d[9749]:+.3f}]")
