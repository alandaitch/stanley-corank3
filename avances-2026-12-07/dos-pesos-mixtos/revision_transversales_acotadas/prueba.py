"""Control independiente de TRANSVERSALES_ACOTADAS. Python 3.10+, sin -O."""

from collections import Counter
from itertools import combinations, permutations
from math import comb
from random import Random


def ejemplos():
    """Restricciones del plano de Fano más varios espacios lineales pequeños."""
    azar = Random(407)
    for s in range(3, 8):
        for puntos in combinations(range(1, 8), s):
            lineas = {tuple(i for i, x in enumerate(puntos) if x in {a, b, a ^ b})
                      for a, b in combinations(puntos, 2)}
            if len(lineas) == 1:
                continue
            pesos = [1]*s
            yield pesos[:], sorted(lineas)
            for _ in range(14-s):
                pesos[azar.randrange(s)] += 1
            yield pesos, sorted(lineas)
    for i in range(126):
        s = 3 + i % 9
        pares = set(combinations(range(s), 2))
        rectas = []
        for _ in range(s):
            l = tuple(sorted(azar.sample(range(s), azar.randrange(2, s))))
            usados = set(combinations(l, 2))
            if usados <= pares:
                rectas.append(l)
                pares -= usados
        pesos = [1]*s
        if i % 2:
            pesos[i % s] += min(5, 14-s)
        for _ in range(azar.randrange(15-sum(pesos))):
            pesos[azar.randrange(s)] += 1
        yield pesos, sorted(rectas + list(pares))


def dual(w, lineas):
    """Contar los independientes por máscaras de elementos."""
    n = sum(w)
    r = n-3
    clase = [((1 << u)-1) << sum(w[:i]) for i, u in enumerate(w)]
    forzados = [(1 << n)-1-sum(clase[i] for i in l) for l in lineas]
    f = Counter(i.bit_count() for i in range(1 << n)
                if all(i & b != b for b in forzados))
    assert max(f) == r
    return [sum((-1)**(j-i)*comb(r-i, j-i)*f[i] for i in range(j+1))
            for j in range(r+1)]


def mult_uno_menos_t(v, k):
    u = list(v)
    for _ in range(k):
        u = [x-y for x, y in zip(u+[0], [0]+u)]
    return u


def objetivo(w, transversales):
    """La segunda fórmula de (2), por convoluciones rectangulares."""
    q = Counter()
    for l in transversales:
        for i in range(len(l)-1):
            for j in range(w[l[i]]):
                q.update(range(j, j+sum(w[x] for x in l[i+1:])))
    return q


def numerador(w, lineas, transversales):
    n = sum(w)
    d = [0]*(n+1)
    d[0] += 1
    for l in lineas:
        d[n-sum(w[i] for i in l)] -= 1
    for i, u in enumerate(w):
        d[n-u] += sum(i in l for l in lineas)-1
    d[n] -= sum(len(l)-1 for l in transversales)
    return d


def tablero(w, rayos, transversales):
    """Marcar según las columnas de puntos de CT sin imponer contacto."""
    pos = {x: i for i, r in enumerate(rayos) for x in r}
    anchos = [sum(w[x] for x in r) for r in rayos]
    celdas = set()
    marcas = []
    a = 0
    for i, r in enumerate(rayos):
        for x in r:
            b = 0
            for l in transversales:
                if x in l:
                    h = sum(w[y] for y in l if pos[y] > i)
                    if h:
                        celdas.update((xx, yy) for xx in range(a, a+w[x])
                                      for yy in range(b, b+h))
                        b += h
                        marcas.append((a+w[x]-1, b-1))
            assert b == sum(anchos[i+1:])
            a += w[x]
    assert len(celdas) == sum(u*v for u, v in combinations(anchos, 2))
    return celdas, marcas


def divisor_y_edades(n, celdas, marcas):
    r = n-3
    divisores = set()
    for x, y in marcas:
        assert x+y <= r
        divisores.update((i, j, k) for i in range(x+1) for j in range(y+1)
                         for k in range(r+1-x-y))
    hist = Counter(sum(m) for m in divisores)
    serie = [hist[j] for j in range(r+1)]
    d = Counter(min(x+y-i-j for x, y in marcas if x >= i and y >= j)
                for i, j in celdas)
    return serie, d


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    c = Counter()
    for w, lineas in ejemplos():
        n = sum(w)
        r = n-3
        h = dual(w, lineas)
        c["geometrias"] += 1
        c["mascaras"] += 1 << n
        assert Counter(b for l in lineas for b in combinations(l, 2)) == Counter(
            combinations(range(len(w)), 2))
        for p in range(len(w)):
            c["puntos"] += 1
            transversales = [l for l in lineas if p not in l]
            rayos = [tuple(x for x in l if x != p) for l in lineas if p in l]
            assert numerador(w, lineas, transversales) == mult_uno_menos_t(h, 3)
            q = objetivo(w, transversales)
            for s in range(4, w[p]+1):
                delta = h[n-s-1] - h[n-s-2]
                trunc = sum(max(0, sum(min(w[i], s) for i in l)-s)
                            for l in transversales)
                grande = any(sum(w[i] for i in l) > s for l in transversales)
                assert delta == -trunc
                assert (delta < 0) == grande
                c["diferencias"] += 1
                c["estrictas"] += grande
            ordenes = permutations(rayos) if len(rayos) <= 4 else (rayos, rayos[::-1])
            for lista in ordenes:
                c["tableros"] += 1
                celdas, marcas = tablero(w, lista, transversales)
                c["celdas"] += len(celdas)
                t = Counter(i+j for i, j in celdas)
                assert len(celdas) == sum(q.values())
                assert mult_uno_menos_t(h, 1) == [t[j]-q[n-2-j] for j in range(r+2)]
                serie, d = divisor_y_edades(n, celdas, marcas)
                assert mult_uno_menos_t(serie, 1) == [t[j]-d[n-2-j] for j in range(r+2)]
                assert (serie == h) == (d == q)
                c["objetivos_alcanzados"] += d == q
    for clave in sorted(c):
        print(clave, c[clave])
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
