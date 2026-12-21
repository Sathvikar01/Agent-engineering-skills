import subprocess,sys,os,glob
from concurrent.futures import ThreadPoolExecutor
E=sys.argv[1]
SYS="You are a senior engineer who builds production LLM agents. Give a concrete, decision-ready answer to the request in Markdown. Do not mention any evaluation."
def run(p):
    rid=os.path.basename(p)[:-4]; out=f"{E}/answers/{rid}.md"
    if os.path.exists(out) and os.path.getsize(out)>500: return rid,"skip"
    for attempt in range(3):
        r=subprocess.run(["claude","-p","--model","sonnet","--tools","","--setting-sources","","--no-session-persistence","--system-prompt",SYS],
            stdin=open(p,encoding="utf-8"),capture_output=True,text=True,encoding="utf-8",cwd=E,timeout=600)
        if r.returncode==0 and len(r.stdout)>500:
            open(out,"w",encoding="utf-8").write(r.stdout); return rid,"ok"
    return rid,"FAIL "+r.stderr[-200:]
with ThreadPoolExecutor(8) as ex:
    res=list(ex.map(run,sorted(glob.glob(E+"/prompts/*.txt"))))
bad=[r for r in res if not r[1] in("ok","skip")]
print("done",len(res),"failed",len(bad),bad[:5])
