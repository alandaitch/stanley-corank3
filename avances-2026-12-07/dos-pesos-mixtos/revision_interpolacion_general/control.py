"""Control independiente por tablas de estados y por flujo de coste mínimo."""
import itertools
import math
from collections import Counter
from functools import lru_cache
import networkx as nx


@lru_cache(None)
def opciones(n, m, H, masa, piso):
    # Histograma, máximo de las colas convexas que admite.
    def paso(j, resto, sitios, h):
        if j == 0:
            if resto == 0:
                v = (sitios,)+h
                yield v, tuple(sum(max(i-k, 0)*c for i, c in enumerate(v))
                               for k in range(1, H))
            return
        for x in range(piso if j < H else 0, min(resto//j, sitios)+1):
            yield from paso(j-1, resto-j*x, sitios-x, (x,)+h)
    return tuple(paso(H, masa, n*m, ()))


def comparar(n, H, ancho):
    estados = [tuple(itertools.accumulate(bits, initial=0))
               for bits in itertools.product((0, 1), repeat=n-1)]
    paso = {}
    base = n*ancho+1
    for u in estados:
        paso[u] = []
        for v in estados:
            w = tuple(y-x for x, y in zip(u, v))
            if min(w) >= 0 and max(w) <= H:
                paso[u].append((v, sum(base**x for x in w)))
    cuenta = Counter()
    for a in estados:
        por_final = {a: {0}}
        for m in range(1, ancho+1):
            sig = {}
            for b, h in por_final.items():
                for v, k in paso[b]:
                    sig.setdefault(v, set()).update(k+x for x in h)
            por_final = sig
            for b, h in sig.items():
                d = [y-x for x, y in zip(a, b)]
                p = Counter(i for i in d if 0 < i < H*m)
                piso = sum(sorted(p.values(), reverse=True)[:m+H-2])
                colas = tuple(sum(max(i-k*m, 0) for i in d) for k in range(1, H))
                for c, u in opciones(n, m, H, sum(d), piso):
                    bueno = all(x <= y for x, y in zip(colas, u))
                    codigo = sum(k*base**i for i, k in enumerate(c))
                    assert bueno == (codigo in h), (a, b, c, m)
                    cuenta['tuplas'] += 1
                    if bueno and c[-1]:
                        cuenta['tope positivo'] += 1
    print(n, H, ancho, sorted(cuenta.items()), flush=True)


def flujo(d, m, c):
    H = len(c)-1
    n = len(d)
    assert sum(c) == m*n and sum(i*v for i, v in enumerate(c)) == sum(d)
    assert max(d) <= m*H
    for j in range(1, H):
        assert sum(max(x-j*m, 0) for x in d) <= sum((i-j)*c[i] for i in range(j+1, H+1))
    G = nx.MultiDiGraph()
    for r, demanda in enumerate(d):
        G.add_node(r, demand=-demanda)
    for k in range(1, H+1):
        G.add_node(-k, demand=sum(c[k:]))
        if k > 1:
            G.add_edge(1-k, -k, weight=-1)
        for a in range(1, m+1):
            for r in range(n):
                G.add_edge(r, -k, key=a, weight=2*(2*m*a*a+a), capacity=1)
    coste, f = nx.network_simplex(G)
    assert all(not f[1-k][-k][0] for k in range(2, H+1))
    # Precios residuales por relajación de distancias desde un origen común.
    dist = {v: 0 for v in G}
    for it in range(len(G)+1):
        cambio = False
        for u, v, a, data in G.edges(data=True, keys=True):
            w = data['weight']
            if f[u][v][a] < data.get('capacity', math.inf) and dist[v] > dist[u]+w:
                dist[v] = dist[u]+w
                cambio = True
            if f[u][v][a] and dist[u] > dist[v]-w:
                dist[u] = dist[v]-w
                cambio = True
        if not cambio:
            break
    assert not cambio
    assert all(dist[1-k] > dist[-k] for k in range(2, H+1))
    orden = sorted((2*(2*m*a*a+a)-dist[-k], a, k)
                   for k in range(1, H+1) for a in range(1, m+1))
    for r, l in enumerate(d):
        fila = [u for u, a, k in orden if f[r][-k][a]]
        assert fila == [u for u, a, k in orden[:l]]
        alturas = [sum(f[r][-k][a] for k in range(1, H+1)) for a in range(1, m+1)]
        for a, h in enumerate(alturas, 1):
            assert all(f[r][-k][a] == int(k <= h) for k in range(1, H+1))
    print("flujo", n, m, H, coste, len(orden)-len(set(u for u, a, k in orden)), flush=True)


if __name__ == "__main__":
    for H in (2, 3, 4, 5):
        for n in (5, 6, 7):
            comparar(n, H, 4)
    for H in range(2, 9):
        m = H+1
        n = m*H+1
        flujo(list(range(n)), m, [n]*(H+1))
        flujo(list(range(n))+list(reversed(range(n))), m, [2*n]*(H+1))
