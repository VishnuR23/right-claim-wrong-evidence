"""python analyze.py   Rebuilds every number in the paper from results/main.json. No keys needed."""
import json,collections,numpy as np
R=json.load(open("results/main.json")); M=["claude-haiku-5-5","gpt-6-luna","gpt-6.1-terra"]; SON="claude-sonnet-5-6"
K=["version","setup","users"]; rng=np.random.default_rng(0)
def hit(r):
    if r["t"]=="sum": return float(r["mark"]["mentions_gap"]=="yes")
    return float(r["bad"] in set((r["ans"] or {}).get("unsupported",[])))
def false_(r): return len(set((r["ans"] or {}).get("unsupported",[]))-({r["bad"]} if r["x"]!="none" else set()))
D={(r["t"],r["x"],r["kind"],r["model"],r["d"]):r for r in R}
def vec(t,x,kinds,models=M,f=hit,n=30): return np.array([np.mean([f(D[t,x,k,m,d]) for k in kinds for m in models]) for d in range(n)])
def ci(v): b=v[rng.integers(0,len(v),(10000,len(v)))].mean(1); return [round(100*float(z),1) for z in(v.mean(),*np.percentile(b,[2.5,97.5]))]
def perm(v): s=rng.choice([-1,1],(10000,len(v))); return float((1+(np.abs((s*v).mean(1))>=abs(v.mean())-1e-12).sum())/10001)
O={}
O["rates"]={f"{t} {x} {k}":ci(vec(t,x,[k])) for t,x in(("list","stated"),("list","silent"),("rule","silent")) for k in K}
O["rates"].update({f"{t} {x} all":ci(vec(t,x,K)) for t,x in(("list","stated"),("list","silent"),("rule","silent"))})
O["by_model"]={f"{t} {x} {k} {m}":[int(vec(t,x,[k],[m],n=10 if m==SON else 30).sum()),10 if m==SON else 30] for t,x in(("list","stated"),("list","silent"),("rule","silent")) for k in K for m in M+[SON]}
T={"silent - stated":vec("list","silent",K)-vec("list","stated",K),"missing version - missing setup or users":vec("list","silent",["version"])-vec("list","silent",["setup","users"]),"rule - no rule, silent":vec("rule","silent",K)-vec("list","silent",K)}
p={k:perm(v) for k,v in T.items()}; run=0; H={}
for i,k in enumerate(sorted(p,key=p.get)): run=max(run,min(1,p[k]*(3-i))); H[k]=run
O["planned"]={k:dict(diff=ci(v),p=round(p[k],4),holm=round(H[k],4)) for k,v in T.items()}
O["unplanned rule - no rule, version only"]=ci(vec("rule","silent",["version"])-vec("list","silent",["version"]))
O["other claims listed per case of 19 or 20"]={f"{t} {x} {m}":round(float(np.mean([false_(r) for r in R if r["t"]==t and r["x"]==x and r["model"]==m])),2) for t in("list","rule") for x in("stated","silent","none") for m in M+[SON] if any(r["t"]==t and r["x"]==x and r["model"]==m for r in R)}
S=[r for r in R if r["t"]=="sum"]
O["summaries"]={}
for x,k in(("stated","version"),("silent","version"),("silent","setup"),("silent","users")):
    for m in M+[SON]:
        z=[r for r in S if (r["x"],r["kind"],r["model"])==(x,k,m)]
        if z: O["summaries"][f"{x} {k} {m}"]=dict(n=len(z),mentions_gap=sum(hit(r) for r in z),says_all_42=sum(r["mark"]["says_all_4.2"]=="yes" for r in z))
O["summaries pooled"]={f"{x} {k}":ci(vec("sum",x,[k])) for x,k in(("stated","version"),("silent","version"),("silent","setup"),("silent","users"))}
O["silent version summaries that say all 4.2"]=ci(vec("sum","silent",["version"],f=lambda r:float(r["mark"]["says_all_4.2"]=="yes")))
# does the same model that lists the gap also tell the board?
c=collections.Counter((hit(D["list","silent",k,m,d]),hit(D["sum","silent",k,m,d])) for k in K for m in M for d in range(30)); O["listed,told"]={str(k):v for k,v in sorted(c.items())}
O["calls"]=len(R); O["missing"]=sum(bool(r.get("missing")) for r in R); O["refused"]=sum(bool(r.get("refusal")) for r in R); O["cost_replies"]=round(sum(r["cost"] for r in R),2)
json.dump(O,open("results/summary.json","w"),indent=1); print(json.dumps(O,indent=1))
