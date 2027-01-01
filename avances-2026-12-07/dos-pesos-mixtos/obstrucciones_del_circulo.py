"""Ensayos de OBCCX con Python 3.10 o posterior, -B y aserciones activas."""
from collections import Counter
from itertools import combinations, permutations, repeat
from math import gcd
from pathlib import Path
from random import Random
from runpy import run_path

R = Random(20270101)
tot = Counter()
mosaico = run_path(str(Path(__file__).resolve().parent /
                      'revision_mosaicos_de_rombos' / 'revision.py'))


def ternas(m):
    return [z for z in combinations(range(m), 3) if sum(z) % m == 0]


def auto(m):
    T = ternas(m)
    return {f for f in permutations(range(m))
            if all((f[a]+f[b]+f[c]) % m == 0 for a, b, c in T)}


def afines(m):
    return {tuple((u*x+t) % m for x in range(m)) for u in range(m)
            if gcd(u, m) == 1 for t in range(m) if 3*t % m == 0}


def diferencias(m):
    # Una arista por comparación efectiva de ternas.
    g = [set() for _ in range(m)]
    for x, y in combinations(range(m), 2):
        z = (-1-x-y) % m
        if len({(x+1) % m, y, z}) == len({x, (y+1) % m, z}) == 3:
            g[x].add(y)
            g[y].add(x)
    if m in grafos:
        for x, Y in grafos[m].items():
            assert set(Y) <= g[x]
        g = [grafos[m].get(x, []) for x in range(m)]
    vistos = set()
    pila = [0]
    while pila:
        x = pila.pop()
        if x not in vistos:
            vistos.add(x)
            pila.extend(g[x])
    assert vistos == set(range(m))
    tot['conexos'] += 1


def casi(h, excepcion=None):
    m = 6*h+1
    C = 16*m*m
    def X(i):
        return m if abs(i) == 1 else abs(i)
    w = {i % m: C+i for i in range(-3*h, 3*h+1)}
    W = {i % m: C+3*X(i)+(i > 0)-(i < 0) for i in range(-3*h, 3*h+1)}
    for tabla in (w, W):
        assert len(set(tabla.values())) == m
        assert all(4*m*abs(x-C) < C for x in tabla.values())
    if excepcion:
        for f in excepcion:
            assert not (w[f[2]] <= w[f[-1]] and w[f[-2]] <= w[f[1]])
        tot['simultaneas'] += len(excepcion)
    else:
        for u in range(1, m):
            if gcd(u, m) > 1:
                continue
            assert not (w[2*u % m] <= w[-u % m] and w[-2*u % m] <= w[u % m])
            assert any(W[2*u*r % m] > W[-u*r % m] for r in range(1, 2*h, 2))
            tot['simultaneas'] += 1
            tot['un_lado'] += 1


def borde(k, w):
    m = 3*k
    a = w[k]
    cortes = {0, a}
    ventanas = []
    for r in range(1, k):
        a += w[(k-2*r+1) % m]
        b, c = w[(k-2*r) % m], w[k+r]
        cortes.add(a)
        ventanas.extend([(a, a+c), (a+b, a+b+c)])
        a += b+c
        cortes.add(a)
    a += w[(1-k) % m]
    cortes.add(a)
    a += w[-k % m]
    cortes.add(a)
    assert a == sum(w)
    assert len(cortes) == m-(k-1)+1
    assert all(any(l <= t <= h for t in cortes) for l, h in ventanas)
    return set(ventanas)


def extraordinarias(k):
    m = 3*k
    U, V = 100*m, 10*m
    rangos = [(s, s+m-4) for s in (0, 2*V, 2*U, 2*V+2*U)]
    for i in range(1, k):
        for x, y in permutations((i, i+k, i+2*k), 2):
            E, F = {x, -2*x % m}, {y, -2*y % m}
            if E & F:
                continue
            w = [U if z in E else V if z in F else 1 for z in range(m)]
            assert any(all(max(a, l) > min(b, h) for l, h in rangos)
                       for a, b in borde(k, w))
            tot['parejas_especiales'] += 1


def sitios(m, d):
    M = d*m
    G = mosaico['agrupar'](M)
    P = mosaico['piezas'](G, M, (R.randrange(2) for _ in range(M)), repeat(0))
    _, F = mosaico['etiquetas'](P, M)
    return {f[::d] for f in F if len(set(f[::d])) == 3}


def suprimir(m):
    base = sitios(m, 1)
    for d in (2, 3, 4):
        assert sitios(m, d) == base
        tot['reducciones'] += 1
        tot['sitios_reducidos'] += len(base)
    if m % 3 == 0 and m >= 15:
        w = [1 << i for i in range(m)]
        limites = set()
        for f in base:
            if f.count(2) == 1:
                x = sum(b for b, i in zip(w, f) if i == 1)
                limites.add((x, x+w[f.index(2)]))
        assert limites == borde(m//3, w)
        tot['intervalos'] += len(limites)


if __name__ == '__main__':
    ejemplos = {4: (1, 0, 2, 3), 5: (0, 1, 3, 2, 4), 6: (0, 2, 1, 3, 5, 4),
                7: (0, 1, 4, 5, 2, 3, 6), 9: (0, 1, 5, 6, 7, 2, 3, 4, 8)}
    grafos = {10: {0: [2, 3, 5, 6, 7], 2: [9], 3: [1], 6: [4, 8]},
              11: {0: [2, 3, 4, 6, 7, 8], 2: [10], 3: [1, 5], 4: [9]},
              12: {0: [2, 3, 4, 6, 7, 8, 9], 2: [5, 11], 3: [1], 4: [10]}}
    for m in range(4, 10):
        A, B = auto(m), afines(m)
        assert B <= A
        assert (A == B if m == 8 else ejemplos[m] in A-B)
        print('m', m, 'automorfismos', len(A), 'afines', len(B))
        if m == 7:
            casi(1, A)
    for m in range(10, 121):
        diferencias(m)
    for h in range(2, 301):
        casi(h)
    for k in range(5, 62, 2):
        extraordinarias(k)
    for m in range(4, 31):
        suprimir(m)
    print(dict(tot))
