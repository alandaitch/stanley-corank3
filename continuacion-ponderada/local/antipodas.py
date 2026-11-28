"""Compara todos los umbrales del lema para guardas antípodas a distancia impar."""
from random import Random
from itertools import accumulate


def certificate(a,b,weights):
    # Los emparejamientos sobre la vuelta N,a,M,b son los colores alternantes.
    n=len(weights);N=n-2;M=n-1
    assert len(a)==len(b) and len(a)%2==0
    ring=[N,*a,M,*b]
    pairs=[set() for _ in range(2)]
    for j,v in enumerate(ring):
        pairs[j%2].add(frozenset((v,ring[(j+1)%n])))
    caps=[N,M];K=set();order=[];cuts=[[],[]]
    for j,(x,y) in enumerate(zip(a,b)):
        endpoints=[x,y] if j%2==0 else [y,x]
        outside=set(a+b)-K;F=max(outside,key=weights.__getitem__)
        low=K|{F}
        if order:
            assert set(order)<low
            order.extend(low-set(order))
        else:order=[F]
        assert len(order)%2
        for c in range(2):cuts[c].append(K|{endpoints[c],caps[c]})
        new=K|{x,y}
        if len(new)==len(a)+len(b):
            high=new
        else:
            nextF=max(set(a+b)-new,key=weights.__getitem__)
            high=new|{nextF}
        missing=high-low
        assert missing
        extra=min(missing,key=weights.__getitem__)
        assert weights[extra]<=min(weights[x],weights[y])
        order.append(extra)
        K=new
    assert len(order)==n-2 and len(set(order))==len(order)
    for c,seq in enumerate(cuts):
        old=set()
        for j,cut in enumerate(seq):
            assert old<=cut and frozenset(cut-old) in pairs[c]
            old=cut
            lo=order[:2*j+2];hi=order[:2*j+1]+[caps[c]]
            for t in weights:
                count=lambda v:sum(weights[u]>=t for u in v)
                assert count(lo)<=count(cut)<=count(hi)
    return n-2


if __name__=='__main__':
    rng=Random(71611);cases=checked=0
    for k in range(2,34,2):
        for _ in range(85):
            q=list(range(2*k));rng.shuffle(q)
            weights=list(range(1,2*k+3))
            checked+=certificate(q[:k],q[k:],weights);cases+=1
    print('Ciclos',cases,'cortes simbólicos',checked)
