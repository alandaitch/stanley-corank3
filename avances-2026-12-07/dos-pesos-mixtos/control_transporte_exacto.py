"""Pruebas finitas del transporte exacto. Sin paquetes adicionales."""

from itertools import product, combinations
from math import comb


def serie(puntos):
    h = [0]*(max(map(sum, puntos))+1)
    for p in puntos:
        h[sum(p)] += 1
    return h


def divisores(p):
    return set(product(*(range(i+1) for i in p)))


def series_cajas():
    probadas = mesetas = 0
    for c in range(2, 7):
        for p in product(range(5), repeat=c):
            h = [1]
            for x in p:
                h = [sum(h[max(0, i-x):i+1]) for i in range(len(h)+x)]
            r = sum(p)
            limite = min(r//2, r-max(p))
            assert h == h[::-1]
            assert all((h[d] < h[d+1]) == (d < limite) for d in range(r//2))
            probadas += 1
            for d in range(r//2):
                if h[d] == h[d+1]:
                    mesetas += 1
                    assert r-max(p) <= d
    print('Cajas y mesetas', probadas, mesetas)


def unico_eje(p):
    assert p.count(max(p)) == 1
    return p.index(max(p))


def mover(p, delta):
    e = unico_eje(p)
    return tuple(x + delta*(i == e) for i, x in enumerate(p))


def revisar_uniones():
    for c, limite in [(2, 4), (3, 3), (4, 2), (5, 1)]:
        vistas = buenas = varias = 0
        for d, paso in product(range(limite+1), (1, 2)):
            r = 2*d+paso
            vectores = [p for p in product(range(r+1), repeat=c) if sum(p) == r]
            cajas = {p:divisores(p) for p in vectores}
            for a, b in combinations(vectores, 2):
                vistas += 1
                h = serie(cajas[a] | cajas[b])
                if h[d] != h[d+1]:
                    continue
                if paso == 1 and h[d+1]-(h+[0])[d+2] > 1:
                    continue
                buenas += 1
                assert min(max(a), max(b)) >= r-d
                if unico_eje(a) != unico_eje(b):
                    varias += 1
                    assert sum(map(min, a, b)) < d
                crecida = serie(divisores(mover(a, 1)) | divisores(mover(b, 1)))
                assert crecida == h[:d] + [h[d]] + h[d:]
        print('Corrango, pares, mesetas, ejes distintos', c, vistas, buenas, varias)


def objetivo(a, f):
    # Cuatro clases. Generar equivale a tocar al menos tres.
    pesos = (a, 1, 1, f)
    n = sum(pesos)
    h = [0]*(n-2)
    for mult in product(*(range(k+1) for k in pesos)):
        if sum(k > 0 for k in mult) < 3:
            continue
        formas = 1
        for k, w in zip(mult, pesos):
            formas *= comb(w, k)
        t = sum(mult)
        for j in range(t-2):
            h[n-t+j] += formas*comb(t-3, j)*(-1)**j
    return h


def uniforme():
    casos = sirven = excesos = 0
    for a in range(3, 21):
        f = a+3
        esquinas = [(f, 0, a-1), (a-1, f, 0), (f-1, 0, a)]
        marcas = [set() for _ in range(3)]
        for p in esquinas:
            i = unico_eje(p)
            marcas[i].add(p[:i] + p[i+1:])
        cotas = [1]
        for x in product(range(a+1), repeat=3):
            distancias = []
            for i, tablero in enumerate(marcas):
                v = x[:i]+x[i+1:]
                distancias_i = [sum(m)-sum(v) for m in tablero
                                if all(u >= w for u, w in zip(m, v))]
                if distancias_i:
                    distancias.append(min(distancias_i))
            if len(distancias) >= 2:
                cotas.append(sum(x)+1+max(distancias)-a)
        assert max(cotas) == a-1
        for g in range(1, a+6):
            h = serie(set.union(*(divisores(mover(p, g-f)) for p in esquinas)))
            meta = objetivo(a, g)
            assert len(h) == len(meta)
            assert (h == meta) == (g >= max(cotas))
            assert all(x >= y for x, y in zip(h, meta))
            casos += 1
            sirven += h == meta
            excesos += h != meta
    print('Uniforme, aciertos y excesos', casos, sirven, excesos)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Activá las aserciones.')
    series_cajas()
    revisar_uniones()
    uniforme()
