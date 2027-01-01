"""Espacios dados por proyecciones e identidades de sitios de los uniformes."""
from itertools import combinations, product
from collections import Counter
from math import factorial


def polinomio(m, genera):
    n = 1 << m
    a = [int(genera(i)) for i in range(n)]
    for j in range(m):
        for i in range(n):
            if not i >> j & 1:
                a[i] -= a[i | 1 << j]
    return [(tuple(j for j in range(m) if i >> j & 1), x)
            for i, x in enumerate(a) if x]


def espacios(m, genera):
    pol = polinomio(m, genera)
    K = max(i.bit_count() for i in range(1 << m) if not genera(i))
    suma = buenos = 0
    for base in combinations(range(m), K):
        f = sum(1 << i for i in base)
        for cola in product((-1, 0, 1), repeat=K*(m-K)):
            filas = {a: tuple(int(i == j) for i in range(K))
                     for j, a in enumerate(base)}
            it = iter(cola)
            for a in range(m):
                if a not in filas:
                    filas[a] = tuple(next(it) for _ in range(K))
            r = Counter()
            for grupo, x in pol:
                r[tuple(sum(filas[i][j] for i in grupo) for j in range(K))] += x
            anula = not any(r.values())
            assert anula == (not any(cola) and not genera(f))
            suma += 1
            buenos += anula
    print("Puntos", m, "K", K, "proyecciones", suma, "ceros", buenos)


def sitios(q):
    m = q+1
    limite = factorial(m)*(q+1)**(m*q)
    a = [(limite+2)**i for i in range(m)]
    vs = [a[:i]+[a[i]+a[i+1]]+a[i+2:] for i in range(q)]
    assert sorted(set(u[0] for u in vs)) == [a[0], a[0]+a[1]]
    r = Counter()
    for I in range(1, 1 << q):
        b = [min(vs[i][j] for i in range(q) if I >> i & 1) for j in range(q)]
        for J in range(1 << q):
            exp = sum(a)-sum(x for j, x in enumerate(b) if J >> j & 1)
            r[exp] += (-1)**(I.bit_count()+J.bit_count()+1)
    for grupo, x in polinomio(m, lambda i: i.bit_count() >= q):
        r[sum(a[i] for i in grupo)] -= x
    assert not any(r.values())


for q in (2, 3, 4):
    espacios(5, lambda i: i.bit_count() >= q)
espacios(6, lambda i: i.bit_count() >= 3 and i not in (7, 25, 50))
espacios(6, lambda i: i.bit_count() >= 3 and i & 32)
for q in range(2, 9):
    sitios(q)
print("Uniformes comprobados en (4)", 7)
