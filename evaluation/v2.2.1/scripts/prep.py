import json,subprocess,random,re,os,sys
E=sys.argv[1]
codes={"agent-evals":"ev","agent-development-workflow":"wf","agent-architecture":"ar","agent-guardrails":"gr","tool-design":"td","evidence-provenance":"pv","agent-testing":"te","agent-cost-and-latency":"cl","prompt-engineering":"pe"}
t=json.load(open("evaluation/v2.2/cases.json",encoding="utf-8"))
h=json.load(open(E+"/heldout.json",encoding="utf-8"))
cases={}
for k,v in t.items(): cases["t-"+k]={"set":"targeted","skill":v["skill"],"prompt":v["prompt"],"expectations":v["expectations"]}
for s,v in h.items(): cases["h-"+codes[s]]={"set":"held-out","skill":s,"prompt":v["prompt"],"expectations":v["expectations"]}
def skilltext(rev,s):
    files=subprocess.run(["git","ls-tree","-r","--name-only",rev,s],capture_output=True,text=True).stdout.split() if rev else \
          [os.path.join(dp,f).replace("\\","/") for dp,_,fs in os.walk(s) for f in fs]
    files=sorted(f for f in files if "/evals/" not in f and f.endswith(".md"))
    files.sort(key=lambda f: 0 if f.endswith("SKILL.md") else 1)
    out=[]
    for f in files:
        d=subprocess.run(["git","show",f"{rev}:{f}"],capture_output=True).stdout.decode() if rev else open(f,encoding="utf-8").read()
        d=d.replace("\r\n","\n")
        if f.endswith("SKILL.md"): d=re.sub(r"\n[ \t]*version:[^\n]*","",d,count=1)
        out.append(f"=== {f[len(s)+1:]} ===\n{d}")
    return "\n\n".join(out)
runs=[]
for cid,c in cases.items():
    for cfg in ("new","old","none"):
        for rep in (1,2,3): runs.append((cid,cfg,rep))
random.shuffle(runs)
os.makedirs(E+"/prompts",exist_ok=True); os.makedirs(E+"/answers",exist_ok=True)
idmap={}
for i,(cid,cfg,rep) in enumerate(runs,1):
    rid=f"a{i:03d}"; idmap[rid]={"case":cid,"config":cfg,"rep":rep}
    c=cases[cid]
    if cfg=="none": body=f"Request:\n{c['prompt']}\n"
    else:
        st=skilltext(None if cfg=="new" else "173e60f",c["skill"])
        body=f"Apply the following engineering guidance (a skill) to answer the request.\n\n<skill>\n{st}\n</skill>\n\nRequest:\n{c['prompt']}\n"
    open(f"{E}/prompts/{rid}.txt","w",encoding="utf-8").write(body)
json.dump(cases,open(E+"/cases.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
json.dump(idmap,open(E+"/id-map.json","w"),indent=1)
print(len(runs))
