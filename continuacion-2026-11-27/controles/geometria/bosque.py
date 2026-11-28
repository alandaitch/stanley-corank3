"""Prueba sobre núcleo simple arbitrario y rectas colgantes ponderadas."""
from collections import Counter
from itertools import accumulate
from random import Random
from geometry import complete
from revision_simple import cadenas, ideal
from weights import tutte


def control(rng):
    m=rng.randint(4,9)
    core=set(range(m))
    # Crea un núcleo simple con o sin triples/rectas más largas.
    cand=[set(rng.sample(range(m),rng.randint(3,m-1))) for _ in range(12)]
    coreblocks=[]
    for b in cand:
        if all(len(b&a)<=1 for a in coreblocks):
            coreblocks.append(b)
    all_core=complete(coreblocks,core)
    chains,k=cadenas(m,all_core,Counter())
    gamma=ideal(m,k,chains,return_elements=True)
    if not gamma: raise ValueError
    weights=[1]*m
    blocks=list(coreblocks)
    # Para el primer adjunto la sección sólo necesita grados <=m-3.
    first=None
    for _ in range(rng.randint(1,4)):
        pasados=list(range(len(weights)))
        p=rng.choice(pasados)
        L=list(range(len(weights),len(weights)+rng.randint(2,5)))
        weights.extend([rng.randint(1,5) for _ in L])
        blocks.append(set(L+[p]))
        # Ordenamos los puntos del núcleo, recuperando los cortes anteriores.
        if first is None:
            original=pasados
        else:
            y,particion=first
            original=[y]+[x for b in particion for x in b]
        assert sorted(original)==pasados
        for r in reversed(range(len(L))):
            x=L[r]
            grupos=[[u] if u!=p else [p,*L[r+1:]] for u in original]
            ws=[sum(weights[t] for t in g) for g in grupos]
            W=sum(ws)
            E={(a,b) for l in list(accumulate(ws))[:-1]
              for a in range(W-l) for b in range(l)}
            assert all((a,b) in E for a,b,z in gamma if z==0)
            A=weights[x]
            gamma={(a,b,z+A) for a,b,z in gamma}|{(a,b,z) for a,b in E for z in range(A)}
            first=(x,grupos)
    lines=complete(blocks,range(len(weights)))
    h=Counter(map(sum,gamma))
    assert [h[i] for i in range(sum(weights)-2)]==tutte(range(len(weights)),lines,weights)
    for a,b,c in gamma:
        assert not a or (a-1,b,c) in gamma
        assert not b or (a,b-1,c) in gamma
        assert not c or (a,b,c-1) in gamma
        assert a+b+c==sum(weights)-3 or any(v in gamma for v in [(a+1,b,c),(a,b+1,c),(a,b,c+1)])
    return len(gamma)


if __name__=='__main__':
    rng=Random(301)
    nums=[control(rng) for _ in range(65)]
    print('bosques ponderados:',len(nums),'monomios:',sum(nums))
