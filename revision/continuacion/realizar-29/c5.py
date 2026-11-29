"""Tarea 4: control de la formula C5 y de la formula general J (con superposicion)."""
import os
import random
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import gamma, vertices, weight_at, DIRS


def series(arr, D):
    g, _ = gamma(arr, D)
    h = [0] * (D + 1)
    for e in g:
        h[sum(e)] += 1
    return h


def mul(p, q, D):
    r = [0] * (D + 1)
    for i, x in enumerate(p):
        if x and i <= D:
            for j, y in enumerate(q):
                if i + j <= D:
                    r[i + j] += x * y
    return r


def inv1my2(D):  # 1/(1-y)^2
    return [k + 1 for k in range(D + 1)]


def on_ray(v, c, i):
    rx, ry = v[0] - c[0], v[1] - c[1]
    ux, uy = DIRS[i]
    return rx * uy - ry * ux == 0 and rx * ux + ry * uy > 0, rx * ux + ry * uy


def J_poly(A, L, n):
    """G = 1 - y^n J como lista de coeficientes. J sobre la clausura de L subdividida por A."""
    c = (Fraction(L[0]), Fraction(L[1]))
    V = vertices(A + [L])
    G = {0: 1}

    def add(w, s):  # termino s * y^{-w} en J -> -s y^{n-w} en G
        G[n - w] = G.get(n - w, 0) - s
    add(weight_at(c, A), +1)
    for i in range(3):
        pts = sorted([(on_ray(v, c, i)[1], v) for v in V if on_ray(v, c, i)[0]])
        prev = c
        for _, v in pts:
            mid = ((prev[0] + v[0]) / 2, (prev[1] + v[1]) / 2)
            add(weight_at(mid, A), -1)
            add(weight_at(v, A), +1)
            prev = v
        far = (prev[0] + 1000 * DIRS[i][0], prev[1] + 1000 * DIRS[i][1])
        wf = weight_at(far, A)
        add(wf, -1)
        add(wf, +1)  # punto al infinito
    D = max(G) + 1
    return [G.get(k, 0) for k in range(D)]


def masses_on_L(A, L):
    c = (Fraction(L[0]), Fraction(L[1]))
    V = vertices(A + [L])
    ms = []
    for v in V:
        if weight_at(v, [L]) > 0:
            w = weight_at(v, A)
            if w > 0:
                ms.append(w)
    return ms


def transversal(L, A):
    return all(L[0] != x and L[1] != y and L[0] - L[1] != x - y for x, y, _ in A)


def run(N, generic, overlap, seed):
    random.seed(seed)
    stats = {"c5_ok": 0, "c5_fail": 0, "J_ok": 0, "J_fail": 0, "no_art": 0, "sum_ne_n": 0}
    fails = []
    done = 0
    while done < N:
        k = random.randint(2, 6)
        G = 40 if generic else 4
        A = [(random.randint(0, G), random.randint(0, G), random.randint(1, 3)) for _ in range(k)]
        if len(set((x, y) for x, y, _ in A)) < k:
            continue
        a = random.randint(1, 3)
        if overlap:
            x, y, _ = random.choice(A)
            t = random.randint(1, 3)
            L = random.choice([(x - t, y), (x, y - t), (x + t, y + t), (x + t, y), (x, y + t), (x - t, y - t)]) + (a,)
            if transversal(L, A):
                continue
        else:
            L = (random.randint(-2, G + 2), random.randint(-2, G + 2), a)
            if not transversal(L, A):
                continue
        if (L[0], L[1]) in [(x, y) for x, y, _ in A]:
            continue
        n = sum(w for _, _, w in A)
        D = n + a + 3
        HA = series(A, D)
        HAL = series(A + [L], D)
        if HA[n - 2] > 0:
            stats["no_art"] += 1
        ya = [0] * a + [1]
        qa = [1] * a
        lhs = HAL
        rJ = [x + y for x, y in zip(mul(ya, HA, D), mul(qa, mul(J_poly(A, L, n), inv1my2(D), D), D))]
        okJ = lhs == rJ
        stats["J_ok" if okJ else "J_fail"] += 1
        if not overlap:
            ms = masses_on_L(A, L)
            if sum(ms) != n:
                stats["sum_ne_n"] += 1
            t = len(ms)
            num = [0] * (n + 1)
            num[0] += 1
            for m in ms:
                num[n - m] -= 1
            num[n] += t - 1
            r5 = [x + y for x, y in zip(mul(ya, HA, D), mul(qa, mul(num, inv1my2(D), D), D))]
            ok5 = lhs == r5
            stats["c5_ok" if ok5 else "c5_fail"] += 1
            if not ok5 and len(fails) < 5:
                fails.append((A, L, ms))
        elif not okJ and len(fails) < 5:
            fails.append((A, L))
        done += 1
    return stats, fails


if __name__ == "__main__":
    for name, gen, ov, N in [("transversal, coords chicas (degenerado)", False, False, 500),
                             ("transversal, coords grandes (casi PG)", True, False, 500),
                             ("superpuesta con una recta vieja", False, True, 400)]:
        s, f = run(N, gen, ov, 7)
        print(name, s)
        for x in f:
            print("   falla:", x)
