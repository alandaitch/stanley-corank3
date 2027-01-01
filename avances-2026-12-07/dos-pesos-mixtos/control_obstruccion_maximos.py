"""Recorrido inverso en el plano proyectivo ternario. Python 3.12, con aserciones."""
from itertools import product, combinations
from collections import Counter

assert __debug__
puntos = tuple(v for v in product(range(3), repeat=3) if next(filter(bool, v), 0) == 1)
n = len(puntos)
todo = (1 << n) - 1
rectas = tuple(sum(1 << i for i, v in enumerate(puntos)
                   if sum(x*y for x, y in zip(v, d)) % 3 == 0) for d in puntos)
assert n == 13 and len(set(rectas)) == 13
assert all(L.bit_count() == 4 for L in rectas)
assert all((L & M).bit_count() == 1 for L, M in combinations(rectas, 2))
assert sum(L.bit_count() - 1 for L in rectas) == 39


def agregar(t, i, P, Q):
    """Una letra vertical es negativa. Una horizontal es positiva."""
    r = []
    for z in t[:i] + (t[i] + Q, P, -Q, t[i+1] - P) + t[i+2:]:
        if z == 0:
            continue
        if r and z * r[-1] > 0:
            assert not (abs(z) & abs(r[-1]))
            r[-1] += z
        else:
            r.append(z)
    assert r[0] < 0 < r[-1]
    return tuple(r)


def recorrer(t, bloques, minimo, k, cuenta):
    cuenta[k] += 1
    x = 0
    y = n
    for i in range(0, len(t), 2):
        V, H = -t[i], t[i+1]
        y -= V.bit_count()
        for j, L in enumerate(bloques):
            e = x + y + L.bit_count()
            if e < minimo or L & ~(V | H):
                continue
            Q = L & V
            while Q:
                P = L ^ Q
                if P and not (P & ~H):
                    otros = bloques[:j] + bloques[j+1:]
                    nuevos = tuple(C for C in (P, Q) if C.bit_count() > 1)
                    recorrer(agregar(t, i, P, Q), otros + nuevos, e, k+1, cuenta)
                Q = (Q-1) & L & V
        x += H.bit_count()


def columnas():
    orden = '011 112 010 100 120 110 102 012 101 121 001 122 111'.split()
    indices = [puntos.index(tuple(map(int, x))) for x in orden]
    assert len(set(indices)) == len(indices) == n
    anterior = []
    listas = []
    for i, p in enumerate(indices[:-1]):
        alturas = sorted(sum(1 for h in indices[i+1:] if L >> h & 1)
                         for L in rectas if L >> p & 1)
        alturas = [d for d in alturas if d]
        listas.append(''.join(map(str, alturas)))
        actual = [sum(alturas[:j+1]) for j in range(len(alturas))
                  for _ in range(alturas[j])]
        assert len(actual) == n-i-1
        assert all(a <= b+1 for a, b in zip(anterior, actual))
        anterior = actual
    print('Columnas', ' '.join(listas))


def programa():
    L = rectas[0]
    a = L & -L
    b = (L ^ a) & -(L ^ a)
    total = Counter({0: 1})
    for P in (a, a | b):
        Q = L ^ P
        cuenta = Counter()
        inicio = agregar((-todo, todo), 0, P, Q)
        bloques = rectas[1:] + tuple(C for C in (P, Q) if C.bit_count() > 1)
        recorrer(inicio, bloques, 4, 1, cuenta)
        total.update(cuenta)
        print('Tamaño horizontal', P.bit_count(), sorted(cuenta.items()))
    print('Nodos', sum(total.values()))
    print('Máxima profundidad', max(total))


if __name__ == '__main__':
    programa()
    columnas()
