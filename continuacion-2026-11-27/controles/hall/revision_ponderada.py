"""Revisión independiente del caso ponderado. Sin librerías de terceros."""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random


def completas(m, triples):
    triples = {frozenset(x) for x in triples}
    assert all(len(x)==3 for x in triples)
    pairs = [ab for t in triples for ab in combinations(sorted(t),2)]
    assert len(set(pairs))==len(pairs)
    lines = triples | {frozenset(ab) for ab in combinations(range(m),2) if ab not in set(pairs)}
    return sorted(lines, key=lambda L:sorted(L))


def cuenta_h(a, lines):
    # f_i de M=N*: el complemento de cada independiente genera N.
    # Los subconjuntos que no generan N tienen clausura vacía, puntual o lineal.
    n=sum(a)
    r=n-3
    f = []
    for i in range(r+1):
        s=n-i
        at_point = [comb(u,s) if u>=s else 0 for u in a]
        at_line = 0
        for line in lines:
            w=sum(a[p] for p in line)
            at_line += (comb(w,s) if w>=s else 0)-sum(at_point[p] for p in line)
        f.append(comb(n,s)-sum(at_point)-at_line)
    return [sum((-1)**(d-i)*comb(r-i,d-i)*f[i] for i in range(d+1)) for d in range(r+1)]


def proyecto(a, lines, rng):
    m=len(a)
    # Orden aleatorio en cada empate.
    perm = list(range(m))
    rng.shuffle(perm)
    perm.sort(key=lambda p:a[p], reverse=True)
    active = set(perm)
    ideal=set()
    z=0
    for p in perm:
        if any(active <= L for L in lines):
            break
        gr = [sum(a[u] for u in (active & L)-{p}) for L in lines if p in L and (active & L)-{p}]
        assert len(gr)>=2
        active.remove(p)
        rng.shuffle(gr)
        w=sum(gr)
        cuts=[sum(gr[:i]) for i in range(1,len(gr))]
        for v in cuts:
            ideal.update(product(range(w-v),range(v),range(z,z+a[p])))
        z+=a[p]
    assert any(active<=L for L in lines)
    r=sum(a)-3
    hilb=[0]*(r+1)
    for xyz in ideal:
        deg=sum(xyz)
        hilb[deg]+=1
        children=0
        for idx in range(3):
            delta=tuple(int(i==idx) for i in range(3))
            if xyz[idx]:
                assert tuple(x-d for x,d in zip(xyz,delta)) in ideal
            children+=tuple(x+d for x,d in zip(xyz,delta)) in ideal
        if not children:
            assert deg==r
    assert hilb==cuenta_h(a,lines),(a,lines,hilb)
    return len(ideal)


def main():
    rng=Random(274895)
    counts=Counter()
    for m in range(3,6):
        potential=list(combinations(range(m),3))
        for mask in range(1<<len(potential)):
            tri=[t for i,t in enumerate(potential) if mask>>i&1]
            pairs=[ab for t in tri for ab in combinations(t,2)]
            if len(set(pairs))<len(pairs) or (m==3 and len(tri)==1):
                continue
            lines=completas(m,tri)
            for a in product((1,2),repeat=m):
                if any(min(a[p] for p in t)>1 for t in tri):
                    continue
                counts['casos_agotados']+=1
                counts['monomios_agotados']+=proyecto(a,lines,rng)
    for trial in range(240):
        m=rng.randint(7,17)
        choices=list(combinations(range(m),3))
        rng.shuffle(choices)
        a=[rng.choice((1,1,1,2,3,4,5)) for _ in range(m)]
        tri=[]
        used=set()
        for t in choices[:rng.randint(0,len(choices))]:
            pairs=set(combinations(t,2))
            if not (used & pairs) and min(a[p] for p in t)==1:
                used |= pairs
                tri.append(t)
        counts['casos_azar']+=1
        counts['monomios_azar']+=proyecto(a,completas(m,tri),rng)
    print(dict(sorted(counts.items())))

if __name__=='__main__':
    main()
