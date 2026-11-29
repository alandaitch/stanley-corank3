# Control del Teorema P‴: sistemas al azar con (B1),(B2),(B3*),(B4) y sin (B3).
import random, sys
from rv_lib import *
from rv_geo import perfil
def rand_chains(ms,x,rng,r=None):
    J=max([m-1 for m in ms]+[0])
    R=[Rvec(ms,c) for c in range(1,J+1)]
    if not R or R[0]==0: return []
    lo=-(-R[0]//x)
    r=rng.randint(lo,min(R[0],lo+rng.randint(0,int(sys.argv[3]) if len(sys.argv)>3 else 6)))
    # nivel 1
    for _ in range(50):
        l1=[1]*r; rest=R[0]-r
        while rest>0:
            i=rng.randrange(r)
            if l1[i]<x: l1[i]+=1; rest-=1
        chains=[[v] for v in l1]; ok=True
        for c in range(1,J):
            caps=[(x if ch[-1]==x else ch[-1]-1) if len(ch)==c else 0 for ch in chains]
            if sum(caps)<R[c]: ok=False; break
            add=[0]*r; rest=R[c]
            while rest>0:
                i=rng.randrange(r)
                if add[i]<caps[i]: add[i]+=1; rest-=1
            for i in range(r):
                if add[i]: chains[i].append(add[i])
        if ok: return chains
    return None
seed=int(sys.argv[1]); N=int(sys.argv[2])
rng=random.Random(seed)
stats=dict(perfiles=0,sistemas=0,noB3=0,fallas=0,neg_rechazo=0,neg=0,eps1=0,b3s_viol=0,b3s_viol_build_fail=0)
tries=0
while stats["noB3"]<N and tries<(60000 if len(sys.argv)>4 else 400000):
    tries+=1
    pf=perfil(rng.choice([3,5,7]),rng,umin=(1 if len(sys.argv)>4 else 0))
    if pf is None: continue
    if len(sys.argv)>4 and pf["u0"]>2: continue
    stats["perfiles"]+=1
    x,n,K=pf["x"],pf["n"],pf["K"]
    h=None
    for _ in range(30):
        co=rand_chains(pf["mo"],x,rng); ce=rand_chains(pf["me"],x,rng)
        if co is None or ce is None: continue
        r=check_system(x,n,K,pf["mo"],pf["me"],co,ce,pf["bO"],pf["bE"])
        if not(r["B1"] and r["B2"] and r["B4"]): continue
        if r["nE"]>pf["bE"]: continue
        if h is None: h=h_vector(pf["W"],pf["NL"])
        if not r["B3s"]:
            stats["b3s_viol"]+=1
            try:
                build_pve(x,n,co,ce,pf["bO"],rng); 
            except AssertionError:
                stats["b3s_viol_build_fail"]+=1
            continue
        stats["sistemas"]+=1
        if r["B3"]: continue
        if len(sys.argv)>4 and pf["bO"]-r["Pi"]>int(sys.argv[4]): continue
        stats["noB3"]+=1
        stats["eps1"]+=r["A"][0]%2
        stats["DOgt"]=stats.get("DOgt",0)+(r["DO"]>pf["bO"])
        stats["Pi_eq_bO"]=stats.get("Pi_eq_bO",0)+(r["Pi"]==pf["bO"])
        try:
            comps=build_pve(x,n,co,ce,pf["bO"],rng)
            v=verify(comps,[2]*x,h)
        except AssertionError as e:
            v=(False,"build "+str(e))
        if not v[0]:
            stats["fallas"]+=1; print("FALLA",pf["n"],pf["K"],x,co,ce,v)
        else:
            # control negativo: permutar partes de un piso al azar
            s=rng.randrange(x); c=comps[s][:]; rng.shuffle(c)
            if c!=comps[s]:
                stats["neg"]+=1
                c2=comps[:]; c2[s]=c
                if not verify(c2,[2]*x,h)[0]: stats["neg_rechazo"]+=1
        break
print(seed,stats)
