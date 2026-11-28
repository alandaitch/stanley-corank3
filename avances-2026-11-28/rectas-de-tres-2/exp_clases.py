"""Experimento C2: clases por posicion de G con pesos casi iguales y Pa."""
import sys,random,itertools

from vivos import *
clases = {
 "libre": lambda P,s,ob: True,
 "Gprimero": lambda P,s,ob: posicion_G(P,s,ob) in (None,0),
 "Gultimo": lambda P,s,ob: posicion_G(P,s,ob) in (None,len(ob)-1),
 "Gpunta": lambda P,s,ob: posicion_G(P,s,ob) in (None,0,len(ob)-1),
}
rng=random.Random(2)
for nom in ["fano","ag23","subag","sub13","sts13"]:
    cnt={c:0 for c in clases}; N=0
    for it in range(60 if nom!="sts13" else 15):
        m,R=geometrias(nom,rng)
        a=pesos_casi(m,rng)
        o=orden_pa(m,R,a)
        if o is None: continue
        N+=1
        for c,p in clases.items():
            P,v=vivos_clase(m,R,a,o,p)
            if v[0]: cnt[c]+=1
    print(nom,N,cnt,flush=True)
