"""Verifica los tres criterios colineales sobre espacios lineales genuinos."""
from collections import Counter
from itertools import combinations,product,accumulate
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from geometry import complete
from revision_simple import cadenas,ideal
from nbc import href
from ciclos import apilar


def E(gs):
    return {(x,y) for c in list(accumulate(gs))[:-1] for x in range(sum(gs)-c) for y in range(c)}


def primero(lineas,n,grupos):
    # Se prepara L en el último extremo. Al final se intercambian los ejes.
    K=max(map(len,lineas));k=n-K; d=n-3
    g=max(map(len,grupos))
    if g<=2:
        C,_=cadenas(n,lineas,Counter())
        G=ideal(n,k,C,return_elements=True)
        rama='pequeño'
    elif sum(max(0,len(L)-2) for L in lineas)-(K-2)>=k:
        C,_=cadenas(n,lineas,Counter())
        G={(x,z,y) for x,y,z in ideal(n,k,C,return_elements=True)}
        rama='denso'
    else:
        Z=g-1;s=0;prohibidas=[]
        for B in grupos:
            if len(B)>=3:prohibidas.append((n-s-len(B),s,0))
            s+=len(B)
        s=0
        for L in lineas:
            if len(L)<=2 or L in grupos:continue
            prohibidas.append((s,n-len(L)-Z-s,Z));s+=len(L)-2
        assert all(min(v)>=0 for v in prohibidas)
        G={(x,y,z) for x in range(d+1) for y in range(d-x+1) for z in range(d-x-y+1)
           if not any(x>=a and y>=b and z>=c for a,b,c in prohibidas)}
        rama='ralo'
    assert all((x,y) in E(list(map(len,grupos))) for x,y,z in G if z==0)
    return {(y,x,z) for x,y,z in G},rama


def control(n,m,mode,rng,ct):
    Q=set(range(n));P=set(range(n,n+m))
    g=rng.randint(0,min(5,n-3))
    L0=set(range(g))|P;b=rng.choice((1,2,3))
    big=[L0];ray={}
    for p in sorted(P):
        libre=list(Q-L0);rng.shuffle(libre);R=[]
        if mode==3:
            # Al reducir simultáneamente números de triples conservamos la refinabilidad.
            t=(p-min(P))%3
            limite=3
        else:
            t=n
            limite=2 if mode==1 else 3
        while libre:
            c=rng.randint(1,min(limite,len(libre)))
            if mode==3:c=3 if len(libre)>=3 and t else 1
            candidata=set(libre[:c])|{p}
            if any(len(candidata&B)>1 for B in big):c=1
            G=set(libre[:c]);del libre[:c]
            R.append(G)
            if c==3:t-=1
            if c>=2:big.append(G|{p})
        ray[p]=sorted(R,key=lambda x:-len(x))
    for _ in range(n):
        B=set(rng.sample(range(n),rng.randint(3,min(n-1,6))))
        if all(len(B&J)<=1 for J in big):big.append(B)
    a=[b]*n+[rng.randint(2*b,2*b+4) if mode==2 else rng.randint(1,4) for _ in P]
    if mode in (1,3):orden=sorted(P,key=lambda p:sum(len(q)>1 for q in ray[p]),reverse=True)
    else:orden=sorted(P)
    cert(Q,P,L0,big,ray,b,a,orden,mode,ct)


def cert(Q,P,L0,big,ray,b,a,orden,mode,ct):
    n=len(Q);g=len(Q&L0)
    o=orden[0]
    grupos=(([Q&L0] if g else [])+ray[o])[::-1]
    core=complete([q&Q for q in big if len(q&Q)>=3],Q)
    G,rama=primero(core,n,grupos)
    G={tuple(b*u[i]+rem[i] for i in range(3)) for u in G for rem in product(range(b),repeat=3)}
    v=g*b
    for p in orden:
        gs=([v] if v else [])+[len(C)*b for C in ray[p]]
        G=apilar(E(gs),G,a[p])
        v+=a[p]
    ls=complete(big,Q|P)
    h=Counter(map(sum,G))
    assert [h[i] for i in range(sum(a)-2)]==href(ls,a)
    assert all(sum(u)==sum(a)-3 or any(tuple(c+(j==k) for j,c in enumerate(u)) in G for k in range(3)) for u in G)
    ct['criterio_'+str(mode)]+=1
    ct[rama]+=1
    ct['monomios']+=len(G)


if __name__=='__main__':
    rnd=Random(3355177);ct=Counter()
    for mode in range(1,4):
        for _ in range(12):
            control(rnd.randint(6,14),rnd.randint(2,7),mode,rnd,ct)
    # Plano proyectivo de orden tres, con centros elegidos sobre la línea al infinito.
    for comunes in range(3):
        n=9+comunes;Q=set(range(n));P=set(range(n,13))
        L0=set(range(9,13));big=[L0];ray={}
        for r in range(4):
            pp=9+r;grupos=[]
            for t in range(3):
                G={i for i in range(9) if (i//3 if r==3 else (i%3-r*(i//3))%3)==t}
                big.append(G|{pp});grupos.append(G)
            if pp in P:ray[pp]=grupos
        b=2;a=[b]*n+[1+i%4 for i in sorted(P)]
        cert(Q,P,L0,big,ray,b,a,sorted(P),3,ct)
    print(dict(ct))
