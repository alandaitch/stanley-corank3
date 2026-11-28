"""Experimento C3: reglas canonicas para elegir el orden superior."""
import sys,random,itertools

from vivos import *
def admite_set(a,pisos,s):
    bl=pisos[s][1]; bl2=pisos[s+1][1]; tau=a[pisos[s+1][0]]
    out=set()
    for o in itertools.permutations(range(len(bl))):
        ci=cortes(a,[bl[i] for i in o])
        if next(superiores(a,bl2,ci,tau),None) is not None: out.add(o)
    return out
rng=random.Random(5)
claves={}
def eps(a,b): return sum(a[x]-W for x in b)
def mk(a,bl,P,s):
    qq = P[s+2][0] if s+2 < len(P) else None
    ks={
     "masa_max": lambda o: tuple(-sum(a[x] for x in bl[i]) for i in o),
     "masa_min": lambda o: tuple(sum(a[x] for x in bl[i]) for i in o),
     "eps_max": lambda o: tuple(-eps(a,bl[i]) for i in o),
     "eps_min": lambda o: tuple(eps(a,bl[i]) for i in o),
     "media_max": lambda o: tuple(-eps(a,bl[i])/len(bl[i]) for i in o),
     "media_min": lambda o: tuple(eps(a,bl[i])/len(bl[i]) for i in o),
     "Gp_primero_mediamax": lambda o: ((0 if qq is not None and qq in bl[o[0]] else 1),)+tuple(-eps(a,bl[i])/len(bl[i]) for i in o),
     "Gp_primero_mediamin": lambda o: ((0 if qq is not None and qq in bl[o[0]] else 1),)+tuple(eps(a,bl[i])/len(bl[i]) for i in o),
    }
    return ks
fallos={}; tot=0
for nom in ["fano","ag23","subag","sub13","sts13"]:
    for it in range(40 if nom!="sts13" else 10):
        m,R=geometrias(nom,rng); a=pesos_casi(m,rng); o=orden_pa(m,R,a)
        if o is None: continue
        P=pisos_de_orden(m,R,o); k=len(P)
        adm=[admite_set(a,P,s) if s<k-1 else None for s in range(k)]
        for s in range(1,k-2):
            bl=P[s][1]; bl2=P[s+1][1]; tau=a[P[s+1][0]]
            ks=mk(a,bl2,P,s)
            for O in adm[s]:
                ci=cortes(a,[bl[i] for i in O])
                Ns=list(superiores(a,bl2,ci,tau)); tot+=1
                for nk,f in ks.items():
                    best=min(Ns,key=f)
                    if best not in adm[s+1]: fallos[nk]=fallos.get(nk,0)+1
print(tot,fallos)
