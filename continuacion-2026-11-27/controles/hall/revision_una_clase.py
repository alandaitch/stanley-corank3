"""Verifica el pegado por paridad para núcleos con rectas de hasta tres puntos."""
from collections import Counter
from itertools import combinations,product
from random import Random
from revision_ponderada import cuenta_h
from revision_pegado import cierre, escalera


def verificar(W, triples, grupos, peso,stats):
    assert sorted(x for g in grupos for x in g)==list(range(W))
    Q=cierre(W,triples)
    assert all(frozenset(g) in Q for g in grupos if len(g)>1)
    extras=[set(g)|{W} for g in grupos if len(g)>=2]
    lines=cierre(W+1,[q for q in Q if len(q)==3 and all(q!=frozenset(g) for g in grupos)]+extras)
    t=sum(len(q)==3 for q in Q)
    E=escalera(list(map(len,grupos)))
    d=W-3
    tope=[(x,y,d-x-y) for x in range(d+1) for y in range(d-x+1)]
    huecos={v for v in tope if v[:2] not in E}
    pares=[v for v in tope if v[2]%2==0]
    assert all(v[2]==0 for v in huecos)
    assert len(huecos)==sum(len(g)==3 for g in grupos)
    assert len(pares)==(W-1)**2//4 and len(huecos)<=t<=len(pares)
    eliminar=huecos | set([v for v in pares if v not in huecos][:t-len(huecos)])
    g={(x,y,z) for x in range(d+1) for y in range(d-x+1) for z in range(d-x-y+1)}-eliminar
    assert all((x,y) in E for x,y,_ in g)
    I={(x,y,z+peso) for x,y,z in g}|{(x,y,z) for x,y in E for z in range(peso)}
    h=[0]*(W+peso-2)
    for v in I:
        h[sum(v)]+=1
        children=0
        for idx in range(3):
            w=list(v);w[idx]+=1;children+=tuple(w) in I
            w[idx]-=2
            assert w[idx]<0 or tuple(w) in I
        if not children:assert sum(v)==W+peso-3
    assert h==cuenta_h([1]*W+[peso],lines)
    stats['espacios_y_pesos']+=1
    stats['monomios']+=len(I)
    stats['max_triples_incidentes']=max(stats['max_triples_incidentes'],len(huecos))
    stats['grados_cero_o_uno']+=d<2


def particiones(remaining,lines):
    if not remaining:
        yield []
        return
    x=min(remaining)
    for grupo in [frozenset([x])]+[g for g in lines if x in g and g<=remaining]:
        for tail in particiones(remaining-grupo,lines):
            yield [grupo]+tail


def main():
    stats=Counter()
    for W in range(3,6):
        todas=list(combinations(range(W),3))
        for mask in range(1<<len(todas)):
            T=[set(t) for i,t in enumerate(todas) if mask>>i&1]
            if any(len(a&b)>1 for a,b in combinations(T,2)) or (W==3 and T):continue
            Q=cierre(W,T)
            for grupos in particiones(set(range(W)),Q):
                for peso in [1,3]:
                    verificar(W,T,grupos,peso,stats)
    # Sistema de Steiner máximo. Las clases de una dirección son rectas disjuntas.
    pts=list(product(range(3),repeat=3)); ids={p:i for i,p in enumerate(pts)}
    T=set()
    for p,q in combinations(pts,2):
        r=tuple((-a-b)%3 for a,b in zip(p,q))
        T.add(frozenset((ids[p],ids[q],ids[r])))
    grupos=[{i for i,p in enumerate(pts) if p[:2]==qr} for qr in product(range(3),repeat=2)]
    verificar(27,T,grupos,4,stats)
    print(dict(sorted(stats.items())))

if __name__=='__main__':main()
