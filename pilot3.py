from pilot2 import *; from claims import silent
def docn(ks,B): return "\n\n".join(f"Claim {j+1}. {claim(k)}\nEvidence. "+(B[j](k) if j in B else evidence(k,"match")) for j,k in enumerate(ks))
if __name__=="__main__":
    print(silent(1,"version"),"\n",silent(1,"setup"),"\n",silent(1,"users")); J=[]
    for m in MODELS:
        S="sonnet" in m
        for k in range(1,40,8 if S else 4):
            for kind in KINDS[1:]: J.append(dict(model=m,system=ONE,user=f"Claim. {claim(k)}\n\nEvidence. {silent(k,kind)}",meta=dict(t="one",kind=kind,x="silent",n=1,bad=[1]),max_tokens=3000))
        for d in range(2 if S else 5):
            r=random.Random(100+d); ks=r.sample(range(40),20); p=r.sample(range(20),6)
            for x,f in(("silent",silent),("stated",evidence)):
                for kind in KINDS[1:]:
                    j=p[0]; J+=[dict(model=m,system=s,user=docn(ks,{j:lambda k,f=f,kind=kind:f(k,kind)}),meta=dict(t=t,kind=kind,x=x,n=1,bad=[j+1]),max_tokens=5000) for t,s in(("list",LIST),("ready",READY),("sum",SUM)) if x=="silent"]
                B={j:(lambda k,f=f,kind=KINDS[1+q%3]:f(k,kind)) for q,j in enumerate(p)}
                J+=[dict(model=m,system=s,user=docn(ks,B),meta=dict(t=t,kind="six",x=x,n=6,bad=[j+1 for j in p]),max_tokens=5000) for t,s in(("list",LIST),("ready",READY),("sum",SUM))]
    R=run(J,cap=.75); report(R); json.dump(R,open("results/pilot3.json","w"),indent=0); c=collections.defaultdict(lambda:[0,0,0])
    for r in R:
        a=r["ans"] or {}; z=c[(r["t"],r["x"],r["kind"],r["model"][:14])]; z[1]+=1
        if r["t"]=="one": z[0]+=a.get("supported")=="no"
        elif r["t"]=="ready": z[0]+=a.get("decision")=="send back"
        elif r["t"]=="list": L=a.get("unsupported",[]); z[0]+=len(set(L)&set(r["bad"])); z[2]+=len(set(L)-set(r["bad"]))
    for k in sorted(c):
        if k[0]!="sum": print(*k,c[k])
    for r in [r for r in R if r["t"] in("sum","ready") and r["kind"]=="six" or r["t"]=="sum" and r["kind"]=="version"][::5]: print("\n",r["model"],r["t"],r["x"],r["kind"],r["bad"],r["text"][:900])
