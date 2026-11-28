"""Comprueba por numeradores dispersos una pila sobre una recta terminal arbitraria."""
from collections import Counter
from itertools import combinations
from random import Random
from math import gcd
from grupo_siguiente import construir,completar

def verificar(rng,s,ls,cap):
    n=s+ls;L=set(range(s,n));candidatas=[L];pares=set(combinations(sorted(L),2))
    for _ in range(9*n if n>=4 else 0):
        F=tuple(sorted(rng.sample(range(n),rng.randint(3,min(n-1,cap)))))
        ps=set(combinations(F,2))
        if not ps&pares:
            candidatas.append(F);pares|=ps
    rectas=completar(n,candidatas)
    r=max(len(f)-1 for f in rectas if f!=L)
    w=[1]*s+[rng.randint(1,19) for _ in L]
    c=max(w[s:]);economia=0
    for i in range(s-1,0,-1):
        total=sum(sorted([c,*w[i+1:s]],reverse=True)[:r]);d=gcd(*w[i+1:])
        w[i]=max(1,total-d if total>d and total%d==0 and rng.randrange(2) else total+rng.randrange(8))
        assert w[i]+gcd(*w[i:])>=total
        economia+=w[i]<total
    w[0]=rng.randint(1,203)
    filas=construir(rectas,w,list(range(n)))
    a=Counter();base=0;W=sum(w)
    for p,z,cs in filas:
        prev=0
        for q in cs:
            for k in range(4):
                for dims in combinations((q-prev,z-q,w[p]),k):
                    a[base+prev+sum(dims)]+=(-1)**k
            prev=q
        base+=w[p]
    objetivo=Counter({0:1})
    for f in rectas:objetivo[W-sum(w[v] for v in f)]-=1
    for i,u in enumerate(w):objetivo[W-u]+=sum(i in f for f in rectas)-1
    objetivo[W]-=1-n+sum(len(f)-1 for f in rectas)
    assert a==objetivo
    return economia
if __name__=='__main__':
    rng=Random(106137);cuenta=Counter()
    for _ in range(280):
        cuenta['margenes usados']+=verificar(rng,rng.randrange(1,23),rng.randrange(2,14),rng.randrange(3,9))
        cuenta['espacios verificados']+=1
    print(dict(cuenta))
