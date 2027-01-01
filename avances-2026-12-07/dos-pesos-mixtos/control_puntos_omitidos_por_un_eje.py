"""Controles de los caminos por contracción. Python 3 con aserciones."""
from collections import Counter, defaultdict
from itertools import combinations
from contextlib import redirect_stdout
from io import StringIO

with redirect_stdout(StringIO()):
    from control_origenes_y_subconjuntos import arboles, construir, ideal


def vector(k):
    return [k >> i & 1 for i in range(4)]


def comprobar(v, recta, w):
    alturas = sorted(set(s[0] for s in v), key=w.__getitem__)
    f = 15
    for s in alturas:
        f &= ~s
    if not f:
        return
    d = len(alturas)
    h = [0]+alturas
    fichas[f.bit_count(), d] += 1
    a = defaultdict(list)
    for t in alturas:
        vistas = [(y, z) for x, y, z in v if w[x] >= w[t]]
        no_dominadas = [(y, z) for y, z in vistas if not any(
            w[b] >= w[y] and w[c] >= w[z] and (y, z) != (b, c)
            for b, c in vistas)]
        esquinas = sorted(set(no_dominadas), key=lambda x: w[x[0]])
        cortes = {y & f for y, z in esquinas}
        cortes -= {0, f}
        assert not cortes or len(cortes) == f.bit_count()-1
        huecos = []
        anterior = 0
        for y, z in esquinas+[(0, 0)]:
            assert not anterior & z
            huecos.append(anterior | z)
            anterior = y
        for p in (1, 2, 4, 8):
            if p & f:
                e, = [u for u in huecos if not u & p]
                assert e & f == ((f ^ p) if cortes else 0)
                a[p].append(e)
    for p, lis in a.items():
        u = 15 ^ p
        lista = h+[u]
        i = 0
        arcos = defaultdict(list)
        while i < d:
            j = i+1
            while j < d and lis[j] == lis[i]:
                j += 1
            assert not lis[i] & (h[i] | h[j])
            arcos[h[i] | lis[i]].append((h[j] | lis[i], i, j))
            i = j
        arcos[h[-1]].append((u, d, d+1))
        rayos = {recta ^ p if recta & p and recta >> k & 1 else 1 << k
                 for k in range(4) if u >> k & 1}
        for r in sorted(rayos):
            actual = u ^ r
            suma = [0]*4
            while actual != u:
                nuevo, i, j = arcos[actual].pop()
                assert w[nuevo] > w[actual]
                for k in range(4):
                    suma[k] += vector(lista[j])[k]-vector(lista[i])[k]
                actual = nuevo
            assert suma == vector(r)
            total['caminos'] += 1
        assert not any(arcos.values())
        if f.bit_count() == 2 and f != (recta & f) and d == 3:
            assert h[3] == 15 ^ f and not h[1] & h[2]
            alternativas = [i for i in range(1 << d) if all(
                sum(vector(h[j+1])[k]-vector(h[j])[k]
                    for j in range(d) if i >> j & 1) == vector(h[1])[k]
                for k in range(4))]
            assert len(alternativas) == 2
            total['dos posibilidades'] += 1


if __name__ == '__main__':
    muestras = {}
    for a in combinations(range(1, 17), 4):
        w = [sum(c*b for c, b in zip(a, vector(i))) for i in range(16)]
        if len(set(w)) == 16:
            muestras.setdefault(tuple(sorted(range(16), key=w.__getitem__)), a)
    total = Counter()
    fichas = Counter()
    for a in muestras.values():
        pesos = [10**9*x+100**i for i, x in enumerate(a)]
        w = [sum(c*b for c, b in zip(pesos, vector(i))) for i in range(16)]
        for recta in [0, 7, 11, 13, 14]:
            for cajas in arboles(recta):
                if ideal(construir(cajas, pesos)):
                    sitios = [tuple(x | y for x, y in zip(b, t))
                              for b, t in cajas]
                    comprobar(sitios, recta, w)
    print("Cámaras", len(muestras))
    print("Por cantidad de omitidos y alturas", sorted(fichas.items()))
    print("Totales", sorted(total.items()))
