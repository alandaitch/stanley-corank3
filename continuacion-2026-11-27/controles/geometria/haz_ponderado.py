"""Pila explícita para clases arbitrarias en un haz de rectas."""
from collections import Counter
from itertools import accumulate
from random import Random
from geometry import complete
from weights import tutte


def revisar(groups,weights,a_p):
    # Etiquetamos p tras todos los puntos exteriores.
    p=len(weights)
    W=sum(weights)+a_p
    lines=complete([{p,*g} for g in groups],range(p+1))
    gamma=set()
    z=0
    anterior=None
    for h,g in enumerate(groups[:-1]):
        exterior=[x for sig in groups[h+1:] for x in sig]
        for pos,centro in enumerate(g):
            partes=[a_p+sum(weights[x] for x in g[pos+1:])]
            partes+= [weights[x] for x in exterior]
            total=sum(partes)
            E={(x,y) for l in list(accumulate(partes))[:-1]
               for x in range(total-l) for y in range(l)}
            assert anterior is None or E<=anterior
            anterior=E
            a=weights[centro]
            gamma.update((x,y,zz) for x,y in E for zz in range(z,z+a))
            z+=a
    h=Counter(map(sum,gamma))
    assert [h[d] for d in range(W-2)]==tutte(range(p+1),lines,weights+[a_p])
    for x,y,z in gamma:
        assert x==0 or (x-1,y,z) in gamma
        assert y==0 or (x,y-1,z) in gamma
        assert z==0 or (x,y,z-1) in gamma
        assert x+y+z==W-3 or any(v in gamma for v in [(x+1,y,z),(x,y+1,z),(x,y,z+1)])
    return len(gamma)

if __name__=='__main__':
    rng=Random(281)
    n=0
    for _ in range(64):
        partes=[rng.randint(1,5) for _ in range(rng.randint(2,6))]
        offsets=[0]+list(accumulate(partes))
        groups=[list(range(a,b)) for a,b in zip(offsets,offsets[1:])]
        weights=[rng.randint(1,5) for _ in range(offsets[-1])]
        n+=revisar(groups,weights,rng.randint(1,6))
    print('espacios ponderados:',64,'monomios:',n)
