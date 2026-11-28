"""Construcción en dos grados mediante las cuatro paridades de cada grado."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines,independent_h,test_ideal

def monomials(degree):
    return {(x,y,degree-x-y) for x in range(degree+1) for y in range(degree-x+1)}

def parity(v):
    return tuple(q%2 for q in v)

def construct(weights,flats):
    n=sum(weights)
    deg=n-3
    if deg==0:
        return {(0,0,0)}
    sizes=Counter(sum(weights[i] for i in b) for b in flats)
    assert max(sizes)<=4 and max(weights)<=2
    u,v=sizes[4],sizes[3]
    s=weights.count(1)
    t=weights.count(2)
    ell,e=divmod(s,2)
    cap=comb(t+ell,2)
    assert u<=cap and v+2*u<=2*cap+e*(t+ell)
    bottom=monomials(deg-1)
    top=monomials(deg)
    profile=(0,0,e)
    choices=sorted(m for m in bottom if parity(m)==profile)
    assert len(choices)==cap
    holes=set(choices[:u])
    shadow=set()
    for a,b,c in holes:
        shadow.update({(a+1,b,c),(a,b+1,c),(a,b,c+1)})
    assert len(shadow)==3*u
    colors=[tuple((q+(j==i))%2 for j,q in enumerate(profile)) for i in range(3)]
    colors.sort(key=lambda color:sum(parity(m)==color for m in top),reverse=True)
    extra=sorted(m for m in top-shadow if parity(m) in colors[:2])
    assert len(extra)>=v
    ideal=set().union(*(monomials(h) for h in range(deg-1)))
    return ideal|(bottom-holes)|(top-shadow-set(extra[:v]))

def run():
    rng=Random(907552)
    stats=Counter()
    for m in range(3,13):
        for t in range(m+1):
            for _ in range(2):
                weights=[2]*t+[1]*(m-t)
                rng.shuffle(weights)
                triples=list(combinations(range(m),3))+list(combinations(range(m),4))
                rng.shuffle(triples)
                blocks=[]
                for b in triples:
                    if len(b)==m or sum(weights[i] for i in b)>4:
                        continue
                    if all(len(set(b)&set(a))<=1 for a in blocks) and rng.randrange(3):
                        blocks.append(b)
                flats=lines(m,blocks)
                ideal=construct(weights,flats)
                test_ideal(ideal,independent_h(weights,flats))
                stats['espacios']+=1
                stats['monomios']+=len(ideal)
                stats['pesos_mixtos']+=0<t<m
                stats['rectas_cuadruples']+=sum(len(b)==4 for b in blocks)
    print(dict(stats))
if __name__=='__main__':
    run()
