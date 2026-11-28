"""Prueba numérica independiente. Ejecutar con Python 3 sin paquetes externos."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb
from random import Random

def subsets(values):
    for s in range(len(values)+1):
        yield from combinations(values,s)

def lines(n,blocks):
    """Completa las incidencias simples con rectas de dos puntos."""
    covered=set()
    result=[]
    for block in blocks:
        pairs=set(combinations(sorted(block),2))
        assert len(block)==len(set(block)) and covered.isdisjoint(pairs)
        covered.update(pairs)
        result.append(frozenset(block))
    for pair in combinations(range(n),2):
        if pair not in covered:
            result.append(frozenset(pair))
    return result

def independent_h(weights,blocks):
    """Cuenta independientes del dual, agrupados por soporte del complemento."""
    n=sum(weights)
    rank=n-3
    f=[0]*(rank+1)
    for subset in subsets(range(len(weights))):
        support=set(subset)
        if any(support<=line for line in blocks):
            continue
        poly=[1]
        for i,a in enumerate(weights):
            # El complemento toca la clase si quedan menos de a borrados.
            coeff=[comb(a,d) if ((d<a)==(i in support)) else 0 for d in range(a+1)]
            nxt=[0]*(len(poly)+a)
            for deg,v in enumerate(poly):
                for k,u in enumerate(coeff):
                    nxt[deg+k]+=v*u
            poly=nxt
        assert not any(poly[rank+1:])
        for d in range(rank+1):
            f[d]+=poly[d]
    return tuple(sum(f[d]*(-1)**(i-d)*comb(rank-d,i-d)
                     for d in range(i+1)) for i in range(rank+1))

def degrees(ideal):
    counts=Counter(map(sum,ideal))
    return tuple(counts[i] for i in range(max(counts)+1))

def test_ideal(ideal,h):
    assert degrees(ideal)==h
    for xyz in ideal:
        for i in range(3):
            a=list(xyz)
            if a[i]:
                a[i]-=1
                assert tuple(a) in ideal
        assert sum(xyz)==len(h)-1 or any(
            tuple(v+int(t==j) for t,v in enumerate(xyz)) in ideal for j in range(3))

def box(corner):
    return set(product(*(range(c+1) for c in corner)))

@lru_cache(maxsize=None)
def base_ideal(h):
    degree=len(h)-1
    tops=[(i,j,degree-i-j) for i in range(degree+1) for j in range(degree-i+1)]
    for chosen in combinations(tops,h[-1]):
        ideal=set().union(*(box(c) for c in chosen))
        if degrees(ideal)==h:
            test_ideal(ideal,h)
            return ideal
    raise ValueError(h)

def thicken(ideal,d):
    return {tuple(d*c+s for c,s in zip(v,shifts)) for v in ideal
            for shifts in product(range(d),repeat=len(v))}

def join(ideal,weights_at_p,a):
    W=sum(weights_at_p)
    cuts=[]
    cut=0
    for w in weights_at_p[:-1]:
        cut+=w
        cuts.append(cut)
    stair=set().union(*(box((W-cut-1,cut-1)) for cut in cuts))
    assert all((x,y) in stair for x,y,z in ideal if z==0)
    return {(x,y,z+a) for x,y,z in ideal}|{(x,y,z) for x,y in stair for z in range(a)}

def main():
    rng=Random(231015)
    # La base admite rectas triples y cuádruples. Los puntos añadidos permiten pesos diferentes.
    control=Counter()
    for _ in range(64):
        m=rng.randrange(4,7)
        chosen=[]
        for _ in range(8):
            size=rng.choice([3,3,4])
            block=set(rng.sample(range(m),size))
            if size<m and all(len(block&l)<=1 for l in chosen):
                chosen.append(block)
        base=lines(m,chosen)
        weights=[1]*m
        h=independent_h(weights,base)
        ideal=base_ideal(h)
        for i in range(rng.randrange(1,3)):
            n=len(weights)
            new=[]
            pairs=list(combinations(range(n),2))
            rng.shuffle(pairs)
            for x,y in pairs:
                if weights[x]+weights[y]>2 or frozenset([x,y]) not in base:
                    continue
                if any(x in t or y in t for t in new) or not rng.randrange(2):
                    continue
                new.append({x,y,n})
            chosen+=new
            base=lines(n+1,chosen)
            projected=[sum(weights[p] for p in line if p!=n) for line in base if n in line]
            assert max(projected)<=2
            if i==0:
                a=2
            else:
                a=rng.randrange(2,6)
            weights=weights+[a]
            rng.shuffle(projected)
            ideal=join(ideal,projected,a)
            test_ideal(ideal,independent_h(weights,base))
            control['adjunciones']+=1
        d=rng.randrange(2,4)
        scaled=thicken(ideal,d)
        wh=[d*w for w in weights]
        test_ideal(scaled,independent_h(wh,base))
        control['dilataciones']+=1
        # Agrega un punto nuevo genérico después de dilatar una configuración sin pesos mayores que 2.
        if max(weights)<=2:
            n=len(weights)
            base=lines(n+1,chosen)
            a=rng.choice([1,5,7])
            mixed=join(scaled,wh,a)
            test_ideal(mixed,independent_h(wh+[a],base))
            control['adjunciones tras dilatación']+=1
    # Límite documentado: alargar la única recta triple a cuatro puntos.
    qlines=lines(5,[{0,1,2}])
    h=independent_h([1]*5,qlines)
    witness=box((0,2,0))|box((0,0,2))|box((1,1,0))|box((0,1,1))|box((1,0,1))
    test_ideal(witness,h)
    full=lines(6,[{0,1,2,5}])
    assert sorted(len(line)-1 for line in full if 5 in line)==[1,1,3]
    corners=box((0,3)) | box((3,0))
    assert (1,1,0) in witness and (1,1) not in corners
    print(dict(control))
    print("Contraejemplo al pegado automático con (1,3,1): verificado, h =", h)

if __name__=='__main__':
    main()
