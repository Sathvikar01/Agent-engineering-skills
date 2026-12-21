import json,sys,os,shutil
E,R=sys.argv[1],sys.argv[2]
src=open(E+"/prep.py").read().split("runs=[]")[0]; ns={"__name__":"x"}; sys.argv=["x",E]; exec(src,ns)
m=json.load(open(E+"/id-map.json")); cases=json.load(open(E+"/cases.json",encoding="utf-8"))
for rid,v in m.items():
    if v["config"]!="new": continue
    for d,ext in (("answers","md"),("grades-opus","json")):
        f=f"{E}/{d}/{rid}.{ext}"
        if os.path.exists(f): os.makedirs(f"{E}/{R}/{d}",exist_ok=True); shutil.move(f,f"{E}/{R}/{d}/{rid}.{ext}")
    c=cases[v["case"]]; st=ns["skilltext"](None,c["skill"])
    open(f"{E}/prompts/{rid}.txt","w",encoding="utf-8").write(f"Apply the following engineering guidance (a skill) to answer the request.\n\n<skill>\n{st}\n</skill>\n\nRequest:\n{c['prompt']}\n")
print("ok")
