"""Comprueba certificados externos mediante subconjuntos de elementos etiquetados."""
from collections import Counter
from itertools import combinations, product
from json import loads
from math import comb
from pathlib import Path

def fano():
    return [{i,(i+1)%7,(i+3)%7} for i in range(7)]

def direct_h(weights,lines):
    total=sum(weights); rank=total-3; f=Counter()
    for ns in product(*(range(w+1) for w in weights)):
        support={i for i,x in enumerate(ns) if x}
        if any(support<=L for L in lines):continue
        multiplicity=1
        for x,w in zip(ns,weights):
            multiplicity*=comb(w,x)
        f[total-sum(ns)]+=multiplicity
    return [sum(f[i]*(-1)**(j-i)*comb(rank-i,j-i) for i in range(j+1))
            for j in range(rank+1)]

def check_one(weights,composition,marks,new_p):
    lines=fano();W=sum(weights[1:])
    expected=sorted(sum(weights[k] for k in L-{0}) for L in lines if 0 in L)
    assert sorted(composition)==expected
    endpoints=list(__import__('itertools').accumulate(composition))[:-1]
    E={(x,y) for s in endpoints for x in range(W-s) for y in range(s)}
    assert set(map(tuple,marks))<=E
    assert all([W-s-1,s-1] in marks for s in endpoints)
    cubes=set()
    for x,y in E:
        depth=W-2-min(i+j for i,j in marks if i>=x and j>=y)
        cubes.update((x,y,z) for z in range(new_p+depth))
    d=W+new_p-3
    for u in cubes:
        if sum(u)==d:continue
        assert any(tuple(q+(i==axis) for i,q in enumerate(u)) in cubes for axis in range(3))
    assert all(tuple(q-(i==axis) for i,q in enumerate(u)) in cubes
               for u in cubes for axis,val in enumerate(u) if val)
    hist=Counter(map(sum,cubes))
    assert [hist[i] for i in range(d+1)]==direct_h([new_p,*weights[1:]],lines)
    return len(cubes)

def run():
    path=Path(__file__).resolve().parents[1]/'hall'/'marcas.log'
    samples=[loads(x) for x in path.read_text().splitlines()]
    count=0;volume=0
    for s in samples:
        for a in (1,3,9):
            volume+=check_one(s['pesos'],s['composicion'],s['marcas'],a)
            count+=1
    print('certificados completos',count,'monomios',volume)
if __name__=='__main__':run()
