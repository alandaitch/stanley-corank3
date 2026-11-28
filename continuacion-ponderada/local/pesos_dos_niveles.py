"""Certificados para dos pesos con grupos livianos y pesados separados."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines,test_ideal
from obstaculo_peso import witness
from conos_exteriores import construct
from saltos_binarios import binary_space

def board(groups):
    W=sum(groups)
    return {(x,y) for c in list(accumulate(groups))[:-1] for x in range(W-c) for y in range(c)}

def base(n,flats,groups):
    sizes=tuple(sorted(map(len,flats),reverse=True));_,rows=witness(n,sizes)
    maxg=max(map(len,groups))
    if maxg==3 and sum(max(l-2,0) for l in sizes[1:])<n-sizes[0]:
        B=construct(n,flats,groups);assert B
        return B
    I=set()
    for z,row in enumerate(rows):
        for c in list(accumulate(row))[:-1]:
            v=(sum(row)-c-1,c-1,z)
            if maxg==3:v=(v[0],v[2],v[1])
            I.update(product(*(range(a+1) for a in v)))
    return I

def trial(n,flats,H,A,first):
    U=set(range(n))-H
    graph={h:set() for h in H}
    for B in flats:
        big=B&H; light=B&U
        if len(big)>=2: assert len(B)<=3
        if len(big)==1: assert len(light)<=A+1
        if big=={first}:assert len(light)<=3
        if len(big)==2 and len(light)==1:
            x,y=big;graph[x].add(y);graph[y].add(x)
    old=set(U);applied=set();prev=None;I=None;triple=0; previous_m=0
    while applied!=H:
        p=first if not applied else min(H-applied,key=lambda v:(len(graph[v]&applied),v))
        m=len(graph[p]&applied)
        assert m>=previous_m;previous_m=m
        groups={frozenset(B&old) for B in flats if p in B and B&old}
        groups=sorted(groups,key=lambda B:(bool(B&U),-len(B),tuple(sorted(B))))
        sizes=[A*len(B&H)+len(B&U) for B in groups]
        if not any((old|{p})<=B for B in flats):
            E=board(sizes)
            if prev is None and not any(old<=B for B in flats):
                assert not applied
                core={frozenset(B&U) for B in flats if len(B&U)>=2}
                I=base(len(U),core,groups)
            if I is None:I=set()
            assert all((x,y) in E for x,y,z in I)
            I={(x,y,z+A) for x,y,z in I}|{(x,y,z) for x,y in E for z in range(A)}
            prev=sizes
        applied.add(p);old.add(p)
    total=len(U)+A*len(H)
    weights=[A if p in H else 1 for p in range(n)]
    cf=Counter({0:1})
    for B in flats:cf[total-sum(weights[i] for i in B)]-=1
    for i,v in enumerate(weights):cf[total-v]+=sum(i in B for B in flats)-1
    h=tuple(sum(c*comb(j-i+2,2) for i,c in cf.items() if i<=j) for j in range(total-2))
    test_ideal(I,h)
    return len(I),h

def main():
    rng=Random(846151);st=Counter()
    for n in range(5,18):
        for _ in range(11):
            A=rng.randrange(2,7)
            H=set(rng.sample(range(n),rng.randrange(1,n+1)))
            U=set(range(n))-H;first=min(H);big=[]
            for p in H:
                cutoff=3 if p==first else A+1
                for _ in range(n):
                    r=rng.randrange(2,cutoff+1)
                    if r>len(U):continue
                    B={p,*rng.sample(sorted(U),r)}
                    if len(B)<n and all(len(B&g)<=1 for g in big):big.append(B)
            for _ in range(3*n):
                B=set(rng.sample(range(n),3))
                if all(len(B&g)<=1 for g in big):big.append(B)
            L=lines(n,big);v,h=trial(n,L,H,A,first)
            st['casos']+=1;st['monomios']+=v
            st['rayos_largos_aceptados']+=sum(len(B)>4 and len(B&H)==1 for B in L)
    print(dict(st))
    n,L=binary_space(3); H={3,4,5,6}
    v,h=trial(n,L,H,2,3);assert len(L)==7
    print('Fano b_ajustado',6-2*len(H),'monomios',v,'h',h)
if __name__=='__main__':main()
