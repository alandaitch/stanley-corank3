"""Orden de grado previo mínimo para centros dobles y secantes de hasta tres puntos."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines,test_ideal
from obstaculo_peso import witness
from saltos_binarios import binary_space,groups

def check(n,L,H,materialize=True):
    H=set(H);U=set(range(n))-H;w=[1+int(z in H) for z in range(n)]
    assert all(len(B)<=3 for B in L if B&H)
    adjacency={h:set() for h in H}
    for B in L:
        if len(B&H)==2 and len(B&U)==1:
            i,j=B&H;adjacency[i].add(j);adjacency[j].add(i)
    T=set();old=set(U);prev=None;hist=[]
    fullrank=not any(old<=B for B in L)
    ideal=None
    if fullrank and materialize:
        flats={frozenset(B&old) for B in L if len(B&old)>=2}
        _,rows=witness(len(old),tuple(sorted(map(len,flats),reverse=True)))
        ideal=set()
        for z,row in enumerate(rows):
            for cut in list(accumulate(row))[:-1]:
                ideal.update(product(range(sum(row)-cut),range(cut),range(z+1)))
    while T!=H:
        p=min(H-T,key=lambda h:(len(T&adjacency[h]),h))
        hist.append(len(T&adjacency[p]))
        v=sorted(groups(L,p,old,w),key=(4,2,3,1).index)
        newrank=not any(old|{p}<=B for B in L)
        if not newrank:
            T.add(p);old.add(p)
            continue
        cuts=list(accumulate(v))[:-1]
        if prev is not None:
            cc=list(accumulate(prev))[:-1]
            assert all(any(c<=d<=c+2 for d in cuts) for c in cc)
        if materialize:
            E={(x,y) for c in cuts for x in range(sum(v)-c) for y in range(c)}
            if not fullrank:
                assert ideal is None
                ideal=set()
            assert all((x,y) in E for x,y,z in ideal)
            ideal={(x,y,z+2) for x,y,z in ideal}|{(x,y,z) for x,y in E for z in range(2)}
        T.add(p);old.add(p);prev=v;fullrank=True
    assert hist==sorted(hist)
    if materialize:
        d=sum(w)-3
        cf=Counter({0:1})
        for B in L:cf[d+3-sum(w[i] for i in B)]-=1
        for i,wi in enumerate(w):cf[d+3-wi]+=sum(i in B for B in L)-1
        h=tuple(sum(c*comb(j-i+2,2) for i,c in cf.items() if i<=j) for j in range(d+1))
        test_ideal(ideal,h)
        return len(ideal)
    return 0

def main():
    rng=Random(725391);st=Counter()
    for dim in (3,4,5,6,7):
        n,L=binary_space(dim)
        for u in range(120):
            H=rng.sample(range(n),rng.randrange(1,n+1))
            st['monomios']+=check(n,L,H,dim<=4 and u<25);st['truncaciones']+=1
    for n in range(6,19):
        for _ in range(12):
            H=set(rng.sample(range(n),rng.randrange(1,n+1)))
            U=set(range(n))-H
            A=[]
            if len(U)>3:
                A=[rng.sample(sorted(U),rng.randrange(4,len(U)+1))]
                A=list(map(set,A))
            for _ in range(5*n):
                B=set(rng.sample(range(n),3))
                if all(len(B&G)<=1 for G in A):A.append(B)
            L=lines(n,A)
            st['monomios']+=check(n,L,H);st['nucleos_generales']+=1
    print(dict(st))
if __name__=='__main__':main()
