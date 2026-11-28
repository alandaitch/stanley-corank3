"""Construcción en dos grados mediante las cuatro paridades de cada grado."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines,independent_h,test_ideal,join

def monomials(degree):
    return {(x,y,degree-x-y) for x in range(degree+1) for y in range(degree-x+1)}

def parity(v):
    return tuple(q%2 for q in v)

def construct(weights,flats,groups):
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
    profile=(e,0,0)
    p4=set();p3=set();l=0
    order=sorted(groups,key=lambda g:-sum(weights[i] for i in g))
    for grp in order:
        w=sum(weights[i] for i in grp)
        if w==4: p4.add((deg-1-l,l,0))
        if w==3: p3.add((deg-l,l,0))
        l+=w
    choices=sorted(m for m in bottom if parity(m)==profile)
    assert len(choices)==cap
    holes=set(p4)
    assert holes<=set(choices) and len(holes)<=u
    holes.update(sorted(set(choices)-holes)[:u-len(holes)])
    shadow=set()
    for a,b,c in holes:
        shadow.update({(a+1,b,c),(a,b+1,c),(a,b,c+1)})
    assert len(shadow)==3*u
    colors=[tuple((q+(j==i))%2 for j,q in enumerate(profile)) for i in range(3)]
    # Conservamos la clase alcanzada al subir en z.
    extra=sorted(m for m in top-shadow if parity(m) in colors[:2])
    assert len(extra)>=v
    ideal=set().union(*(monomials(h) for h in range(deg-1)))
    must=p3-shadow
    assert must<=set(extra) and len(must)<=v
    marked=must|set(sorted(set(extra)-must)[:v-len(must)])
    return ideal|(bottom-holes)|(top-shadow-marked)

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
                options=list(flats)
                rng.shuffle(options)
                used=set(); groups=[]
                for f in options:
                    if used.isdisjoint(f) and len(f)>1 and rng.randrange(3):
                        groups.append(f);used.update(f)
                groups+= [{i} for i in range(m) if i not in used]
                if len(groups)<2: continue
                gs=sorted([sum(weights[i] for i in g) for g in groups],reverse=True)
                ideal=construct(weights,flats,groups)
                test_ideal(ideal,independent_h(weights,flats))
                a=rng.randrange(2,8)
                new=join(ideal,gs,a)
                oldblocks=[g for g in blocks if set(g) not in groups]
                enlarged=lines(m+1,oldblocks+[set(g)|{m} for g in groups if len(g)>=2])
                test_ideal(new,independent_h(weights+[a],enlarged))
                stats['cuartetos_proyectados']+=gs.count(4)
                stats['pesos_tres_proyectados']+=gs.count(3)
                stats['espacios']+=1
                stats['monomios']+=len(ideal)
                stats['pesos_mixtos']+=0<t<m
                stats['rectas_cuadruples']+=sum(len(b)==4 for b in blocks)
    print(dict(stats))
if __name__=='__main__':
    run()
