"""Matroides de rango 3 a partir de planos proyectivos/afines, engrosadas.
Formula cerrada: N(x) = x^n - sum_{lineas H} x^{a(H)} + sum_j (d_j - 1) x^{a_j} - t,
h(M) = coeficientes invertidos de N(x)/(x-1)^3."""
import sys, itertools, random, time
from scanz import run_z3


def lines_from_points(pts, q):
    """Todas las lineas (incluye las de 2 puntos) de un conjunto de puntos de PG(2,q)."""
    m = len(pts)
    def det(u, v, w):
        return (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0]) + u[2] * (v[0] * w[1] - v[1] * w[0])) % q
    seen = set(); lines = []
    for i in range(m):
        for j in range(i + 1, m):
            L = [i, j] + [k for k in range(m) if k != i and k != j and det(pts[i], pts[j], pts[k]) == 0]
            key = frozenset(L)
            if key not in seen:
                seen.add(key); lines.append(sorted(L))
    return lines


def proj_plane(q):
    pts = []
    for v in itertools.product(range(q), repeat=3):
        if any(v):
            first = next(x for x in v if x)
            if first == 1:
                pts.append(v)
    return pts


def hvec3(m, lines, a):
    n = sum(a)
    d = [0] * m
    for L in lines:
        for j in L:
            d[j] += 1
    N = [0] * (n + 1)
    N[n] += 1
    for L in lines:
        N[sum(a[j] for j in L)] -= 1
    for j in range(m):
        N[a[j]] += d[j] - 1
    t = 1 - m - len(lines) + sum(d)
    N[0] -= t
    num = N
    for _ in range(3):
        qv = [0] * (len(num) - 1)
        carry = 0
        for i in range(len(num) - 1, 0, -1):
            carry = num[i] + carry
            qv[i - 1] = carry
        assert num[0] + carry == 0
        num = qv
    return num[::-1]


if __name__ == "__main__":
    which = sys.argv[1]; q = int(sys.argv[2]); seed = int(sys.argv[3]); amax = int(sys.argv[4]); reps = int(sys.argv[5]); timeout = int(sys.argv[6])
    pts = proj_plane(q)
    if which == "AG":
        pts = [p for p in pts if p[0] == 1]   # quitar la linea del infinito x0 = 0
    lines = lines_from_points(pts, q)
    m = len(pts)
    I = sum(len(L) for L in lines)
    print("%s(2,%d): puntos=%d lineas=%d incidencias=%d cota planar 3l+m-6=%d" % (which, q, m, len(lines), I, 3 * len(lines) + m - 6), flush=True)
    rng = random.Random(seed)
    for rep in range(reps):
        a = [1] * m if rep == 0 else [rng.randint(1, amax) for _ in range(m)]
        h = hvec3(m, lines, a)
        t0 = time.time()
        res, gens = run_z3(3, h, timeout, "%s%d_%d" % (which, q, seed))
        print("a=%s n=%d tipo=%d -> %s (%.1fs)" % (a, sum(a), h[-1], res, time.time() - t0), flush=True)
