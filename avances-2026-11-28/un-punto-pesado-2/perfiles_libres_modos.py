"""I1 sobre perfiles libres en cuatro modos.

lleno: exteriores de tamano <= t hasta agotar los pares.
t: exteriores <= t, corte al azar.
grande: exteriores hasta W-1 (viola la geometria: una exterior corta cada rayo una vez).
sobre: el doble de pares disponibles (viola la cuenta de pares).
"""
import random
import sys
sys.path.insert(0,'.')
from math import comb
from i1 import i1
rng=random.Random(5)
def gen(modo):
    t=rng.randint(2,6)
    rayos=sorted((rng.randint(1,6) for _ in range(t)),reverse=True)
    W=sum(rayos)
    pares=sum(rayos[i]*rayos[j] for i in range(t) for j in range(i+1,t))
    tope = t if modo in ('lleno','t') else W-1
    ext=[]; resto=pares
    if modo=='sobre': resto=pares*2
    while True:
        opts=[l for l in range(3,tope+1) if comb(l,2)<=resto]
        if not opts or (modo!='lleno' and rng.random()<0.15): break
        l=max(opts) if rng.random()<0.6 else rng.choice(opts)
        ext.append(l); resto-=comb(l,2)
    return tuple(rayos),tuple(sorted(ext,reverse=True))
for modo in ('lleno','t','grande','sobre'):
    vis=set(); fall=[]; to=0
    for _ in range(1500):
        pf=gen(modo)
        if pf in vis or sum(pf[0])>13: continue
        vis.add(pf)
        try: r=i1(*pf,limite=300000)
        except TimeoutError: to+=1; continue
        if r is None: fall.append(pf)
    fall.sort(key=lambda f:(sum(f[0]),f))
    print(modo,len(vis),'sin I1',len(fall),'agotados',to, fall[:6],flush=True)
