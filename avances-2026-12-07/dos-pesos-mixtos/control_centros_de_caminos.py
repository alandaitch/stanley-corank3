"""Control del lema de las dos particiones. Python 3.12."""
from collections import defaultdict, Counter
from itertools import accumulate
from random import Random


def intercalar(w, p, n, estad=None):
    if estad is None:
        estad = Counter()
    eq = sorted(w)
    bloques = {}
    extremos = defaultdict(list)
    valor = {}
    resto = {}
    u = max(w.values(), default=0)
    v = 0
    for signo, grupos in ((1, p), (-1, n)):
        assert sorted(t for b in grupos for t in b) == eq
        for i, b in enumerate(grupos):
            z = signo * (i + 1)
            bloques[z] = b
            valor[z] = signo * sum(w[t] for t in b)
            mayor = max(b, key=w.get)
            resto[z] = 0
            for t in b:
                if len(b) <= 2 or t == mayor:
                    extremos[t].append(z)
                else:
                    resto[z] += signo * w[t]
            v = max(v, abs(resto[z]))
    assert v <= u
    grafo = {z: {} for z in bloques}
    nuevo = len(p) + len(n) + 1
    for t in eq:
        ab = extremos[t]
        if not ab:
            estad['dos cortes'] += 1
            continue
        if len(ab) == 1:
            a = ab[0]
            ab.append(nuevo)
            resto[nuevo] = (1 if a > 0 else -1) * w[t]
            grafo[nuevo] = {}
            valor[nuevo] = 0
            nuevo += 1
        a, b = ab
        grafo[a][t] = b
        grafo[b][t] = a
    pendientes = set(grafo)
    trazas, ciclos = [], []
    longitudes = [0, 0]
    for inicio in sorted(grafo, key=lambda z: len(grafo[z])):
        if inicio not in pendientes:
            continue
        z = inicio
        traza = []
        while z in pendientes:
            pendientes.remove(z)
            traza.append(z)
            if not grafo[z]:
                break
            t, q = grafo[z].popitem()
            del grafo[q][t]
            z = q
        if z == inicio:
            ciclos.append(traza)
            continue
        a, b = resto[inicio], resto[z]
        d = a + b
        assert d == sum(valor[x] for x in traza)
        lado = int(d > 0)
        medio = 2 * longitudes[lado] + abs(d) if d else -1
        longitudes[lado] += abs(d)
        trazas.append((medio, a, b, traza))
    assert longitudes[0] == longitudes[1]
    lista = []
    saldo = 0
    for _, a, b, traza in sorted(trazas):
        assert abs(2*saldo+a+b) <= 2*v
        if abs(saldo + a) > v:
            assert abs(saldo + b) <= v
            traza.reverse()
            estad['inversiones'] += 1
        saldo += a+b
        lista.extend(traza)
    assert saldo == 0
    assert all(abs(h) <= u+v for h in accumulate(valor[z] for z in lista))
    estad['caminos'] += len(trazas)
    estad['ciclos'] += len(ciclos)
    orden = []
    for parte in [lista] + ciclos:
        s = list(accumulate((valor[z] for z in parte), initial=0))
        j = s.index(min(s))
        orden.extend(z for z in parte[j:] + parte[:j] if z in bloques)
    assert sorted(orden) == sorted(bloques)
    h = 0
    for z in orden:
        h += (1 if z > 0 else -1)*sum(w[t] for t in bloques[z])
        assert 0 <= h <= 2*(u+v)
    assert h == 0
    return orden


if __name__ == '__main__':
    rng = Random(8287)
    est = Counter()
    for i in range(12000):
        tam = rng.randrange(81)
        w = {j: rng.randrange(1000) for j in range(tam)}
        def partir():
            t = list(w)
            rng.shuffle(t)
            r = []
            while t:
                k = 2 if i % 4 == 0 else rng.randrange(1, 7)
                r.append(sorted(t[:k]))
                t = t[k:]
            return r
        p, n = partir(), partir()
        for b in p + n:
            if len(b) > 2:
                for t in b[1:]:
                    w[t] //= 8
        if i % 3 == 0:
            for b in p + n:
                if len(b) > 2:
                    for t in b[1:]:
                        w[t] = 0
        if w:
            w[0] = 1000
        intercalar(w, p, n, est)
    print('pares de particiones', i+1)
    for k, s in sorted(est.items()):
        print(k, s)
