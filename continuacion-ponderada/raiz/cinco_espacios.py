"""Reconstruye las marcas del teorema sobre planos afines transversales y sus restricciones."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb
from random import Random

FASES=('012010123','012301201','010123012')


def espacio(q,tipo,rng):
    Q=[(x,y) for x in range(5) for y in range(q)
       if tipo==0 or y==0 or rng.random()<(.58 if tipo==1 else .82)]
    G=[set(v for v in Q if v[0]==i) for i in range(5)]
    LR={frozenset(v for v in Q if v[1]==(a*v[0]+b)%q) for a in range(q) for b in range(q)}
    LS=[l for l in LR if len(l)>=2]
    assert all(sum(u in g and v in g for g in G)+sum(u in l and v in l for l in LS)==1
               for u,v in combinations(Q,2))
    return G,LS


def contar(g,L,alternativas=None):
    W=sum(g);P=list(accumulate(g))[:-1]
    E=set().union(*(set(product(range(W-s),range(s))) for s in P))
    f=Counter(W-2-x-y for x,y in E)
    F=[sum(max(0,len(l)-1-j) for l in L) for j in range(max(map(len,L))-1)]
    assert sum(F)==len(E)
    for phase in FASES if alternativas is None else alternativas:
        c=lambda v:int(phase[(W-2-sum(v))%len(phase)])
        if all(sum(n for i,n in f.items() if int(phase[i%len(phase)])==j)>=F[j] for j in range(1,len(F))):break
    else:raise AssertionError((g,F))
    S=set();allpos=set()
    for j in range(len(F)-1,0,-1):
        req={q for x,y in S for q in ((x+1,y),(x,y+1)) if q in E}
        elig=sorted(v for v in E if c(v)==j and v not in req)
        assert len(req)<=F[j]<=len(req)+len(elig)
        S=req|set(elig[:F[j]-len(req)]);allpos|=S
    D={}
    for x,y in sorted(E,key=sum,reverse=True):
        D[x,y]=0 if (x,y) not in allpos else 1+min(D[p] for p in ((x+1,y),(x,y+1)) if p in E)
    assert Counter(D.values())==Counter({j:v for j,v in enumerate(F) if v})
    B=sum(len(a)*(len(a)-1)//2 for a in L);assert B==len(E)
    # Reconto columnas utilizando alturas del criterio. Comparamos con la fórmula de las rectas.
    acumulado=0
    for a in (1,2,13):
        n=W+a;dif=Counter();num=Counter({0:1})
        for g0 in g:num[n-a-g0]-=1
        for l in L:num[n-len(l)]-=1
        num[n-a]+=len(g)-1;num[n-1]+=sum(map(len,L))
        for (x,y),d in D.items():
            z=n-2-x-y-d;assert z>=a
            dif[x+y]+=1;dif[x+y+z]-=1
        h=list(accumulate(dif[i] for i in range(n-2)))
        assert h==[sum(f0*comb(i-k+2,2) for k,f0 in num.items() if k<=i) for i in range(n-2)]
        acumulado+=sum(h)
    return phase,acumulado

if __name__=='__main__':
    rng=Random(119);res=Counter()
    for q in (5,7,11,13,17,19):
        for mode in (0,1,2):
            for rep in range(3):
                G,L=espacio(q,mode,rng);w=[len(g) for g in G];rng.shuffle(w)
                phase,m=contar(w,L);res[phase]+=1;res['monomios']+=m
    print(dict(res))
