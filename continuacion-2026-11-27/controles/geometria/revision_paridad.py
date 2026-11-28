"""Revisión independiente del certificado de paridad para una clase pesada."""
from itertools import combinations, accumulate
from collections import Counter
from random import Random
from geometry import complete
from weights import tutte


def probar(rng):
    W=rng.randint(6,22)
    p=W
    puntos=list(range(W))
    rng.shuffle(puntos)
    pendientes=puntos[:]
    grupos=[]
    while pendientes:
        ancho=rng.randint(1,min(3,len(pendientes)))
        grupos.append(pendientes[:ancho])
        pendientes=pendientes[ancho:]
    con_p=[{*g,p} for g in grupos]
    bloques=con_p.copy()
    ternas=list(combinations(puntos,3))
    rng.shuffle(ternas)
    for terna in ternas[:W]:
        t=set(terna)
        if all(len(b&t)<=1 for b in bloques): bloques.append(t)
    lineas=complete(bloques,range(W+1))
    N=sum(len(b-{p})==3 for b in lineas)
    D=W-3
    E={(x,y) for s in list(accumulate(map(len,grupos)))[:-1]
       for x in range(W-s) for y in range(s)}
    fuera={(x,D-x,0) for x in range(D+1) if (x,D-x) not in E}
    assert len(fuera)==sum(len(g)==3 for g in grupos)
    candidatos=[(x,D-z-x,z) for z in range(0,D+1,2) for x in range(D-z+1)
                if (x,D-z-x,z) not in fuera]
    fuera.update(rng.sample(candidatos,N-len(fuera)))
    A=rng.randint(1,7)
    gamma={(x,y,z+A) for z in range(D+1) for x in range(D-z+1)
           for y in range(D-z-x+1) if (x,y,z) not in fuera}
    gamma.update((x,y,z) for x,y in E for z in range(A))
    for x,y,z in gamma:
        assert x==0 or (x-1,y,z) in gamma
        assert y==0 or (x,y-1,z) in gamma
        assert z==0 or (x,y,z-1) in gamma
        assert x+y+z==W+A-3 or any(u in gamma for u in [(x+1,y,z),(x,y+1,z),(x,y,z+1)])
    h=Counter(map(sum,gamma))
    assert [h[i] for i in range(W+A-2)]==tutte(range(W+1),lineas,[1]*W+[A])
    return len(gamma), len(fuera)


if __name__=='__main__':
    rng=Random(134)
    out=[probar(rng) for _ in range(150)]
    print('espacios:',len(out),'monomios:',sum(n for n,_ in out),'huecos:',sum(t for _,t in out))
