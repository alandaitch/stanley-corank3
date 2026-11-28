"""Audita pegados por mínimo número de vecinos previamente elegidos."""
from itertools import product, combinations,accumulate
from collections import Counter
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from geometry import complete
from revision_simple import cadenas,ideal
from nbc import href
from ciclos import apilar


def revisar(n,H,L,A,ct):
    U=set(range(n))-H;w=[A if i in H else 1 for i in range(n)]
    lim=len(U);old=set(U)
    rang=lambda V: len(V)>=3 and not any(V<=J for J in L)
    if rang(old):
        core=complete([J&U for J in L if len(J&U)>2],old)
        ch,k=cadenas(lim,core,Counter());G=ideal(lim,k,ch,return_elements=True)
    else:G=set()
    usados=set(); hist=[]
    while H-usados:
        def cuenta(v):
            return sum(v in J and bool(J&usados) and bool(J&U) for J in L)
        nxt=min(H-usados,key=lambda v:(cuenta(v),v));hist.append(cuenta(nxt))
        gps=[J&old for J in L if nxt in J and J&old]
        def prioridad(g):
            return (0 if not g&U else 1 if g&H else 2,-len(g))
        pesos=[sum(w[x] for x in g) for g in sorted(gps,key=prioridad)]
        usados.add(nxt);old.add(nxt)
        if not rang(old):continue
        W=sum(pesos)
        E={(x,y) for cut in list(accumulate(pesos))[:-1] for x in range(W-cut) for y in range(cut)}
        G=apilar(E,G,A)
    assert hist==sorted(hist)
    h=Counter(map(sum,G))
    assert [h[i] for i in range(sum(w)-2)]==href(L,w)
    assert all(sum(u)==sum(w)-3 or any(tuple(c+(j==i) for j,c in enumerate(u)) in G for i in range(3)) for u in G)
    ct['casos']+=1;ct['monomios']+=len(G)

if __name__=='__main__':
    rng=Random(882212);ct=Counter()
    for n in range(6,19):
        for _ in range(5):
            H=set(rng.sample(range(n),rng.randint(1,n)))
            U=set(range(n))-H;big=[]
            if len(U)>=4:big.append(set(rng.sample(sorted(U),rng.randint(4,len(U)))))
            for _ in range(4*n):
                J=set(rng.sample(range(n),3))
                if all(len(J&z)<=1 for z in big):big.append(J)
            revisar(n,H,complete(big,range(n)),rng.randint(2,7),ct)
    # Truncación a rango tres de la geometría binaria de dimensión cuatro.
    v=list(range(1,16));ls={frozenset([i-1,j-1,(i^j)-1]) for i,j in combinations(v,2)}
    for A in range(2,7):revisar(15,set(rng.sample(range(15),9)),ls,A,ct)
    print(dict(ct))
