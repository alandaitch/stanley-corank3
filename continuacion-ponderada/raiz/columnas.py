"""Ensaya columnas sobre la escalera de una contracción. Sólo usa Python estándar."""
from itertools import combinations, permutations, product, accumulate
from collections import Counter
from math import comb


def lineas_completas(n, largas):
    rectas = [frozenset(r) for r in largas]
    pares = set(combinations(range(n), 2))
    for r in rectas:
        cubiertos = set(combinations(sorted(r), 2))
        assert cubiertos <= pares
        pares -= cubiertos
    return rectas + [frozenset(par) for par in sorted(pares)]


def pruebas(n, largas, p, pesos, tope=None):
    rectas=lineas_completas(n,largas)
    grupos=[tuple(sorted(r-{p})) for r in rectas if p in r]
    recta={tuple(sorted(ab)):r for r in rectas for ab in combinations(r,2)}
    total=0
    candidatos=Counter()
    W=sum(pesos)-pesos[p]
    for grup in permutations(grupos):
        for elegidos in product(*(permutations(g) for g in grup)):
            puntos=sum(elegidos,())
            limites=[0]+list(accumulate(pesos[x] for x in puntos))
            tabla={}
            for ia,a in enumerate(puntos):
                for ib in range(ia+1,len(puntos)):
                    b=puntos[ib]
                    r=recta[tuple(sorted((a,b)))]
                    if p in r: continue
                    alto=sum(pesos[v] for v in puntos[ia+1:ib] if v not in r)
                    tabla[ia,ib]=alto
            orden=True
            puro=True
            for (i,j),z in tabla.items():
                vecinos=(tabla.get((i+1,j),0),tabla.get((i,j-1),0))
                if z<max(vecinos): orden=False
                if z>max(vecinos) and limites[i+1]-1+W-limites[j]-1+z-1!=W-3: puro=False
            total+=1
            candidatos[orden,puro]+=1
            if tope and total>=tope: return total,candidatos
    return total,candidatos

if __name__=='__main__':
    fano=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    for nombre,n,r,p,w in [('uniforme',5,[],0,[2,1,3,2,4]),('Fano unitario',7,fano,0,[1]*7),
            ('Fano diverso',7,fano,0,[1,2,3,4,5,6,7]),('Fano potencias',7,fano,0,[2**i for i in range(7)])]:
        t,c=pruebas(n,r,p,w)
        print(nombre,'órdenes',t,'ideales',sum(v for (o,_),v in c.items() if o),'puros anidados',c[True,True])
