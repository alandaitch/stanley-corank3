"""Revisión exhaustiva de todos los centros en el plano de orden tres."""
from itertools import product,permutations,accumulate,combinations
from functools import cache


def proj():
    U=sorted(v for v in product(range(3),repeat=3) if next((x for x in v if x),0)==1)
    return [frozenset(i for i,v in enumerate(U) if sum(a*b for a,b in zip(c,v))%3==0) for c in U]


def evaluar(G,ls,p,w):
    states={()}
    for i,grupo in enumerate(G[:-1]):
        siguientes=set.union(*(set(g) for g in G[i+1:]))
        data={v:{tuple(accumulate(P)) for P in permutations([sum(w[j] for j in L&siguientes)
                for L in ls if p not in L and v in L and L&siguientes])} for v in grupo}
        adel={}
        # Cada orden de los tres puntos se procesa sin recursión.
        for perm in permutations(grupo):
            perfil=states
            for v in perm:
                sig=set()
                for z in data[v]:
                    for old in perfil:
                        if not old or all(any(x<=cut<=x+w[v] for cut in old) for x in z):
                            sig.add(z);break
                perfil=sig
                if not perfil:break
            for z in perfil:adel[z]=1
        states=set(adel)
        if not states:break
    return bool(states)

if __name__=='__main__':
    ls=proj()
    assert len(ls)==13 and all(len(L)==4 for L in ls)
    w=(7,7,12,7,10,10,7,6,11,8,12,12,6)
    centros=[]
    for p in range(13):
        G=[L-{p} for L in ls if p in L]
        centros.append(sum(evaluar(orden,ls,p,w) for orden in permutations(G)))
    print('órdenes por centro:',centros,'órdenes examinados',13*24)
    assert sum(centros)==0
