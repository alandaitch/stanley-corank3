"""Audita dos lápices con pesos libres mediante su grafo y los ideales efectivos."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from math import comb

def paredes(w, rojas, azules):
    m = len(w)
    vecinos = [dict() for _ in w]
    for color, aristas in enumerate((rojas, azules)):
        for u,v in aristas:
            assert u != v and color not in vecinos[u] and color not in vecinos[v]
            vecinos[u][color] = v
            vecinos[v][color] = u
    assert all(len(set(v.values()))==len(v) for v in vecinos)
    resto = set(range(m))
    componentes = []
    while resto:
        componente = {next(iter(resto))}
        abiertos = list(componente)
        while abiertos:
            u = abiertos.pop()
            for v in vecinos[u].values():
                if v not in componente:
                    componente.add(v)
                    abiertos.append(v)
        resto -= componente
        v = next((u for u in componente if len(vecinos[u]) < 2), next(iter(componente)))
        camino = [v]
        color = next(iter(vecinos[v]),0)
        while color in vecinos[v] and vecinos[v][color] not in camino:
            v = vecinos[v][color]
            camino.append(v)
            color = 1-color
        # Cerramos los caminos con una arista ficticia o un vértice de peso cero.
        if len(camino)%2:
            camino.append(None)
        primero = next(iter(vecinos[camino[0]]),0)
        if len(componente)>1:
            primero = next(c for c,u in vecinos[camino[0]].items() if u == camino[1])
        ultimo = max((i for i,v in enumerate(camino) if v is not None),key=lambda i:w[camino[i]])
        paso = 1 if (primero+ultimo)%2==0 else -1
        orden = [camino[(ultimo+paso*i)%len(camino)] for i in range(1,len(camino)+1)]
        componentes.append(orden)
    componentes.sort(key=lambda c:w[c[-1]])
    orden = [u for comp in componentes for u in comp if u is not None]
    def desglose(pares, aristas):
        reales = {frozenset(e) for e in aristas}
        valores = []
        usadas = set()
        for u,v in pares:
            if frozenset((u,v)) in reales:
                valores.append(w[u]+w[v])
                usadas.add(frozenset((u,v)))
            else:
                valores.extend(w[i] for i in (u,v) if i is not None)
        assert usadas == reales
        return list(accumulate(valores))[:-1]
    cortes_q = desglose([(x,y) for comp in componentes for x,y in zip(comp[::2],comp[1::2])], azules)
    cortes_p = desglose([duo for comp in componentes for duo in
                          [(comp[-1],comp[0]), *zip(comp[1:-1:2],comp[2::2])]], rojas)
    return orden, cortes_p, cortes_q


def comprobar(w, roja, azul, a, b, completo):
    orden, cp, cq = paredes(w, roja, azul)
    W = sum(w)
    cortes = list(accumulate(w[u] for u in orden))[:-1]
    for x, t in combinations(cortes,2):
        assert any(x <= c <= x+W-t for c in cp)
        assert any(x <= c <= t for c in cq)
    if not completo:
        return 0
    # x es la coordenada común. Los exponentes superiores son las longitudes menos uno.
    apices = [(x-1,t-x-1+a,W-t-1+b) for x,t in combinations(cortes,2)]
    apices += [(c-1,W-c-1+a,b-1) for c in cp]
    apices += [(c-1,a-1,W-c-1+b) for c in cq]
    apices.append((W-1,a-1,b-1))
    assert len({sum(v) for v in apices}) == 1
    # En esta elección, la cara con coordenada z baja usa la pared roja (peso b).
    V = set(range(len(w)+2))
    indices = [*w,a,b]
    lineas = [frozenset((i,j,len(w)+1)) for i,j in roja]
    lineas += [frozenset((i,j,len(w))) for i,j in azul]
    pares = set()
    for L in lineas:
        dif=set(map(frozenset,combinations(L,2)))
        assert not dif&pares
        pares |= dif
    lineas += [e for e in map(frozenset,combinations(V,2)) if e not in pares]
    n=W+a+b
    num=Counter({0:1})
    for L in lineas:
        num[n-sum(indices[u] for u in L)]-=1
    for u,wu in enumerate(indices):
        num[n-wu]+=sum(u in L for L in lineas)-1
    cortes_y={}
    for x,y,z in apices:
        for i in range(x+1):
            for j in range(z+1):
                cortes_y[i,j]=max(cortes_y.get((i,j),0),y+1)
    delta=Counter()
    for (i,j),h in cortes_y.items():
        delta[i+j]+=1
        delta[i+j+h]-=1
    H=list(accumulate(delta[d] for d in range(n-2)))
    assert H==[sum(v*comb(d-l+2,2) for l,v in num.items() if l<=d) for d in range(n-2)]
    return sum(H)

def main():
    rng=Random(51873);res=Counter()
    for m in range(3,23):
        for it in range(55):
            perm=list(range(m)); rng.shuffle(perm)
            reds=[]; blues=[]
            while perm:
                l=rng.randint(1,len(perm))
                comp,perm=perm[:l],perm[l:]
                c=rng.randrange(2)
                for i,(u,v) in enumerate(zip(comp, comp[1:])):
                    (reds,blues)[(c+i)%2].append((u,v))
                if l>=4 and l%2==0 and rng.randrange(2):
                    (reds,blues)[1-c].append((comp[-1],comp[0]));res['ciclos']+=1
            w=[rng.randint(1,8 if it<4 else 300) for _ in range(m)]
            res['monomios']+=comprobar(w,reds,blues,rng.randint(1,9),rng.randint(1,9),it<4)
            res['ideales completos']+=it<4
            res['incidencias']+=1
    print(dict(res))

if __name__=='__main__':
    main()
