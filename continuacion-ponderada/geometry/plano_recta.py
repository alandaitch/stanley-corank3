"""Planos proyectivos: todos los pesos de una recta pueden ser independientes."""
from collections import Counter
from itertools import accumulate,product
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from geometry import complete
from revision_simple import cadenas,ideal
from nbc import href


def uno(q,w,b,full):
    W=q*q;Q=set(range(W));L=set(range(W,W+q+1));ls=[L];planes=[]
    for p in range(q+1):
        for c in range(q):
            R={q*x+y for x in range(q) for y in range(q) if (x if p==q else (y-p*x)%q)==c}
            planes.append(R);ls.append(R|{W+p})
    assert all(len(B)==q for B in planes)
    ch,k=cadenas(W,planes,Counter());G=ideal(W,k,ch,return_elements=True)
    C=E=None;ac=0
    G={(b*x+u,b*z+v,b*y+h) for x,y,z in G for u,v,h in product(range(b),repeat=3)}
    A=[b]*W+w
    for j in range(q+1):
        groups=([ac] if ac else [])+[q*b]*q;ac+=w[j]
        D=sum(groups)
        E={(x,y) for cut in list(accumulate(groups))[:-1] for x in range(D-cut) for y in range(cut)}
        if C is None:assert all((x,y) in E for x,y,z in G)
        else:assert C<=E
        C=E
        if full:G={(x,y,z+w[j]) for x,y,z in G}|{(x,y,h) for x,y in E for h in range(w[j])}
    if full:
        h=Counter(map(sum,G));assert [h[i] for i in range(sum(A)-2)]==href(ls,A)
        return len(G)
    return 0


if __name__=='__main__':
    rng=Random(18138);tot=0
    for q in (2,3,5,7,11):
        w=[rng.randint(1,9) for _ in range(q+1)]
        b=2 if q<=5 else 1
        tot+=uno(q,w,b,q<=7)
    print('planos',5,'orden mayor',11,'monomios controlados completos',tot)
