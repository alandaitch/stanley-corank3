"""Geometrías genuinas con una sola clase doble. Ejecuta D comprimido descartando niveles vacíos."""
from collections import Counter
from itertools import combinations,accumulate
from math import comb
from random import Random

def finish(n,long):
    used=set()
    for L in long:
        edges=set(combinations(sorted(L),2))
        assert not used&edges
        used|=edges
    return [frozenset(L) for L in long]+[frozenset(x) for x in combinations(range(n),2) if x not in used]

def run(n,lines,p):
    masses=sorted((len(L)+(p in L) for L in lines),reverse=True)
    K=masses[0];k=n+1-K;J=masses[1]-2;e=sum(p not in L for L in lines)
    assert e>=k-1 and e>=J*(J-1)
    if J>=k:
        assert J==k and any(p in a&b and len(a|b)==n for a,b in combinations(lines,2))
        return None
    rows=[k]*K+list(range(k-1,0,-1))
    needs=[sum(max(0,v-i-1) for v in masses[1:]) for i in range(1,J+1)]
    target=needs[:];chains=[];trim=0
    while any(needs):
        while needs and not needs[-1]:needs.pop();trim+=1
        h=len(needs);assert len(rows)>h
        offers=[min(k,rows[h]+h-i) for i in range(h+1)]
        q=0
        while q<h and needs[q]>=offers[q+1]:q+=1
        ch=offers[1:q+1]+needs[q:]
        assert all(x>y or x==y==k for x,y in zip(ch,ch[1:]))
        chains.append(ch)
        if q:del rows[:q+1]
        for i,z in enumerate(needs[q:],q):
            for _ in range(1+(i==0)):
                w=min(f for f in rows if f>=z);rows.remove(w)
        needs=[x-y for x,y in zip(needs[:q],offers[1:])]
    assert target==[sum(c[j] for c in chains if len(c)>j) for j in range(len(target))]
    assert e>=k//2+comb(J,2)
    return trim,e<k//2+comb(J,2)+J-1

def affine(q):
    m=q*q;ls=[]
    for a in range(q):
        for b in range(q):ls.append(tuple(x*q+(a*x+b)%q for x in range(q)))
    return ls+[tuple(a*q+y for y in range(q)) for a in range(q)]

def sample():
    rng=Random(987313);stats=Counter()
    for _ in range(1200):
        n=rng.randrange(4,45);long=[];used=set()
        for j in range(n*2):
            L=tuple(sorted(rng.sample(range(n),rng.randint(3,min(n-1,10)))))
            es=set(combinations(L,2))
            if not es&used:long.append(L);used|=es
        Ls=finish(n,long)
        for p in rng.sample(range(n),min(3,n)):
            ret=run(n,Ls,p);stats.update(geometrias_marcadas=1)
            if ret:stats.update(recortes=ret[0],fuera_presupuesto_previo=int(ret[1]))
            else:stats.update(dos_rayos=1)
    for q in [2,3,5,7,11]:
        # Se añaden todas las direcciones y su recta en el infinito.
        ls=affine(q);Q=q*q;lines=[(*L,Q+i//q) for i,L in enumerate(ls)]
        lines.append(tuple(range(Q,Q+q+1)));full=finish(Q+q+1,lines)
        tr,old=run(Q+q+1,full,0);stats.update(planos=1,recortes=tr,fuera_presupuesto_previo=int(old))
    print(dict(stats))
if __name__=='__main__':sample()
