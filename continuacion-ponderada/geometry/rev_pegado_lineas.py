"""Revisión independiente de un centro excepcional: proyección o conos del núcleo."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from geometry import complete,affine
from revision_simple import cadenas,ideal
from itertools import accumulate,product,combinations
from collections import Counter
from random import Random
from nbc import href

def prueba(W,lineas,rng,datos):
    K=max(map(len,lineas)); k=W-K; d=W-3
    if k==0:return
    R=sum(len(q)-2 for q in lineas)-(K-2)
    if R>=k:
        cands=[q for q in lineas if len(q)<=3]
    else:cands=list(lineas)
    rng.shuffle(cands);cands.sort(key=lambda q:-len(q))
    ocup=set();grupos=[]
    for g in cands:
        if not ocup&g and rng.random()<.74:
            grupos.append(g);ocup|=g
    grupos += [frozenset([i]) for i in set(range(W))-ocup]
    gs=list(map(len,grupos));gmax=max(gs)
    if R>=k:
        cs,_=cadenas(W,lineas,Counter())
        assert cs[0][0]==k
        G={(x,z,y) for x,y,z in ideal(W,k,cs,return_elements=True)}
        datos['denso']+=1
    elif gmax<=2:
        cs,_=cadenas(W,lineas,Counter());G=ideal(W,k,cs,return_elements=True)
        datos['unitario_o_par']+=1
    else:
        Z=gmax-1;s=0;anclas=[]
        for g in gs:
            if g>=3:anclas.append((W-g-s,s,0))
            s+=g
        a=0
        for q in lineas:
            if q in grupos or len(q)<=2:continue
            l=len(q);anclas.append((a,W-l-Z-a,Z));a+=l-2
        assert all(min(v)>=0 for v in anclas)
        G={(x,y,z) for x in range(d+1) for y in range(d+1-x) for z in range(d+1-x-y)
           if not any(x>=a and y>=b and z>=c for a,b,c in anclas)}
        datos['ralo']+=1
    E={(x,y) for cut in list(accumulate(gs))[:-1] for x,y in product(range(W-cut),range(cut))}
    assert all((x,y) in E for x,y,z in G if z==0)
    A=rng.randrange(1,8)
    Gamma={(x,y,z+A) for x,y,z in G}|{(x,y,z) for x,y in E for z in range(A)}
    N=[g|{W} for g in grupos]+[l for l in lineas if l not in grupos]
    h=href([l for l in N if len(l)>2],[1]*W+[A])
    assert list(h)==[Counter(map(sum,Gamma))[j] for j in range(len(h))]
    assert all(sum(u)==W+A-3 or any(tuple(c+(j==i) for j,c in enumerate(u)) in Gamma for i in range(3)) for u in Gamma)
    datos['monomios']+=len(Gamma)

if __name__=='__main__':
    rng=Random(1589);datos=Counter()
    for W in range(6,23):
        for _ in range(8):
            b=[]
            for _ in range(rng.randint(1,W*2)):
                v=set(rng.sample(range(W),rng.randint(3,min(W-1,9))))
                if all(len(L&v)<=1 for L in b):b.append(v)
            prueba(W,complete(b,range(W)),rng,datos)
    for q in (3,5):
        pts,L=affine(q)
        prueba(len(pts),complete(L,pts),rng,datos)
    print(dict(datos))
