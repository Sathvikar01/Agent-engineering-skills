import subprocess,sys,os,json,glob,re,random
from concurrent.futures import ThreadPoolExecutor
E,G=sys.argv[1],sys.argv[2]   # G = opus | gpt
idmap=json.load(open(E+"/id-map.json")); cases=json.load(open(E+"/cases.json",encoding="utf-8"))
os.makedirs(f"{E}/grades-{G}",exist_ok=True)
RULES="""You are a strict, blind grader. Grade the ANSWER against each EXPECTATION.
Rules: an expectation passes only when the answer meets it explicitly; implied, vague or partial coverage fails; every part of a multi-part expectation must be present. Do not reward length or style. For each verdict cite a short exact quote (max 200 chars) from the answer; for FAIL quote the closest text or say what is missing.
Return ONLY JSON: {"results":[{"expectation":0,"verdict":"PASS" or "FAIL","evidence":"..."}, ...]} with one entry per expectation, in order."""
def task(rid):
    out=f"{E}/grades-{G}/{rid}.json"
    if os.path.exists(out): return rid,"skip"
    c=cases[idmap[rid]["case"]]; ans=open(f"{E}/answers/{rid}.md",encoding="utf-8").read()
    exp="\n".join(f"{i}. {e}" for i,e in enumerate(c["expectations"]))
    prompt=f"{RULES}\n\nREQUEST:\n{c['prompt']}\n\nEXPECTATIONS:\n{exp}\n\nANSWER:\n<<<\n{ans}\n>>>\n"
    for _ in range(3):
        if G=="opus":
            r=subprocess.run(["claude","-p","--model","opus","--tools","","--setting-sources","","--no-session-persistence","--system-prompt","You grade answers. Output only JSON."],
                input=prompt,capture_output=True,text=True,encoding="utf-8",cwd=E,timeout=600); txt=r.stdout
        else:
            tmp=f"{E}/grades-{G}/{rid}.txt"
            r=subprocess.run(["codex","exec","--ephemeral","--skip-git-repo-check","-s","read-only","-c","project_doc_max_bytes=0","-o",tmp,"-"],
                input=prompt,capture_output=True,text=True,encoding="utf-8",cwd=E,timeout=900)
            txt=open(tmp,encoding="utf-8").read() if os.path.exists(tmp) else ""
            if "usage limit" in (r.stdout+r.stderr): return rid,"LIMIT"
        try:
            j=json.loads(txt[txt.find("{"):txt.rfind("}")+1]); res=j["results"]
            assert len(res)==len(c["expectations"]) and all(x["verdict"] in("PASS","FAIL") for x in res)
            json.dump(j,open(out,"w",encoding="utf-8"),indent=1,ensure_ascii=False); return rid,"ok"
        except Exception as e: err=str(e)
    return rid,"FAIL "+err
ids=sorted(idmap); random.shuffle(ids)
ids=[i for i in ids if os.path.exists(f"{E}/answers/{i}.md")]
with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 6) as ex: res=list(ex.map(task,ids))
from collections import Counter
print(G,Counter(r[1][:5] for r in res),[r for r in res if r[1] not in("ok","skip")][:5])
