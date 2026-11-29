# Medidas por ronda con un OE propio instrumentado: Lemas D1, D2, (F6), Proposición 3.2, (B3*).
import random, sys
from fractions import Fraction as Fr
from bisect import bisect_left, insort
from rv_lib import Rvec, check_system
from rv_geo import perfil
def minarea(m):
    t,r=divmod(m,2); return t*(t+1)+r*(t+1)
def oe_inst(x,K,mo,me,bO,bE):
    free=sorted([x]*K+[l for l in range(1,x) for _ in (0,1)])
    slack=bO+2*bE
    P=[]
    for ms,b in ((mo,1),(me,2)):
        J=max([m-1 for m in ms]+[0])
        P.append(dict(b=b,nu=[0]+[Rvec(ms,c) for c in range(1,J+1)],p=J,ch=[],paidx=set()))
    res=[]; reg=[]
    def D():
        d=0
        for Q in P:
            if len(Q["nu"])>1: d+=(2+Q["b"])*Q["nu"][1]+2*sum(Q["nu"][2:])
        return d
    assert D()+slack==sum(free)
    for k,Q in enumerate(P):
        rnd=0
        while Q["p"]>=1 and any(Q["nu"][1:Q["p"]+1]):
            p,nu,b=Q["p"],Q["nu"],Q["b"]
            F=sum(free); m=len(free); Wu=D()+slack-F
            Yp=sum(1 for r in res for f in free if f>r)
            info=dict(proc=k,rnd=rnd,p=p,
                      desc=all(nu[i-1]>nu[i] for i in range(2,p+1) if nu[i]>0),
                      d2hyp=all(i in Q["paidx"] for i in range(2,p+1) if nu[i]>0),
                      f6a=Fr(slack,2)+p-Fr(Wu,2)-Fr(F-minarea(m),2),
                      f6p=Fr(slack,2)+p-Fr(Wu,2)-Fr(Yp,4))
            reg.append(info); rnd+=1
            if m<2*p+b: return None,reg
            f=lambda i: free[len(free)-(2*i+b)]
            u=[min(x,f(p)+p-i) for i in range(p+1)]
            q=0
            while q<p and nu[q+1]>=u[q+1]: q+=1
            ch=[]
            for i in range(1,q+1):
                ch.append(u[i]); nu[i]-=u[i]
                if u[i]==x: Q["paidx"].add(i)
            if q: del free[len(free)-(2*q+b):]
            for i in range(q+1,p+1):
                r=nu[i]
                if r==0: continue
                for _ in range(2+(b if i==1 else 0)):
                    pos=bisect_left(free,r)
                    if pos==len(free): return None,reg
                    insort(res,free[pos]); del free[pos]
                ch.append(r); nu[i]=0
            if ch: Q["ch"].append(ch)
            Q["p"]=q
    return (P[0]["ch"],P[1]["ch"]),reg
seed=int(sys.argv[1]); N=int(sys.argv[2]); maxn=int(sys.argv[3]); rng=random.Random(seed)
c=dict(inst=0,oe_falla=0,D1_hyp_viol=0,D2_hyp_viol=0,desc_even_sin_hip=0,desc_even_viol=0,
       f6a=0,f6p=0,f6a_first=0,B3s_no=0,B3_no=0,nO_gt_u0=0,cubre_a_b=0,nE_gt_bE=0,b4_no=0,b2_no=0)
while c["inst"]<N:
    pf=perfil(rng.choice([5,7,11,13]),rng,maxn=maxn)
    if pf is None or not pf["maxL0"]: continue
    c["inst"]+=1
    x,n,K=pf["x"],pf["n"],pf["K"]
    out,reg=oe_inst(x,K,pf["mo"],pf["me"],pf["bO"],pf["bE"])
    for r in reg:
        if r["proc"]==0 and not r["desc"]: c["D1_hyp_viol"]+=1
        if r["proc"]==1:
            if r["d2hyp"] and not r["desc"]: c["D2_hyp_viol"]+=1
            if not r["d2hyp"]: c["desc_even_sin_hip"]+=1
            if not r["desc"]: c["desc_even_viol"]+=1
    if out is None: c["oe_falla"]+=1; print("OE falla",pf["n"],pf["K"],x,pf["u0"],pf["a0"]); continue
    ev=[r for r in reg if r["proc"]==1]
    if any(r["f6a"]<=0 for r in ev): c["f6a"]+=1
    if any(r["f6p"]<=0 for r in ev): c["f6p"]+=1
    if ev and ev[0]["f6a"]<=0: c["f6a_first"]+=1
    co,ce=out
    r=check_system(x,n,K,pf["mo"],pf["me"],co,ce,pf["bO"],pf["bE"])
    c["B3s_no"]+=not r["B3s"]; c["B3_no"]+=not r["B3"]; c["nO_gt_u0"]+=len(co)>pf["u0"]
    c["nE_gt_bE"]+=r["nE"]>pf["bE"]; c["b4_no"]+=not r["B4"]; c["b2_no"]+=not r["B2"]
    c["cubre_a_b"]+=(pf["bO"]>=x or pf["u0"]<=1)
print(seed,c)
