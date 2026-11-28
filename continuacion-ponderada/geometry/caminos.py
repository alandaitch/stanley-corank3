"""Adjunta caminos con intersecciones nuevas entre puntos anteriores arbitrarios."""
from collections import Counter
from random import Random
from itertools import combinations
from nbc import href
from ciclos import escalera,apilar,inicio,nuevo


def libre(x,state,w):
    y,Cs,G=state
    partes=[[y]]+[[v] for C in Cs for v in C]
    return x,partes,apilar(escalera(partes,w),G,w[x])


def camino(a,b,privados,bisagras,state,pesos):
    assert len(privados)==len(bisagras)+1>=2 and a!=b
    for V in reversed(privados[:-1]):
        state=libre(V[0],state,pesos)
    lineas=[]
    for i,V in enumerate(privados):
        L={a if i==0 else bisagras[i-1]}
        if i<len(bisagras):
            L.add(V[0])
            nuevos=V[1:]+[bisagras[i]]
        else:
            L.add(b)
            nuevos=V
        for x in nuevos:
            L.add(x)
            state=nuevo(x,L,*state,pesos)
        lineas.append(L)
    return lineas,state


def control():
    rng=Random(587082);stats=Counter()
    for caso in range(25):
        n=rng.randint(3,6)
        w=[rng.randint(1,4) for _ in range(n)]
        state=inicio(list(range(n)),w)
        ls=[]
        for rep in range(2+(caso%3==0)):
            a,b=rng.sample(range(n),2)
            k=rng.randint(2,3)
            bisagras=list(range(n,n+k-1))
            n+=k-1
            priv=[]
            for j in range(k):
                c=rng.randint(1,2)
                priv.append(list(range(n,n+c)))
                n+=c
            w.extend(rng.randint(1,4) for _ in range(n-len(w)))
            ll,state=camino(a,b,priv,bisagras,state,w)
            ls+=ll
            assert all(len(l&m)<=1 for l,m in combinations(ls,2))
            G=state[-1];h=Counter(map(sum,G))
            assert [h[i] for i in range(sum(w)-2)]==href(ls,w)
            for x,y,z in G:
                assert x==0 or (x-1,y,z) in G
                assert y==0 or (x,y-1,z) in G
                assert z==0 or (x,y,z-1) in G
                assert x+y+z==sum(w)-3 or any(v in G for v in ((x+1,y,z),(x,y+1,z),(x,y,z+1)))
            stats['etapas']+=1
            stats['monomios']+=len(G)
    print(dict(stats))


if __name__=='__main__':control()
