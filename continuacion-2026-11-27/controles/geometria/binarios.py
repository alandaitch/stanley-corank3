"""Control del criterio por holgura, con pesos uno y dos e incidencias auténticas."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from geometry import complete
from revision_simple import cadenas,ideal
from weights import tutte,triples


def probar(n,lines,weights,out):
    W=sum(weights)
    m=[sum(weights[i] for i in L) for L in lines]
    K=max(m)
    m.remove(K)
    J=max(m)-2
    k=W-K
    if J>=k or J<=0: return
    b=len(m)-sum(sum(p in L for L in lines)-1 for p,w in enumerate(weights) if w==2)
    if b<k//2+comb(J,2)+J-1: return
    out['admisibles']+=1
    if b < sum(v>=3 for v in m): out['conteo_ordinarias_negativo']+=1
    perfil=[range(v) for v in [K,*m]]
    chains,k=cadenas(W,perfil,Counter(),holgura=b)
    g=ideal(W,k,chains,return_elements=True)
    h=Counter(map(sum,g))
    assert [h[i] for i in range(W-2)]==tutte(range(n),lines,weights)
    out['ideales']+=1
    out['monomios']+=len(g)
    out['max_clases_dobles']=max(out['max_clases_dobles'],weights.count(2))


if __name__=='__main__':
    rng=Random(942)
    out=Counter()
    for n in range(6,22):
        for _ in range(15):
            lines=complete(triples(n,rng),range(n))
            w=[rng.choice([1,1,1,2]) for i in range(n)]
            probar(n,lines,w,out)
    print(dict(out))
    # Seis cruces de cuatro rectas en posicion general, mas cuatro puntos libres.
    etiquetas=list(combinations(range(4),2))
    largas=[{i for i,e in enumerate(etiquetas) if v in e} for v in range(4)]
    lineas=complete(largas,range(10))
    w=[2 if i in largas[0] else 1 for i in range(10)]
    especial=Counter()
    probar(10,lineas,w,especial)
    assert especial['ideales']==1
    print('Cuadrilatero, pesos',w,dict(especial))
