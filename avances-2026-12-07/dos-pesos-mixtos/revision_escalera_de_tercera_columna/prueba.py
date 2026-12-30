"""Revisión de ETC. Se ensayan piezas en cinco columnas de fases arbitrarias."""
from collections import Counter
from itertools import product
from math import gcd

stats = Counter()


def piece(c, r, s, u):
    a = c-r
    b = c+r
    bottom = [s-u, 0, -r-s, -2*r-s, -2*r-s+u]
    top = [s-u, 2*c-s, c+a, 2*a-s, -2*r-s+u]
    before = [((k+1)*b+t)%c for k, t in enumerate(bottom)]
    after = [((k+1)*b+t)%c for k, t in enumerate(top)]
    assert before[2] == before[3] and (before[1]-before[2])%c == s
    assert [before[k] for k in [0, 2, 1, 3, 4]] == after
    marks = {(2*b+s, c-s), (2*b+c, c), (3*b+c, a-s)}
    for k in range(5):
        for y in range(bottom[k], -4*b, -c):
            marks.add(((k+1)*b, y))
        for y in range(top[k], 6*b, c):
            marks.add(((k+1)*b, y))
    v = [10**10]*(5*b+2)
    q = Counter()
    for y in range(5*b, -3*b-1, -1):
        for x in range(5*b, 0, -1):
            v[x] = 0 if (x, y) in marks else 1+min(v[x], v[x+1])
            if y > 3*b:
                continue
            k = (x-1)//b
            if bottom[k] < y <= top[k]:
                q[v[x]] += 1
            else:
                phase = top[k] if y > top[k] else bottom[k]
                assert v[x] == (phase-y)%c+(-x)%b
    target = Counter(i+j for i in range(c) for j in range(b) for _ in range(6))
    assert q == target
    stats['piezas'] += 1
    stats['celdas'] += 5*b*(6*b+1)


def rule(c, g, s, t):
    b = 2*c-g
    r = b-c
    assert gcd(b, c) == g

    def direct(x, y, z):
        h = (z-y-b-1)%c+1
        v = (x-y-b)%c
        return v <= h

    if direct(s, 0, t):
        stats['directo'] += 1
    elif t:
        assert t < s < r
        assert direct(s, t, 0)
        assert direct(t, 0, s)
        stats['rodeo'] += 1
    else:
        assert 0 < s < r and c-r == g
        stats['triple'] += 1


for c in range(3, 14):
    for r in range(2, c):
        for s in range(1, r):
            for u in (c-r, c):
                piece(c, r, s, u)
for c in range(2, 101):
    for g in range(1, c):
        if c%g == 0:
            for s, t in product(range(g, c, g), range(0, c, g)):
                rule(c, g, s, t)

print(dict(stats))
