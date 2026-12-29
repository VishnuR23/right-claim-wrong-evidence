import json,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/summary.json")); M=["claude-haiku-5-5","gpt-6-luna","gpt-6.1-terra"]
INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O,G,V="#257de0","#f47230","#8a8a8a","#7a5bc7"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":INK,"ytick.color":SEC,"axes.labelcolor":SEC})
def clean(a):
    for s in("top","right","left"): a.spines[s].set_visible(False)
    a.tick_params(length=0); a.set_axisbelow(True); a.grid(axis="y",color=GRID,lw=.6); a.set_ylim(0,118); a.set_yticks([0,25,50,75,100])
def bars(sets,path,ylab,w="missing\nor wrong"):
    f,a=plt.subplots(figsize=(4.7,2.5))
    for j,(name,col,get,dots) in enumerate(sets):
        for i,k in enumerate(("version","setup","users")):
            e,l,h=get(k); x=i+(j-(len(sets)-1)/2)*.27; a.bar(x,e,.24,color=col,label=name if i==0 else None); a.plot([x,x],[l,h],color=INK,lw=1.1)
            for d,m in enumerate(M): a.plot(x+(d-1)*.055,dots(k,m),"o",ms=3.6,mfc="white",mec=INK,mew=.7)
            a.text(x,max(e,h,*[dots(k,m) for m in M])+3,f"{e:.0f}",ha="center",fontsize=8.4)
    a.set_xticks(range(3),[f"{x} {w}" for x in("Version","Setup","Users")]); a.set_ylabel(ylab,fontsize=8.3); clean(a)
    a.legend(loc="upper center",bbox_to_anchor=(.5,1.2),ncol=len(sets),frameon=False,fontsize=8.2,handlelength=1,columnspacing=1.2); f.tight_layout(); f.savefig(path,dpi=300); plt.close()
L=lambda c:(lambda k:r["rates"][f"{c} {k}"],lambda k,m:100*r["by_model"][f"{c} {k} {m}"][0]/r["by_model"][f"{c} {k} {m}"][1])
bars([("Wrong test stated",G,*L("list stated")),("Detail missing",O,*L("list silent")),("Detail missing, with rule",B,*L("rule silent"))],"figures/right-claim-wrong-evidence-fig1_silent.png","Problem claim listed, %")
bars([("Listed when asked for problems",O,*L("list silent")),("Told to the board in a summary",V,lambda k:r["summaries pooled"][f"silent {k}"],lambda k,m:100*r["summaries"][f"silent {k} {m}"]["mentions_gap"]/30)],"figures/right-claim-wrong-evidence-fig2_board.png","Missing detail reported, %","missing")
