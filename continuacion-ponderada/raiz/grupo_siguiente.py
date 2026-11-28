"""Contrasta las puntas sucesivas con las incidencias y el h-vector ponderado."""
from collections import Counter
from itertools import combinations,accumulate
from math import gcd,comb
from random import Random
from functools import reduce


def completar(n,triples):
    V=set(range(n));unused=set(map(frozenset,combinations(range(n),2)))
    for l in triples:
        u=set(map(frozenset,combinations(l,2)));assert u<=unused;unused-=u
    return [*map(frozenset,triples),*unused]


def construir(L,w,seq):
    R=set(seq);hist=[];earlier=None;end=0;last=None
    for n,p in enumerate(seq):
        if any(R<=l for l in L):break
        R.remove(p);ref=[l&R for l in L if p in l and l&R];q=seq[n+1]
        G=next(g for g in ref if q in g)
        H=(earlier&R) if earlier else set()
        end=0 if earlier is None else end if H==G else 1-end
        if end==0:ref=[G]+[g for g in ref if g!=G and g!=H]+([H] if H and H!=G else [])
        else:ref=([H] if H and H!=G else [])+[g for g in ref if g!=G and g!=H]+[G]
        assert {frozenset(g) for g in ref}=={l&R for l in L if p in l and l&R}
        vals=[sum(w[i] for i in g) for g in ref];W=sum(vals);A=w[q];d=reduce(gcd,(w[i] for i in R))
        if not any(R<=l for l in L):
            assert all(z<=A+d for g,z in zip(ref,vals) if g!=G)
        cs=tuple(accumulate(vals))[:-1]
        if last is not None:assert all(any(c<=t<=c+w[p] for t in last) for c in cs)
        hist.append((p,W,cs));earlier=next(l for l in L if {p,q}<=l);last=cs
    assert hist and any(R<=l for l in L)
    return hist


def polinomio(L,w,rows):
    n=sum(w);num=Counter({0:1})
    for l in L:num[n-sum(w[i] for i in l)]-=1
    for i,wi in enumerate(w):num[n-wi]+=sum(i in l for l in L)-1
    # Suma de polinomios de rectángulos, desde los pisos físicos anidados.
    h=Counter();base=0
    for p,W,cs in rows:
        ant=0
        for c in cs:
            h[base+ant]+=1;h[base+c]-=1;h[base+ant+W-c]-=1;h[base+W]-=1*(-1)
            h[base+w[p]+ant]-=1;h[base+w[p]+c]+=1;h[base+w[p]+ant+W-c]+=1;h[base+w[p]+W]-=1
            ant=c
        base+=w[p]
    assert all(h[i]==num[i] for i in range(n-2))
    return n


def main():
    rng=Random(611);s=Counter()
    for rep in range(120):
        h=rng.randint(2,11);m=rng.randint(4,18);n=h+m;b=rng.randint(2,14)
        heavy=[b+rng.randint(1,b)]
        for i in range(h-1):heavy.append(heavy[-1]+b-1+rng.randrange(4))
        w=heavy+[b]*m;seq=[0]+list(range(h-1,0,-1))+list(range(h,n))
        trs=[];pairs=set()
        for _ in range(6*n):
            t=frozenset(rng.sample(range(n),3));ps=set(map(frozenset,combinations(t,2)))
            if any(i>=h for i in t) and not ps&pairs:trs.append(t);pairs|=ps
        L=completar(n,trs);rows=construir(L,w,seq)
        s['matroides']+=1;s['filas']+=len(rows);s['grados contrastados']+=polinomio(L,w,rows)-2
    print(dict(s))


if __name__=='__main__':main()
