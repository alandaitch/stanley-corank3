"""Comprobaciones auxiliares de Orígenes y subconjuntos, con aserciones."""
from itertools import combinations, permutations, product
from collections import Counter
from math import prod
from random import Random


def apoyo(partes):
    return {d for d in range(1, 1 + sum(partes))
            if d & sum(partes) == d and all(d & x for x in partes)}


def leer(cajas):
    # Reparto reconstruido a partir de los extremos en exponentes.
    origenes = {b for b, p in cajas}
    assert len(origenes) == len(cajas)
    q = len(cajas[0][0])
    assert (0,)*q in origenes
    assert len(set(sum(p) for b, p in cajas)) == 1
    hijos = Counter()
    for b, p in cajas:
        for i in range(q):
            hijos[b[:i]+p[i:i+1]+b[i+1:]] += 1
    if q == 3:
        assert all(hijos[x] > 0 for x in origenes if sum(x))
        for x in origenes:
            if sum(x):
                hijos[x] -= 1
        assert sum(hijos.values()) == 1 + 2*len(cajas)


def ideal(cajas):
    # Inclusión y exclusión sobre las cajas desde cero hasta los sitios.
    area = sum(prod(y-x for x, y in zip(b, p)) for b, p in cajas)
    for (b, p), (c, r) in combinations(cajas, 2):
        if all(x < v and u < y for x, y, u, v in zip(b, p, c, r)):
            return False
    total = 0
    for k in range(1, 1+len(cajas)):
        for trozo in combinations(cajas, k):
            total += (-1)**(k-1)*prod(map(min, zip(*(p for b, p in trozo))))
    return area == total


def construir(simbolos, pesos):
    def masa(x):
        return sum(a for i, a in enumerate(pesos) if x & (1 << i))
    return [(tuple(map(masa, b)), tuple(masa(x+y) for x, y in zip(b, t)))
            for b, t in simbolos]


def arboles(recta):
    e = 15
    for a in range(1, e):
        for b in range(1, e):
            c = e ^ a ^ b
            if a & b or c == 0:
                continue
            t = (a, b, c)
            if recta and all(recta & i for i in t):
                continue
            opciones = []
            for j, par in enumerate(t):
                s = e ^ par
                if s == recta or s.bit_count() < 3:
                    continue
                v = tuple(par if i == j else 0 for i in range(3))
                opciones.append([(v, w) for w in permutations(
                    1 << i for i in range(4) if s >> i & 1)])
            for ramas in product(*opciones):
                yield [((0, 0, 0), t), *ramas]


def cuatro():
    # Representantes de órdenes estrictos realizados dentro de esta cota.
    muestras = {}
    for a in combinations(range(1, 17), 4):
        w = [sum(v for i, v in enumerate(a) if x >> i & 1) for x in range(16)]
        if len(set(w)) == 16:
            muestras.setdefault(tuple(sorted(range(16), key=w.__getitem__)), a)
    print("Órdenes de sumas obtenidos con pesos crecientes hasta 16", len(muestras))
    for recta in (0, 7, 11, 13, 14):
        objetivo = Counter({15: 1, **{15 ^ (1 << i): 1 for i in range(4)
                                     if 15 ^ (1 << i) != recta}})
        casos = buenos = 0
        por_orden = Counter()
        for datos in arboles(recta):
            casos += 1
            assert Counter(d for b, t in datos for d in apoyo(t)) == objetivo
            for a in muestras.values():
                cajas = construir(datos, a)
                if ideal(cajas):
                    buenos += 1
                    leer(cajas)
                    por_orden[a] += 1
                    unos = construir(datos, (1,)*4)
                    assert ideal(unos)
                    leer(unos)
        assert len(por_orden) == len(muestras)
        print("Recta", recta, "árboles", casos, "éxitos", buenos,
              "mínimo por orden", min(por_orden.values()))


def uniformes():
    rng = Random(227)
    for q in range(2, 9):
        datos = []
        for i in range(q):
            b = tuple(1 << (i+1) if i == j and i else 0 for j in range(q))
            t = tuple(3 if not i and not j else 1 << (j+(j > i)) for j in range(q))
            datos.append((b, t))
        recibidos = Counter(d for b, t in datos for d in apoyo(t))
        assert recibidos == Counter(d for d in range(2**(q+1)) if d.bit_count() >= q)
        for k in range(20):
            a = [rng.randint(1, 60) for _ in range(q+1)]
            cajas = construir(datos, a)
            leer(cajas)
            for h in range(1, q+1):
                assert ideal(cajas[:h])
            for x in (2, 3):
                s = sum(prod(x**(j-i)-1 for i, j in zip(b, p)) for b, p in cajas)
                assert s == sum(prod(x**v-1 for i, v in enumerate(a) if d >> i & 1)
                                for d in recibidos)
        print("Rango", q, "puntos", q+1, "pesos ensayados", 20)


cuatro()
uniformes()
