"""Enumeraciones independientes de patrones y operaciones de filas."""
from itertools import combinations_with_replacement, product


def casos():
    n = m = 0
    primeros = {}
    for r in range(5, 12):
        for v in combinations_with_replacement(range(8), r):
            x = v.count(5)
            q, p, s = [sum(bool(j & bit) for j in v) for bit in (4, 2, 1)]
            if not x or not p:
                continue
            a = v.count(4)
            b = v.count(1)
            for fuera_a, fuera_b, gamma in product(range(2), repeat=3):
                if fuera_a > a or fuera_b > b:
                    continue
                # La condición gamma_k=0 fuerza una contribución
                # fuera de U que no puede usar la columna inicial.
                if not gamma and fuera_a and all(not (j & 2) or j & 4 for j in v):
                    continue
                if gamma and q > p:
                    continue
                libres = a*b - (a-fuera_a)*(b-fuera_b)
                for e in range(1, libres+1):
                    if x*r-e > s-1:
                        continue
                    assert x == 1 and fuera_a == 1 and q <= a+p
                    assert e > a and e <= r-p-2 and s <= r-a
                    n += 1
                    if s+e == r+1 and e == a+1:
                        assert a == r-s
                    if e-a+1 > q-1:
                        continue
                    m += 1
                    k = s+e
                    assert k <= r+q-2 and k <= 2*r-q-2 and 2*k <= 3*r-4
                    primeros[r] = max(k, primeros.get(r, 0))
    print("Patrones viables y con inicio anterior", n, m)
    print("Máximo permitido por estos filtros con inicio anterior", primeros)


def filas():
    n = 0
    for d in range(3, 14):
        for x in product((0, 1), repeat=d):
            if sum(x) < 2:
                continue
            i = x.index(1)
            f = d-1-x[::-1].index(1)
            huecos = [k for k in range(i, f) if not x[k]]
            if not huecos:
                continue
            for j in range(i, f+1):
                # y es un intervalo que comienza al mismo tiempo.
                y = [int(i <= p <= j) for p in range(d)]
                if not all(y[p] == int(p < k) for k in huecos
                           for p in range(d) if x[p] or p == k):
                    continue
                z = [a-b for a, b in zip(x, y)]
                assert min(z) == 0 and max(z) == 1
                assert sum(z) == f-z.index(1)+1
                n += 1
    print("Restas de filas que dejan un intervalo", n)


if __name__ == '__main__':
    casos()
    filas()
