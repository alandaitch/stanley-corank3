"""EXCF. Control por conjuntos generadores. Python 3.12."""
from collections import Counter
from math import comb
from itertools import combinations, product


def completar(m, comunes):
    pares = set(combinations(range(m), 2))
    for l in comunes:
        for xy in combinations(sorted(l), 2):
            pares.remove(xy)
    return [set(l) for l in comunes+sorted(pares)]


def directo(pesos, rectas):
    n = sum(pesos)
    r = n-3
    # El soporte de un complemento debe escapar a todas las rectas.
    elegidos = Counter()
    for cantidades in product(*(range(x+1) for x in pesos)):
        soporte = {i for i, v in enumerate(cantidades) if v}
        if any(soporte <= l for l in rectas):
            continue
        cuenta = 1
        for x, y in zip(pesos, cantidades):
            cuenta *= comb(x, y)
        elegidos[n-sum(cantidades)] += cuenta
    return [sum((-1)**(i-j)*v*comb(r-j, i-j)
                for j, v in elegidos.items() if j <= i)
            for i in range(r+1)]


def verificar(pesos, rectas):
    h = directo(pesos, rectas)
    k = sum(u > v for u, v in zip(h, h[1:]))
    n = sum(pesos)
    casos = 0
    for s in range(3, n):
        b = [min(x, s) for x in pesos]
        masas = sorted((sum(b[x] for x in l) for l in rectas), reverse=True)
        # Para cada cardinalidad la suma máxima usa las más pesadas.
        familia = all(sum(masas[:q])-sum(b) <= (q-1)*s
                      for q in range(2, len(masas)+1))
        assert familia == (k <= s-2)
        assert familia == (sum(max(0, w-s) for w in masas) <= sum(b)-s)
        casos += 1
    e = len(pesos)-max(map(len, rectas))
    masas = [sum(pesos[x] for x in l) for l in rectas]
    for c in range(2, 7):
        l = sum(w > c for w in masas)
        grandes = {x for x, b in enumerate(pesos) if b > c}
        if not grandes:
            assert k <= max(3, c, (l*c+1)//2)-2
        elif len(grandes) > 1:
            assert e <= (l-1)**2
        else:
            p, = grandes
            assert all(w <= l*c for L, w in zip(rectas, masas) if p not in L)
    return casos


if __name__ == "__main__":
    casos = n = 0
    for m, comunes in (
        (3, []), (4, [(0, 1, 2)]), (5, []),
        (6, [(0, 1, 2, 3), (0, 4, 5)]),
        (7, [(i, (i+1) % 7, (i+3) % 7) for i in range(7)]),
        (8, [(0, 1, 2, 3), (4, 5, 6, 7)])):
        rectas = completar(m, comunes)
        for pesos in product(range(1, 5), repeat=m):
            if sum(pesos) > 10:
                continue
            casos += verificar(pesos, rectas)
            n += 1
    print("Geometrías con pesos", n)
    print("Pares de geometría y cota", casos)
    print("Pruebas del corolario", 5*n)
