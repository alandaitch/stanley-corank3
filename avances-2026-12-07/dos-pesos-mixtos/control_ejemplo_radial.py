"""Verificación por divisores y por el numerador de la geometría."""
from collections import Counter
from itertools import permutations
from math import comb


def simplex(n):
    return {(i, j, n-i-j) for i in range(n+1) for j in range(n+1-i)}


def move(t, i, k):
    v = list(t)
    v[i] += k
    return tuple(v)


def cone(t):
    return min(t) >= 8


def lift(t, k):
    return move(t, t.index(max(t)), k)


def divisors(top, n):
    layers = [None]*n + [top]
    for l in range(n, 0, -1):
        layers[l-1] = {move(t, i, -1) for t in layers[l]
                       for i, a in enumerate(t) if a}
    return layers


def target(r, w):
    n = r+24+w
    num = Counter({0: 1})
    num[n-r-w] -= 1
    num[n-4] -= 6
    num[n-2] -= comb(r+24, 2)-comb(r, 2)-6*comb(4, 2)
    if w:
        num[n-1-w] -= 24
        num[n-w] += 24
    return [sum(c*comb(l-i+2, 2) for i, c in num.items() if i <= l)
            for l in range(n-2)]


for r in range(5, 13):
    d = r+21
    beta = set(permutations((6, 7, r+7)))
    ext = {move(b, i, 1) for b in beta for i in range(3)}
    ext.update(permutations((d, 0, 0)))
    top = {t for t in simplex(d) if not cone(t)} - ext
    old = divisors(top, d)
    assert list(map(len, old)) == target(r, 0)
    assert simplex(24)-old[24] == {(8, 8, 8)}
    blocks = 0
    for e in range(25):
        for a in range(e+1):
            if (a, e-a, 24-e) in old[24]:
                continue
            for i in (0, 1):
                t = move((a, e-a, d+2-e), i, -1)
                assert min(t[:2]) > 0
                assert (t[0]-1, t[1]-1, t[2]) in beta-old[d-1]
                blocks += 1
    assert blocks == 2
    first = {t for t in simplex(d+1) if not cone(t)} - {lift(t, 1) for t in ext}
    for w in range(1, 7):
        new = divisors({lift(t, w-1) for t in first}, d+w)
        assert list(map(len, new)) == target(r, w)
    print('r =', r, 'cortes bloqueados por plano =', blocks,
          'perfiles verificados de peso 0 a 6')
