"""Fano: primeros centros con pila uniforme y con pila D, por estructura de rangos (30 clases)."""
import sys,itertools

from uniforme import centros_uniformes
from dominio import pila_dom, pisos_de_orden, orden_r1_rangos
from vivos import geometrias
m,R=geometrias("fano")
vistos={}
for perm in itertools.permutations(range(m)):
    rango=list(perm)
    Ls=tuple(sorted(tuple(sorted(rango[x] for x in L)) for L in R))
    if Ls in vistos: continue
    U=sorted(rango[p] for p in centros_uniformes(m,R,rango,True))
    D=sorted(rango[p] for p in range(m) if pila_dom(pisos_de_orden(m,R,orden_r1_rangos(m,R,rango,p)),rango) is not None)
    vistos[Ls]=(U,D)
for Ls,(U,D) in sorted(vistos.items()):
    t=[L for L in Ls if 0 in L and 1 in L][0]; tercero=[x for x in t if x not in (0,1)][0]
    print("rectas",Ls,"tercero",tercero,"uniformes",U,"D",D)
