"""Control independiente de PFAC. Solo usa la biblioteca estándar."""
from collections import defaultdict
from itertools import combinations
from math import prod

if not __debug__:
    raise RuntimeError("Las aserciones deben estar activas")


def vsub(x, y):
    return tuple(a-b for a, b in zip(x, y, strict=True))


def vadd(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


def lattice(rows, dim):
    # Base triangular por operaciones enteras unimodulares sobre filas.
    pivots = {}
    for v in rows:
        for k in range(dim):
            while v[k]:
                if k not in pivots:
                    pivots[k] = v
                    break
                a = pivots[k]
                q = a[k]//v[k]
                pivots[k], v = v, tuple(x-q*y for x, y in zip(a, v))
            else:
                continue
            break
    index = prod(abs(row[i]) for i, row in pivots.items()) if len(pivots) == dim else None
    return len(pivots), index


def project(c, v):
    assert sum(v) == 0
    assert all(v[i] == (i+1)*v[0] for i in range(c))
    return (v[0],) + v[c+1:]


def ordinary(p, c, phase):
    return tuple((phase-1)%c + j for a in p for j in range(a-1, -1, -1))


def hist(row, bound):
    a = [0]*(bound+1)
    for x in row:
        a[x] += 1
    return tuple(a)


def graph(p, c):
    w, b = sum(p), c+max(p)-2
    origin = (0, ordinary(p, c, 0))
    def profile(marks):
        return tuple(min(x+y-j for x, y in marks if x >= j) for j in range(1, w+1))
    def triangle(x, y):
        return {(x-i, y-j) for i in range(c) for j in range(c-i)}
    seed = {(sum(p[:i+1]), c-1) for i in range(len(p))}
    assert profile(seed) == origin[1]
    # Conservar una historia geométrica testigo para cada perfil alcanzado.
    witnesses = {origin: seed}
    order = [origin]
    paths = {origin: (0,)*(b+1)}
    incoming = defaultdict(list)
    tested = 0
    nmax = 0
    layers = []
    for k in range(w//c+1):
        for xs in combinations(range(c, w+1), k):
            if all(y-x >= c for x, y in zip(xs, xs[1:])):
                layers.append((xs, set().union(*(triangle(x, 0) for x in xs))))
    for source in order:
        phase, u = source
        new_phase = (phase+1)%c
        h0 = hist(ordinary(p, c, new_phase), b)
        old = {(x, y+1) for x, y in witnesses[source] if y < b}
        cover = set().union(*(triangle(x, y) for x, y in old if y < c))
        nseg = 1+sum(y != x-1 for x, y in zip(u, u[1:]))
        nmax = max(nmax, nseg)
        assert nseg <= 1+(2*w+b-2*c)//c
        for xs, tr in layers:
            tested += 1
            compatible = tr.isdisjoint(cover)
            assert compatible == all(min(u[x-c:x]) >= c-1 for x in xs)
            if not compatible:
                continue
            marks = old | {(x, 0) for x in xs}
            a = [b+1]*(w+1)
            for j in range(w-1, -1, -1):
                a[j] = 0 if j+1 in xs else 1+min(a[j+1], u[j])
            if max(a[:-1]) > b:
                assert not marks or max(x for x, y in marks) < w or max(profile(marks)) > b
                continue
            v = profile(marks)
            assert v == tuple(a[:-1])
            target = (new_phase, v)
            cost = vsub(hist(v, b), h0)
            incoming[target].append((source, cost))
            if target not in witnesses:
                order.append(target)
                witnesses[target] = marks
                paths[target] = vadd(paths[source], cost)
    reverse = [origin]
    good = {origin}
    for t in reverse:
        for s, cost in incoming[t]:
            if s not in good:
                reverse.append(s)
                good.add(s)
    arcs = sum(len(incoming[t]) for t in good)
    rows = (project(c, vsub(vadd(paths[s], cost), paths[t])) for t in reverse
            for s, cost in incoming[t])
    rank, index = lattice(rows, max(p)-1)
    if w >= 3*c+1:
        assert (rank, index) == (max(p)-1, 1)
    print(c, p, len(order), len(good), arcs, tested, nmax, rank, index)


if __name__ == "__main__":
    print("c  lista  alcanzables  componente  arcos  ensayos  tramos  rango  índice")
    for c, p in [(2, (3, 3)), (2, (3, 4)), (2, (4, 3)), (2, (3, 3, 3)), (3, (4, 4))]:
        graph(p, c)
