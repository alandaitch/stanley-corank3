import sys, random, time
sys.dont_write_bytecode = True
from math import comb
from collections import Counter
from rev import *
from tests import labels_only, ST
sys.path.append(ST)
from virtual_greedy import greedy

# (a) el caso admisible minimo hallado: n=35, K=9, cuatro rectas de 9 y 68 de 4
n, K, big = 35, 9, [9] * 4 + [4] * 68
print("admisible:", is_admissible(n, K, big), "| rectas de 2:", comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big))
st = {}
ch, ok = algG(K, n - K, [m - 1 for m in big], st)
print("mi G termina bien:", ok, "| G del autor:", greedy(K, n - K, list(big)) is not None, "| stats", st)
mL = [m - 1 for m in big]
J = max(mL) - 1
R = [sum(max(0, m - j) for m in mL) for j in range(1, J + 1)]
got = [sum(t[j] for t in ch if len(t) > j) for j in range(J)]
print("R =", R, "| cubierto =", got, "| cadenas:", ch)

# (b) espacios REALES: PG(2,q) restringido a la union de r rectas
def pg2_prime(q):
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    idx = {p: i for i, p in enumerate(pts)}
    lines = [tuple(i for p, i in idx.items() if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0) for L in pts]
    assert is_linear_space(len(pts), lines)
    return len(pts), lines

rng = random.Random(7)
planes = {}
for q, p in ((4, 2), (5, 5), (7, 7), (8, 2), (9, 3)):
    planes[q] = pg2_cyclic(q, p)
for q in (11, 13, 17, 19):
    planes[q] = pg2_prime(q)
t0 = time.time()
S = Counter()
fails = {}
for q in sorted(planes):
    v, L = planes[q]
    for r in range(3, min(q + 1, 10) + 1):
        for trial in range(30 if q <= 13 else 8):
            chosen = rng.sample(range(len(L)), r)
            keep = sorted(set(p for i in chosen for p in L[i]))
            n2, l2 = restrict(v, L, keep)
            sizes = sorted((len(x) for x in l2), reverse=True)
            if sizes[0] > n2 - 1 or sizes[1] <= 2:
                continue
            assert is_linear_space(n2, l2)
            S["reales"] += 1
            okr = labels_only(n2, sizes[0], [s for s in sizes[1:] if s >= 3])
            if (greedy(sizes[0], n2 - sizes[0], [s for s in sizes[1:] if s >= 3]) is not None) != okr:
                S["DIFIERE_DEL_AUTOR"] += 1
            if not okr:
                S["G_NO_TERMINA_BIEN"] += 1
                key = (n2, q, r)
                if key not in fails:
                    fails[key] = (sorted(Counter(sizes).items(), reverse=True), chosen)
print("union de r rectas de PG(2,q):", dict(S), "| %.0fs" % (time.time() - t0))
for key in sorted(fails)[:25]:
    print("  FALLA REAL n=%d q=%d r=%d | tamanos (tamano, cantidad): %s | rectas elegidas: %s" % (key + fails[key]))
