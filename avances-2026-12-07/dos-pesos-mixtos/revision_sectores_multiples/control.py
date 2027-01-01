"""Comprobación por cajas de sectores y por divisores de los máximos."""
from itertools import product
from random import Random


def le(a, b):
    return all(x <= y for x, y in zip(a, b))


def step(t, i):
    q = list(t)
    q[i] += 1
    return tuple(q)


def cone(r):
    return {(i, j, r-i-j) for i in range(r+1) for j in range(r-i+1)}


def divisors(top):
    return {v for u in top for v in product(*(range(x+1) for x in u))}


def profile(A, d):
    ans = [0]*(d+1)
    for t in A:
        ans[sum(t)] += 1
    return ans


def maxima(A):
    return {t for t in A if not any(step(t, i) in A for i in range(3))}


rng = Random(176)
for d in range(2, 9):
    D = d+3
    top = sorted(cone(d))
    whole = sorted(set().union(*(cone(r) for r in range(d+2))))
    counts = [0]*6
    for k in range(600):
        # Cada coordenada tiene una función creciente de valores disjuntos.
        values = list(range(3*(d+2)))
        rng.shuffle(values)
        scales = [sorted(values[i::3]) for i in range(3)]
        s = {t: max(range(3), key=lambda i: scales[i][t[i]]) for t in whole}
        T = {v for v in top if rng.randrange(4) == 0}
        if not T:
            continue
        G = divisors(T)
        F = {t for t in whole if sum(t) <= d and t not in G}
        Q = set(whole)-{step(t, s[t]) for t in whole}
        choice = sorted(Q-G)
        rng.shuffle(choice)
        A = []
        remain = D
        for u in choice:
            r = D-sum(u)
            if r > remain or any(sum(map(max, u, v)) < d+2 for v in A):
                continue
            A.append(u)
            remain -= r
            if len(A) == 1+k%4:
                break
        weights = [D-sum(u) for u in A]+[1]*remain
        C = {t for t in whole if any(le(a, t) for a in A)}
        J = set(whole)-C-{step(t, s[t]) for t in F-C}
        a = all(step(step(v, s[v]), i) in C or s[step(v, i)] == s[v]
                for v in F-C if sum(v) < d for i in range(3))
        b = all(any(step(v, i) in J for i in range(3)) for v in F & J)
        strong = all(any(step(v, i) in J and s[step(v, i)] == s[v]
                         for i in range(3)) for v in F & J)
        new = maxima(J)
        assert a == (J == divisors(new))
        assert (a and b) == (J == divisors(new) and all(sum(t) == d+1 for t in new))
        cuts = [sum(weights[:i]) for i in range(1, len(weights))]
        R = profile(divisors([(q-1, D-q-1) for q in cuts]), d+1)
        target = profile(G, d)
        counts[0] += 1
        counts[1] += len(A) >= 2
        counts[2] += not a
        counts[3] += a and not b
        for w in range(1, 6):
            target = [0]+target
            for i, x in enumerate(R):
                target[i] += x
            if w == 1:
                assert profile(J, d+1) == target
            if not (a and b):
                continue
            T2 = {tuple(x+(w-1)*(s[t] == i) for i, x in enumerate(t)) for t in new}
            actual = profile(divisors(T2), d+w)
            assert all(x <= y for x, y in zip(actual, target))
            assert (actual == target) == (w == 1 or strong)
        counts[4] += a and b and not strong
        counts[5] += a and strong
    print('d =', d, 'total, varios centros, falla A, falla B tras A, solo uno, todos =', *counts)
