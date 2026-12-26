"""Control cruzado del §3 de la revisión del ejemplo radial."""
from itertools import permutations
from math import comb


def step(p, i):
    a = list(p)
    a[i] += 1
    return tuple(a)


def outside(l):
    return {(x, y, l-x-y) for x in range(l+1) for y in range(l-x+1)
            if min(x, y, l-x-y) < 8}


def below(S):
    return {tuple(t[j]-(j == i) for j in range(3))
            for t in S for i in range(3) if t[i]}


def check(r):
    d = r+21
    R = r+7

    def color(t):
        return int((t[0] < 8 <= t[1]) or (t[0] == 8 and t[1] >= R))

    F = {step(t, i) for t in permutations((6, 7, R)) for i in range(3)}
    F.update(permutations((d, 0, 0)))
    T = outside(d)-F
    B = {step(t, color(t)) for t in T}
    V = outside(d+1)-{step(t, color(t)) for t in F}
    V.remove((7, 8, R))
    V.add((6, 9, R))
    assert B <= V and len(B) == len(T)
    for t in T:
        i = color(t)
        j = 1-i
        assert all(color(q) == i for q in T if q[j] <= t[j] and q[2] <= t[2])
        assert not any(q[i] and q[j] <= t[j] and q[2] <= t[2] for q in V-B)
    S = V
    for l in range(d+1, -1, -1):
        assert len(S) == len(outside(l)) - {d+1: 18, d: 6}.get(l, 0)
        S = below(S)
    repeat = below({step(t, color(t)) for t in V})
    wanted = comb(d+3, 2)-comb(d+1-24+2, 2)-6
    assert V <= repeat and len(repeat-V) == 11 and wanted-len(repeat) == 1
    print('r =', r, 'caras =', len(V), 'al repetir =', len(repeat), 'requeridas =', wanted)


for size in range(5, 19):
    check(size)
