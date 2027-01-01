"""Retirada de caras y cotejo con una búsqueda directa entre palabras."""
from itertools import product, permutations, combinations
from functools import cache
from random import Random


def le(v, b):
    return all(x <= y for x, y in zip(v, b))


def shift(v, i, step=1):
    p = list(v)
    p[i] += step
    return tuple(p)


def disjoint(u, v, l):
    return sum(map(max, u, v)) > l


@cache
def box(b):
    return tuple(product(*(range(x+1) for x in b)))


@cache
def sheet(b, i):
    return tuple(t for t in box(b) if t[i] == b[i])


def exists(d, G, centers, strong):
    L = d+1
    ban = {(shift(t, i, -1), i) for t in centers for i in range(3) if t[i]}
    C = {v for t in centers for v in box((L,)*3) if le(t, v)}
    F = {v for v in box((L,)*3) if sum(v) <= d and v not in G and v not in C}

    def test_b(i, p, b):
        if p is None:
            return True

        def hit(t):
            m = shift(t, i, -1)
            return not p[i] or not le(m, b) or m in G

        def extend(v, j):
            u = shift(v, j)
            if u in C:
                return False
            return hit(u) if v[j] < p[j] else not strong

        for v in sheet(p, i):
            if v in F and hit(v) and not any(extend(v, j) for j in range(3) if j != i):
                return False
        return True

    def test_a(i, b):
        for v in sheet(b, i):
            if (v, i) in ban:
                return False
            if v in F and sum(v) < d:
                for j in range(3):
                    if j != i and v[j] == b[j] and shift(shift(v, i), j) not in C:
                        return False
        return True

    @cache
    def walk(b, prev):
        if max(b) < 0:
            return True
        for i in range(3):
            if b[i] < 0 or not test_a(i, b) or not test_b(i, prev[i], b):
                continue
            if not b[i] and not test_b(i, b, b):
                continue
            save = prev[:i]+(b,)+prev[i+1:]
            if walk(shift(b, i, -1), save):
                return True
        return False
    return walk((L,)*3, (None,)*3)


def assignments(d):
    pts = [v for v in box((d+1,)*3) if sum(v) <= d+1]
    seen = set()

    def visit(b, f):
        if not f.keys() >= set(pts):
            for i in range(3):
                g = {t: i for t in pts if t[i] == b[i] and le(t, b)}
                yield from visit(shift(b, i, -1), f | g)
        else:
            key = tuple(f[t] for t in pts)
            if key not in seen:
                seen.add(key)
                yield {v: shift(v, f[v]) for v in pts}
    return list(visit((d+1,)*3, {}))


def explicit(d, G, centers, maps):
    pts = set(maps[0])
    F = {v for v in pts if sum(v) <= d and v not in G}
    C = {v for v in pts if any(le(a, v) for a in centers)}
    ans = 0
    for move in maps:
        if not centers.isdisjoint(move.values()):
            continue
        J = (pts-C)-{move[v] for v in F-C}
        top = {v for v in J if sum(v) == d+1}
        if J != set().union(*(box(t) for t in top)):
            continue
        ans = 1
        covered = set().union(*(box(move[t]) for t in top))
        if all(move[v] in covered for v in J):
            return 2
    return ans


rng = Random(336)
for d in (1, 2):
    maps = assignments(d)
    points = sorted(maps[0])
    hist = [0]*3
    for _ in range(160):
        top = [t for t in points if sum(t) == d and rng.randrange(2)]
        if not top:
            continue
        G = set().union(*(box(t) for t in top))
        centers = set()
        free = d+3
        for t in rng.sample(points, len(points)):
            if t in G or d+3-sum(t) > free or rng.randrange(3):
                continue
            if all(disjoint(v, t, d+1) for v in centers):
                centers.add(t)
                free -= d+3-sum(t)
        r = explicit(d, G, centers, maps)
        assert exists(d, G, centers, False) == (r >= 1)
        assert exists(d, G, centers, True) == (r == 2)
        hist[r] += 1
    print('d =', d, 'firmas distintas =', len(maps), 'ninguno, solo uno, todo peso =', hist)


for c in (2, 3, 4):
    pts = box((1,)*c)
    for n in range(1, c+2):
        count = bad = 0
        for A in combinations(pts, n):
            obstruction = any(all(all(x[i] > y[i] for j, y in enumerate(T) if j != i)
                                  for i, x in enumerate(T)) for T in permutations(A, c))
            ban = {(shift(t, i, -1), i) for t in A for i in range(c) if t[i]}
            b = (1,)*c
            while min(b) >= 0:
                options = [i for i in range(c) if all((t, i) not in ban for t in sheet(b, i))]
                if not options:
                    break
                b = shift(b, rng.choice(options), -1)
            assert obstruction == (min(b) >= 0)
            count += 1
            bad += obstruction
        print('ejes =', c, 'centros =', n, 'total =', count, 'obstrucciones =', bad)
