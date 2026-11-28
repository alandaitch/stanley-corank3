"""Construcción explícita de tres muros para el caso de una multiplicidad exterior dominante."""
from random import Random
from itertools import accumulate, combinations
from collections import Counter
from math import gcd
from tres_rectas_libres import verifica_vector

def construir(w,grupos):
    n=len(w);M,N,f=n-1,n-2,n-3;d=gcd(*w[:-1])
    C=next(j for j,g in enumerate(grupos) if
        all(M in e or sum(w[v] for v in e)<=w[M]+d for e in g))
    A=next(j for j,g in enumerate(grupos) if j!=C and not any(M in u and N in u for u in g))
    B=3-C-A
    gh=grupos[A];eM=next(u for u in gh if M in u);eN=next(u for u in gh if N in u)
    gh=[eM,*[u for u in gh if u not in (eM,eN)],eN];i0=next(i for i,u in enumerate(gh) if f in u)
    pi=[v for i,u in enumerate(gh) for v in sorted(u,reverse=i<i0) if v!=f]
    assert pi[0]==M and pi[-1]==N
    bg=grupos[B];K=next(u for u in bg if M in u);J=next(u for u in bg if N in u)
    plain=[v for v in bg if v not in (K,J)]
    if K==J:
        normal=next(g for g in plain if f in g)
        seq=[normal,*[u for u in plain if u!=normal]]
        low=[a for g in seq for a in sorted(g,reverse=True)]
        bg=[*seq,K];mode='MN'
    else:
        x=next(v for v in K if v!=M);y=next(v for v in J if v!=N)
        if f not in (x,y):
            normal=next(g for g in plain if f in g)
            seq=[normal,*[u for u in plain if u!=normal]]
            low=[a for g in seq for a in sorted(g,reverse=True)]+sorted((x,y),reverse=True)
            bg=[*seq,J,K];mode='ordinario'
        elif f==x:
            low=[f,y,*[a for g in plain for a in sorted(g,reverse=True)]]
            bg=[J,*plain,K];mode='con M'
        else:
            low=[f,*[a for g in plain for a in sorted(g,reverse=True)],x]
            bg=[J,*plain,K];mode='con N'
    cg=sorted(grupos[C],key=lambda g:M in g)
    assert low[0]==f and len(set(low))==n-2
    return pi,low,gh,bg,cg,(A,B,C),mode

def caso(rng,n,entero):
    w=sorted(rng.randrange(1,6 if entero else 500) for _ in range(n))
    w[-1]=w[-2]+w[-3]+rng.randrange(4)-1
    grupos=[];used=set()
    for j in range(3):
        while True:
            ls=list(range(n));rng.shuffle(ls)
            es=[tuple(sorted(ls[i:i+2])) for i in range(0,n,2)]
            if not used.intersection(es):break
        used.update(es);grupos.append(es)
    pi,tau,ha,b,c,(A,B,C),mode=construir(w,grupos)
    def cuts(gr):return list(accumulate(sum(w[j] for j in g) for g in gr))[:-1]
    Ha,Bz,Cz=map(cuts,(ha,b,c));V=sum(w);P=0;ap=[];remain=pi.copy()
    for z in tau:
        if z in remain:remain.remove(z)
        P+=w[z]
        cs=list(accumulate(w[j] for j in remain))[:-1]
        assert all(any(x<=t<=x+P for t in Ha) for x in cs)
        assert any(P<=t<=P+w[-2] for t in Bz) and any(P<=t<=P+w[-1] for t in Cz)
        if entero:ap.extend((x,V-P-x,P) for x in cs)
    st=Counter([mode]);st['geometrias']+=1
    if entero:
        center=[rng.randint(1,5) for _ in range(3)];dims=[center[C],center[B],center[A]]
        boxes=[tuple(x+y for x,y in zip(dims,u)) for u in ap]
        for i,X,Y,cc in [(2,0,1,Ha),(1,2,0,Bz),(0,2,1,Cz)]:
            for v in cc:
                h=dims.copy();h[X]+=v;h[Y]+=V-v;boxes.append(tuple(h))
            h=dims.copy();h[i]+=V;boxes.append(tuple(h))
        triples=[{j,3+x,3+y} for j,es in enumerate(grupos) for x,y in es]
        st['monomios']+=verifica_vector(boxes,center+w,triples)
    return st
if __name__=='__main__':
    rng=Random(289735);s=Counter()
    for n in range(4,55,2):
        for j in range(40):s.update(caso(rng,n,n<=14 and j<19))
    print(dict(s))
