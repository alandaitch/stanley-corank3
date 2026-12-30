"""Control de PDP1. Coordenadas x desde cero, t hacia abajo."""
from collections import Counter


stats = Counter()


def hist(band, M, c, tag=None, show=False):
    H = len(band)
    prior = [10**6] * (2*M+1)
    q = Counter()
    ages = []
    for t, marks in enumerate(band):
        cur = [10**6] * (2*M+1)
        for x in reversed(range(2*M)):
            cur[x] = 0 if x in marks else min(cur[x+1], prior[x])+1
            assert 0 <= cur[x] <= c
            if t == 0:
                assert cur[x] <= 1
            q[cur[x]] += 1
        if show:
            ages.append(cur[:-1])
        prior = cur
    assert q[1] == 2*q[0]
    if tag is not None:
        stats[tag] += 1
        stats["celdas"] += H*2*M
    return (q, ages) if show else q


def ordinary(M, d):
    return [set(range(1, 2*M, 2))]+[set()]*(d-1)


def regular(M, d):
    return Counter((x+y for i in range(M) for x in (0, 1) for y in range(d)))


def pulse(M, c, j, sign):
    start = 2 if sign > 0 else c
    base = [set() for _ in range(2*c)]
    for h in range(-M+j+1, j+1):
        if h < 0:
            rows = (0, c)
        elif h == 0:
            rows = (c-2, c)
        elif sign > 0:
            rows = (2*c-2*h, 2*c-2)
        else:
            rows = (c-2*h-2, c)
            if h == 1:
                rows += (c-2,)
        for t in rows:
            base[t].add(2*(j-h)+1)
    band = ordinary(M, start)+base*3+ordinary(M, 2)
    q = hist(band, M, c, "pulsos")
    expected = regular(M, start)+regular(6*M, c)+regular(M, 2)
    for k, n in regular(1, 2).items():
        expected[k] -= n*3*sign
        expected[k+2*j] += n*3*sign
    assert q == expected


def series(M, c):
    T = 2*c-2
    base = [set() for _ in range(T)]
    base[0].add(2*M-1)
    base[c-1].add(2*M-1)
    for h in range(1, M):
        base[((h-1)*(c-2)-1)%T].add(2*(M-h)-1)
    guard = ordinary(M, 2)
    for end in range(T):
        mid = [guard[0], set(), base[1] | base[2]]+base[3:]+2*base+base[:end]
        bottom = [guard[0]-mid[-1], mid[-1], set()]+guard
        q = hist(guard+mid+bottom, M, c, "cierres")
        p = hist(guard+mid+base[end:]+base[:end]+bottom, M, c, "cierres")
        q.update(regular(2, c-1))
        q.update(regular((M-1)*2, c))
        q.subtract(regular(M-1, 2))
        assert p == q


def patch(M, B, width, height, marks):
    assert width <= 2*M
    body = [set() for _ in range(height)]
    for x, y in marks:
        body[height-y-1].add(x+2*M-width)
    for k in range(0, height, 2):
        body[k].update(range(1, 2*M-width, 2))
    return hist(ordinary(M, 2)+body+ordinary(M, 2), M, B, "piezas")


def fixed(M):
    q = patch(M, 2, 6, 6,
              [(x+i, y+i) for x in (0, 3) for y in (0, 3) for i in (1, 2)])
    assert q[0] == M*5-1
    q = patch(M, 2, 8, 8,
              [(x, y) for y in range(1, 8) for x in range(1, 8) if (x-y)%3 == 0])
    assert q[0] == M*6+1
    q = patch(M, 4, 4, 10, [(x, y+t) for t in (0, 5)
                            for x, y in [(1, 1), (2, 2), (1, 4), (3, 4)]])
    assert q[3] == q[4] == 2
    q = patch(M, 3, 6, 6, [(1, 1), (4, 1), (2, 2), (5, 3),
                            (1, 4), (3, 4), (5, 5)])
    p = patch(M, 3, 2, 6, [(1, 2), (1, 5)])
    assert (q[3], p[3]) == (3, 2)
    for d in range(6, 70, 2):
        q = patch(M, d, 6, d+2,
                  [(1, y) for y in range(1, d+2, 2) if y != 3]
                  + [(2, 3), (3, 1), (5, 2), (5, d+1)])
        assert (q[d], q[d-1]) == (2, 3)
    for d in range(4, 70):
        n = d+3*(d%2)
        q = patch(M, d, 2, n, [(1, n-1), (1, d-1)])
        assert q[d] == 1


if __name__ == "__main__":
    for M in (4, 5, 10, 33):
        fixed(M)
    for c in range(3, 36):
        lower = max(4, c+1 if c%2 else c//2+1)
        for M in (lower, lower+3):
            if c%2:
                series(M, c)
            for j in range(1, c//2):
                for sign in (-1, 1):
                    pulse(M, c, j, sign)
    print(dict(stats))
