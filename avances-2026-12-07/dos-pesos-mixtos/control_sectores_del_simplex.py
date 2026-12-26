"""Enumeración ascendente de firmas y reconstrucción por caja y tres caminos."""
from itertools import combinations, product
from functools import cache
from random import Random


@cache
def layer(l):
    return tuple((x, y, l-x-y) for x in range(l+1) for y in range(l-x+1))


@cache
def sub(u, i):
    return tuple(x-(j == i) for j, x in enumerate(u))


def step(u, i, k=1):
    return tuple(x+k*(j == i) for j, x in enumerate(u))


def le(t, u):
    return all(x <= y for x, y in zip(t, u))


def all_maps(n):
    if n < 0:
        yield {}
        return
    for f in all_maps(n-1):
        opts = [[i for i in range(3) if all(f[sub(v, j)] == i
                                             for j in range(3) if i != j and v[j])]
                for v in layer(n)]
        for labels in product(*opts):
            yield f | dict(zip(layer(n), labels))


def check(f, L):
    image = {step(v, i) for v, i in f.items()}
    assert len(image) == len(f)
    whole = set(f) | set(layer(L))
    Y = whole-image
    last = Y & set(layer(L))
    centers = [b for b in last if all(not b[i] or sub(b, i) in Y for i in range(3))]
    assert centers
    for b in centers:
        rule = {}
        p = tuple(x-1 for x in b)
        while min(p) >= 0:
            i = f[p]
            for t in product(*(range(x+1) for x in p)):
                if t[i] == p[i]:
                    rule[t] = i
            p = sub(p, i)
        arms = []
        for k in range(3):
            P = sorted((v for v in last if v[k] < b[k]), key=lambda v: -v[k])
            assert len(P) == b[k]
            for u, v in zip([b]+P, P):
                assert v[k] == u[k]-1 and le(sub(u, k), v)
                assert sub(u, k) in Y
            arms.append(P)
        for v in f:
            active = [i for i in range(3) if v[i] >= b[i]]
            if len(active) == 1:
                rule[v], = active
            elif len(active) == 2:
                i, j = active
                k = 3-i-j
                h = v[i]+v[j]-b[i]-b[j]
                rule[v] = i if arms[k][h][i] <= v[i] else j
        assert rule == f
        # Toda entrada a un cono con raíz bajo el centro forma un rectángulo.
        for a in image:
            if not le(a, b):
                continue
            pin = [v for v in f if le(a, step(v, f[v])) and not le(a, v)]
            i = f[pin[0]]
            assert all(f[v] == i and v[i] == a[i]-1 and
                       all(v[j] < b[j] for j in range(3)) for v in pin)
            assert len(pin) == len({v[(i+1)%3] for v in pin})*len({v[(i+2)%3] for v in pin})
    return Y


def down(T):
    return {v for t in T for v in product(*(range(x+1) for x in t))}


def inflate(f, n, rng):
    T = [v for v in layer(n) if rng.randrange(2)]
    if not T:
        return None
    J = down(T)
    term = {v for v in J if step(v, f[v]) not in J}
    works = all(any(step(v, j) in J and f[step(v, j)] == f[v]
                    for j in range(3)) for v in term if sum(v) < n)
    for k in (1, 3):
        extra = down({step(t, f[t], k) for t in T})-J
        allowed = {step(v, f[v], q) for v in term for q in range(1, k+1)}
        assert len(allowed) == k*len(term) and extra <= allowed
        assert (extra == allowed) == works
    return int(works)


def obstruction(A, n):
    q = tuple(sorted(x)[1] for x in zip(*A))
    return (sum(q) <= n and
            all(sum(x > y for x, y in zip(v, q)) == 1 for v in A))


rng = Random(319)
for n in range(4):
    Y3 = set()
    stats = [0, 0]
    count = 0
    for f in all_maps(n):
        Y = check(f, n+1)
        if n <= 2:
            Y3.update(combinations(sorted(Y), 3))
        ans = inflate(f, n, rng)
        if ans is not None:
            stats[ans] += 1
        count += 1
    print('n =', n, 'firmas =', count, 'inflado, fallos y éxitos =', *stats)
    if n <= 2:
        triples = list(combinations(sorted(set(f) | set(layer(n+1))), 3))
        for A in triples:
            assert (A not in Y3) == obstruction(A, n)
        print('ternas =', len(triples), 'imposibles =', len(triples)-len(Y3))

for n in range(7):
    count = sum(1 for _ in all_maps(n))
    assert 2*count == 3*(6**n+2**n)
    print('recuento n =', n, 'firmas =', count)
