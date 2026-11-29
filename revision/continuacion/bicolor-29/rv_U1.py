# Lema U0 y Teorema U1: u0=1. Código propio.
import random, sys, itertools
from math import isqrt, comb
from bisect import bisect_left
from rv_lib import *
from rv_geo import perfil, pg
def fine_dprime(x, rows, ms):
    free=sorted(rows)
    J=max([m-1 for m in ms]+[0])
    nu=[0]+[Rvec(ms,c) for c in range(1,J+1)]; p=J; chains=[]
    while p>=1 and any(nu[1:p+1]):
        if len(free)<p+1: return None
        fp=free[-(p+1)]
        u=[min(x,fp+p-i) for i in range(p+1)]
        q=0
        while q<p and nu[q+1]>=u[q+1]: q+=1
        ch=[]
        for i in range(1,q+1): ch.append(u[i]); nu[i]-=u[i]
        if q: del free[-(q+1):]
        for i in range(q+1,p+1):
            r=nu[i]
            if r==0: continue
            for _ in range(2 if i==1 else 1):
                pos=bisect_left(free,r)
                if pos==len(free): return None
                del free[pos]
            ch.append(r); nu[i]=0
        if ch: chains.append(ch)
        p=q
    return chains
def analiza(pf, h_needed=False):
    x,n,K,mo,me,bO,bE=pf["x"],pf["n"],pf["K"],pf["mo"],pf["me"],pf["bO"],pf["bE"]
    a0=pf["a0"]
    JO=max([m-1 for m in mo]+[0]); JE=max([m-1 for m in me]+[0])
    RO=[Rvec(mo,c) for c in range(1,JO+1)]
    res,msg=oe(x,K,mo,me)
    out=dict(x=x,K=K,a0=a0,JO=JO,JE=JE,bE=bE,msg=msg)
    if JE>=1:
        RE1=Rvec(me,1)
        need=min(x//2,isqrt(RE1-1))+comb(JE,2)+JO*JE
        out["U"]=bE>=need; out["Uneed"]=need
    else: out["U"]=True
    out["a0ok"]=a0>=JE+2
    if res is None: return out
    co,ce=res
    out["nO"]=len(co)
    holes=set(RO)
    fine=fine_dprime(x,[x]*a0+[l for l in range(1,x) if l not in holes],me)
    out["U0"]=(fine==ce)
    r=check_system(x,n,K,mo,me,co,ce,bO,bE)
    out["B"]=(r["B1"],r["B2"],r["B3"],r["B4"])
    if h_needed and all(out["B"]):
        h=h_vector(pf["W"],pf["NL"])
        comps=build_pve(x,n,co,ce,bO,random.Random(0))
        out["pila"]=verify(comps,[2]*x,h)[0]
    return out
def agq(q):
    # AG(2,q) menos una recta; L0 = recta del infinito; dirección quitada = unidad
    W={}; NL=[]
    pts=[(a,b) for a in range(q) for b in range(q) if b!=0]  # quitamos la recta b=0 (dirección (1,0))
    for p in pts: W[p]=2
    dirs=[('d',None)]+[('d',m) for m in range(q)]  # None = vertical; m = pendiente; pendiente 0 = dirección quitada
    for d in dirs: W[d]=1 if d==('d',0) else 2
    NL.append(frozenset(dirs))
    for d in dirs:
        m=d[1]; seen=set()
        for p in pts:
            if p in seen: continue
            if m is None: S={r for r in pts if r[0]==p[0]}
            else: S={r for r in pts if (r[1]-p[1])%q==(m*(r[0]-p[0]))%q}
            seen|=S
            NL.append(frozenset(S|{d}))
    L0=NL[0]; n=sum(W.values()); K=sum(W[p] for p in L0); X=[p for p in W if p not in L0]; x=len(X)
    sec=NL[1:]
    odd=[S for S in sec if any(W[p]==1 for p in S)]; even=[S for S in sec if S not in odd]
    mo=[sum(1 for p in S if p in X) for S in odd]; me=[sum(1 for p in S if p in X) for S in even]
    return dict(W=W,NL=NL,n=n,K=K,x=x,mo=mo,me=me,bO=sum(1 for m in mo if m>=1),bE=len(even),u0=1,a0=q)
for q in (5,7,11,13):
    pf=agq(q); print("AG(2,%d)-recta"%q, analiza(pf, h_needed=(q<=7)))
seed=int(sys.argv[1]); N=int(sys.argv[2]); rng=random.Random(seed)
cnt=dict(inst=0,Ufalla=0,oe_falla=0,U0_no=0,B_no=0,U_y_mal=0,pila=0,pila_no=0,a0bad=0,nO_ne1=0)
while cnt["inst"]<N:
    pf=perfil(rng.choice([5,7,11,13]),rng,maxn=int(sys.argv[3]),umin=1)
    if pf is None or pf["u0"]!=1 or not pf["maxL0"]: continue
    cnt["inst"]+=1
    o=analiza(pf, h_needed=(rng.random()<0.3 and pf["n"]<=70))
    if not o["U"]: cnt["Ufalla"]+=1
    if not o["a0ok"] and o["JE"]>=1: cnt["a0bad"]+=1
    if o["msg"]!="ok":
        cnt["oe_falla"]+=1; print("OE falla",o)
        continue
    if o["nO"]>1: cnt["nO_ne1"]+=1
    if not o["U0"]: cnt["U0_no"]+=1; print("U0 no",o)
    if not all(o["B"]):
        cnt["B_no"]+=1
        if o["U"]: cnt["U_y_mal"]+=1; print("U pero B falla",o)
    if "pila" in o:
        cnt["pila"]+=1; cnt["pila_no"]+=(not o["pila"])
print(cnt)
