"""Grupos de automorfismos del catalogo de 9 puntos y numero de orbitas de ordenes de rangos."""
import sys,os,itertools,time

import exh_cono
from geom import catalogo
from nucleo import rango3
m=9
geos=[[tuple(L) for L in b] for b in catalogo(m) if all(len(L)<=3 for L in b) and rango3(m,b)]
t=time.time(); tot=0; sizes=[]
for R in geos:
    lineas={frozenset(L) for L in R}
    # poda: grado
    deg=[sum(x in L for L in R) for x in range(m)]
    cnt=0
    for g in itertools.permutations(range(m)):
        if any(deg[g[x]]!=deg[x] for x in range(m)): continue
        if all(frozenset(g[x] for x in L) in lineas for L in R): cnt+=1
    sizes.append(cnt); tot+=362880//cnt
print("orbitas totales",tot,"tiempo",round(time.time()-t,1)); print(sorted(sizes))
